import sys
import os
# モジュールのインポートパスを追加
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import datetime
from modules.db import ensure_supabase
from modules.page_utils import switch_page
from modules.models import get_course_list, get_members_list
from modules.input_helpers import close_sidebar_on_mobile, inject_numeric_keyboard_css
from modules.auth import require_login
from modules.competition_rules import get_default_rules
from modules.round_persistence import create_round_setup_atomic
from modules.handicap_defaults import (
    MAX_ROUND_PLAYERS,
    default_for_pair,
    load_previous_handicap_defaults,
)


def run():
    require_login()

    # スマホでサイドバーを自動的に閉じる
    close_sidebar_on_mobile()
    
    # テンキー表示用のJavaScriptを注入
    if '_keyboard_injected' not in st.session_state:
        inject_numeric_keyboard_css()
        st.session_state._keyboard_injected = True
    
    # ▼▼▼ 未確定ラウンド選択セクション ▼▼▼
    supabase = ensure_supabase()
    unfinalized_rounds = supabase.table('rounds').select('round_id', 'date_played', 'course_name').eq('finalized', False).order('date_played', desc=True).execute().data
    if unfinalized_rounds:
        st.write('### 未確定ラウンドの選択')
        round_options = [
            f"{r['date_played']} - {r['course_name']} (ID: {r['round_id']})" for r in unfinalized_rounds
        ]
        selected = st.selectbox('未確定ラウンドを選択して編集', options=round_options, key='unfinalized_round_select')
        if selected:
            round_id = int(selected.split('ID: ')[1].rstrip(')'))
            st.session_state.active_round_id = round_id
            st.info(f"選択中のラウンドID: {round_id} の編集画面に切り替わりました。サイドバーや各スコア入力ページから編集を続けてください。")
            st.stop()
    
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        st.title("ラウンド設定")
    with col2:
        if st.button("🏠 Home"):
            st.switch_page("main.py")

    # メンバー一覧の取得（ID順） 
    members = get_members_list()
    member_dict = {m['name']: m['member_id'] for m in members}
    
    # 名前とIDのリストを用意
    member_names = [m['name'] for m in members]

    # 過去のゴルフ場名を取得（coursesテーブルから）
    courses = get_course_list()
      # コース管理画面へのリンク（フォームの外に配置）
    col1, col2 = st.columns([0.85, 0.15])
    with col2:
        if st.button("➕ コース管理"):
            switch_page("09_コース管理")

    # フォーム入力部分 - 全体のフォームをやめて個別のフォームに変更
    # 1) 開催日の選択
    date_played = st.date_input(
        "プレー日を選択",
        value=datetime.date.today(),
        min_value=datetime.date(2024, 1, 1)
    )
      # 2) ゴルフ場の選択
    if not courses:
        st.warning("登録済みのゴルフ場がありません。")
        st.info("コース管理画面でゴルフ場を登録してください。")
        if st.button("コース管理へ"):
            switch_page("09_コース管理")
        return
    
    # コースのID, 名前のタプルを作成
    course_options = [(c.get('id'), c.get('name')) for c in courses]

    # 一番多いゴルフ場名を集計
    from collections import Counter
    course_name_list = [c.get('name') for c in courses]
    # roundsテーブルからも集計（過去のラウンド数が多いコースを優先）
    all_rounds = supabase.table('rounds').select('course_name').execute().data
    round_course_names = [r['course_name'] for r in all_rounds if r.get('course_name')]
    if round_course_names:
        most_played_course = Counter(round_course_names).most_common(1)[0][0]
    else:
        most_played_course = course_name_list[0] if course_name_list else None

    # デフォルトインデックスを決定
    default_index = 0
    if most_played_course:
        for i, (_, name) in enumerate(course_options):
            if name == most_played_course:
                default_index = i
                break

    selected_course = st.selectbox(
        "ゴルフ場を選択",
        options=course_options,
        format_func=lambda x: x[1],  # IDは表示せず、名前だけ表示
        index=default_index if course_options else 0
    )
    
    # 選択されたコースのIDと名前を取得
    course_id, course_name = selected_course if selected_course else (None, None)
    
    # 3) 参加者の選択（ID昇順表示）
    st.write("### 参加者選択")
    selected_members = st.multiselect(
        "参加者を選択してください",
        options=member_names,
        max_selections=MAX_ROUND_PLAYERS,
    )
    
    num_players = len(selected_members)
    
    # ハンディキャップ設定セクション
    st.write("### ハンディキャップ設定")
    
    selected_member_ids = [member_dict[name] for name in selected_members]
    participant_signature = tuple(sorted(selected_member_ids))

    # 参加者が変わったら、前回ラウンドの値を初期値として読み直す。
    if st.session_state.get("handicap_participants") != participant_signature:
        for key in list(st.session_state):
            if isinstance(key, str) and key.startswith(("h1to2_", "h2to1_", "total_only_", "match_enabled_")):
                del st.session_state[key]
        st.session_state.handicaps = {}
        st.session_state.handicap_participants = participant_signature

    # ハンディキャップ設定の初期化
    if "handicaps" not in st.session_state:
        st.session_state.handicaps = {}
    
    # 参加者が2名以上いる場合に表示
    match_handicaps = []
    if num_players >= 2:
        previous_defaults = load_previous_handicap_defaults(supabase, selected_member_ids)
        # すべての可能なペアを生成
        pairs = []
        for i in range(len(selected_members)):
            for j in range(i+1, len(selected_members)):
                pairs.append((selected_members[i], selected_members[j]))
        
        # 各ペアのハンディキャップを設定
        for i, (player1, player2) in enumerate(pairs):
            player1_id, player2_id = member_dict[player1], member_dict[player2]
            pair_key = f"{player1_id}_vs_{player2_id}"
            
            # セッションステートに保存されていなければ初期化
            if pair_key not in st.session_state.handicaps:
                st.session_state.handicaps[pair_key] = default_for_pair(
                    previous_defaults, player1_id, player2_id
                )
                
            st.write(f"#### {player1} vs {player2}")
            match_enabled = st.checkbox("マッチ戦を行う", value=True,
                                        key=f"match_enabled_{player1_id}_{player2_id}")
            
            col1, col2 = st.columns(2)
            with col1:
                h1to2 = st.number_input(
                    f"{player1} → {player2} ハンディキャップ",
                    min_value=-50, max_value=50, step=1, 
                    disabled=not match_enabled,
                    value=st.session_state.handicaps[pair_key]["h1to2"],
                    key=f"h1to2_{player1_id}_{player2_id}"
                )
                st.session_state.handicaps[pair_key]["h1to2"] = h1to2
                
            with col2:
                h2to1 = st.number_input(
                    f"{player2} → {player1} ハンディキャップ",
                    min_value=-50, max_value=50, step=1,
                    disabled=not match_enabled,
                    value=st.session_state.handicaps[pair_key]["h2to1"],
                    key=f"h2to1_{player1_id}_{player2_id}"
                )
                st.session_state.handicaps[pair_key]["h2to1"] = h2to1
                
            total_only = st.checkbox(
                "この組み合わせはトータルスコアのみで対戦",
                disabled=not match_enabled,
                value=st.session_state.handicaps[pair_key]["total_only"],
                key=f"total_only_{player1_id}_{player2_id}"
            )
            st.session_state.handicaps[pair_key]["total_only"] = total_only
            
            # この対戦カードのハンディキャップ情報を保存
            match_handicaps.append({
                "player1": player1,
                "match_enabled": match_enabled,
                "player2": player2,
                "handicap_1_to_2": h1to2,
                "handicap_2_to_1": h2to1,
                "total_only": total_only
            })
    else:
        st.info("ハンディキャップ設定は、参加者が2名以上選ばれた場合に利用可能です。")

    # 4) 「Start Round」ボタン
    if st.button("Start Round"):
        if not course_name:
            st.error("ゴルフ場を選択してください。")
        elif len(selected_members) < 2:
            st.error("少なくとも2人の参加者を選択してください。")
        elif len(selected_members) > MAX_ROUND_PLAYERS:
            st.error(f"参加者は最大{MAX_ROUND_PLAYERS}名までです。")
        else:
            try:
                # コースを取得（すでに選択済み）
                
                round_data = {
                    'date_played': date_played.isoformat(),
                    'date': date_played.isoformat(),
                    'course_name': course_name,  # 後方互換性のために残す
                    'course_id': course_id,      # 新しいリレーション用
                    'num_players': num_players,
                    'has_extra': False,
                    'finalized': False,
                    'rule_settings': get_default_rules(supabase),
                }
                member_ids = [member_dict[name] for name in selected_members]
                round_data['rule_settings']['excluded_match_pairs'] = [
                    [member_dict[match['player1']], member_dict[match['player2']]]
                    for match in match_handicaps if not match['match_enabled']
                ]
                handicap_records = [
                    {
                        'player_1_id': member_dict[match['player1']],
                        'player_2_id': member_dict[match['player2']],
                        'player_1_to_2': match['handicap_1_to_2'],
                        'player_2_to_1': match['handicap_2_to_1'],
                        'total_only': match['total_only'],
                    }
                    for match in match_handicaps
                ]
                result = create_round_setup_atomic(
                    supabase, round_data, member_ids, handicap_records
                )
                round_id = result['round_id']

                # アクティブなラウンドIDをセッション状態に保存
                st.session_state.active_round_id = round_id
                st.session_state.pop("handicaps", None)
                st.session_state.pop("handicap_participants", None)
                
                # 新規ラウンドのため、古いスコアデータのセッション状態をクリア
                # 前回のラウンドのスコアが残っている場合があるため削除
                keys_to_remove = [key for key in st.session_state.keys() if 
                                 isinstance(key, str) and (
                                 key.startswith('front_score_') or 
                                 key.startswith('front_putt_') or 
                                 key.startswith('front_game_pt_') or
                                 key.startswith('back_score_') or 
                                 key.startswith('back_putt_') or 
                                 key.startswith('back_game_pt_') or
                                 key.startswith('extra_score_') or 
                                 key.startswith('extra_putt_') or 
                                 key.startswith('extra_game_pt_'))]
                for key in keys_to_remove:
                    del st.session_state[key]

                st.success("ラウンド設定が完了しました。")
                switch_page("02_フロントスコア入力")

            except Exception as e:
                st.error(f"ラウンド設定の保存中にエラーが発生しました: {str(e)}")

if __name__ == "__main__": 
    run()
