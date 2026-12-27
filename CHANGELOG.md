# 変更履歴

## [2026-12-27] v1.0.330

### 更新

- test: cover two-player scoring and save flow

## [2026-12-01] v1.0.329

### 更新

- fix: exclude unconfigured pairs from match scoring

## [2026-12-01] v1.0.328

### 更新

- feat: allow opting out of pair matches per round

## [2026-12-01]

### 追加機能

- ラウンド設定にペア単位の「マッチ戦を行う」を追加。対戦しないペアは全区分のマッチ計算から除外し、対戦表には「対戦なし」と表示。パット・ゲーム得点および既存ラウンドの計算は維持。

## [2026-11-04] v1.0.327

### 更新

- Load Golf Score favicon as an image

## [2026-11-03] v1.0.326

### 更新

- Add Golf Score app icons

## [2026-11-01] v1.0.325

### 更新

- fix: add pytest.ini so tests can import project modules in CI

## [2026-11-01] v1.0.324

### 更新

- Improve mobile session persistence

## [2026-11-01] v1.0.323

### 更新

- Add two-player scoring rules

## [2026-11-01] v1.0.322

### 更新

- Restore version loader for home page

## [2026-11-01] v1.0.321

### 更新

- Remove legacy migration and maintenance code

## [2026-11-01] v1.0.320

### 更新

- Make score and result saves atomic

## [2026-11-01] v1.0.319

### 更新

- Restrict management operations and validate names

## [2026-11-01] v1.0.318

### 更新

- Improve input validation and data safety

## [2026-11-01] v1.0.317

### 更新

- Automate release metadata updates

## [2026-11-01] v1.0.316

### 修正

- ラウンド作成、スコア保存、ラウンド削除、バックアップ保存を原子的なデータベース処理へ移行し、途中失敗によるデータ不整合を防止
- ラウンド参加者を2〜4名に制限し、5名以上の作成を防止
- 新規ラウンドで、同じメンバー組み合わせの最新ハンディキャップを初期値として利用
- ハンディキャップの重複登録、同一人物の対戦設定、参加者以外を含む設定を防止
- コース削除時に過去ラウンドとの関連を確認し、安全に削除できるよう改善
- 結果データの匿名アクセスを禁止

## [2026-09-13]

### 修正

- 結果確認画面で、ラウンド確定前でも現在の結果からPDFを生成・ダウンロード・共有できるように変更
- PDF生成とラウンド確定が別操作であること、およびスコア修正後の再生成手順をマニュアルに追記

## [2026-08-11]

### 更新
- スコアカード画像読取りの対象ホール、画像選択手順、確認・保存手順、エラー時の対処をアプリ内マニュアルとREADMEに追記
- 画像読取り画面の説明を、OUT／INだけでなくエキストラにも対応する表現へ更新

## [2026-07-25]

### 追加機能
- OpenAI Vision APIを利用したGolf Networkスコアカード画像の読取り機能を追加
- OUT（1〜9番）、IN（10〜18番）、エキストラ（19〜27番）の合計スコア・パット・ゲームポイントの候補表示と入力欄への反映に対応

### 修正
- スコアカード読取り画面で発生する入れ子の展開パネルエラーを解消
- 縦長スコアカード画像を横向きへ自動補正し、参加者行とゲームポイントの読取り精度を改善

## [2025-09-07]

### 更新
- 🐛 緊急修正: Supabaseテーブル主キー問題を修正 (score_id→id) v1.0.251

## [2025-06-14]

### 更新
- 🔄 バージョン同期: develop→main同期 v1.0.249
- "🔧 機能改善: 5個のファイルを更新 (2025/06/14 08:49)"
- "🔧 機能改善: 3個のファイルを更新 (2025/06/14 08:46)"
- "🔧 機能改善: 12個のファイルを更新 (2025/06/14 08:18)"
- "🗑️ 64個のファイルを削除 (2025/06/14 08:05)"

## [2025-06-13]

### 更新
- "🗑️ 31個のファイルを削除 (2025/06/13 20:26)"

## [2025-06-12]

### 更新
- "🔧 機能改善: 2個のPythonファイルを更新 (2025/06/12 20:25)"
- "📝 ファイルを更新 (2025/06/12 20:20)"
- "🔧 機能改善: 6個のファイルを更新 (2025/06/12 20:03)"

## [2025-06-11]

### 修正
- Resolve IndentationError in 10_マニュアル.py - Recreate manual page with proper structure
- Enhanced manual file detection with fallback system - Add robust file search, Railway environment support, and embedded manual backup
- Resolve StreamlitDuplicateElementId error in 10_マニュアル.py - Prevent duplicate run() calls and add unique button key
- Resolve manual file path issue in 10_マニュアル.py
- Remove media_utils import from 05_結果確認.py - Complete media functionality removal

### 更新
- "🔧 機能改善: "pages/10_\343\203\236\343\203\213\343\203\245\343\202\242\343\203\253.py" を更新 (2025/06/11 22:26)"
- enhance: Improve auto_git_flow.py with force-merge option and better debugging
- "🔧 機能改善: 2個のファイルを更新 (2025/06/11 21:06)"
- "🔧 機能改善: 2個のファイルを更新 ほか1件の変更 (2025/06/11 20:58)"
- enhance: Add CHANGELOG.md conflict auto-resolution to auto_git_flow.py
- resolve: Fix merge conflicts in CHANGELOG.md and version.json
- "🔧 機能改善: 2個のファイルを更新 (2025/06/11 20:51)"
- chore: Update version to 1.0.222 and changelog - Media functionality removal completed
- "🔧 機能改善: 2個のファイルを更新 (2025/06/11 20:27)"
- "🔧 機能改善: auto_git_flow.py を更新 (2025/06/11 20:27)"
- マージ競合を解決: メディア削除をmainブランチに統合
- 🗑️ メディア関連ファイルとコードを完全削除 - サイドバーからメディアページを除去
- "🔧 機能改善: 2個のファイルを更新 ほか1件の変更 (2025/06/11 20:14)"
- "🗑️ 4個のファイルを削除 (2025/06/11 20:14)"

## [2025-06-10]

### 更新
- 🔧 auto_git_flow.pyのエンコーディングエラーを修正、メディアページを復元
- マージ競合を解決
- "🔧 機能改善: modules/url_handler.py を更新 ほか2件の変更 (2025/06/10 21:21)"

## [2025-06-09]

### 更新
- マージ競合を自動解決
- "🔧 機能改善: 2個のファイルを更新 (2025/06/09 19:49)"
- マージ競合を自動解決
- "🔧 機能改善: 3個のファイルを更新 (2025/06/09 18:55)"

## [2025-06-08]

### 更新
- "🔧 機能改善: 5個のファイルを更新 (2025/06/08 21:56)"
- "🔧 機能改善: 4個のファイルを更新 (2025/06/08 21:56)"

## [2025-06-07]

### 追加機能
- サイドバーを日本語表示に復元、ページファイル名を日本語に統一

### 修正
- 重複するページファイルを削除してStreamlit Multiple Pages エラーを解決
- JSONファイルからコメント行を完全削除、アプリケーション起動エラーを解決
- JSONファイルからコメント行を削除してJSONDecodeErrorを解決

### 更新
- "🔧 機能改善: 2個のファイルを更新 (2025/06/07 23:52)"
- "🔧 機能改善: version.json を更新 (2025/06/07 23:51)"
- "🗑️ "pages/09_\343\203\236\343\203\213\343\203\245\343\202\242\343\203\253.py" を削除 (2025/06/07 23:49)"
- "🔧 機能改善: 4個のファイルを更新 ほか1件の変更 (2025/06/07 23:47)"
- "🔧 機能改善: auto_git_flow.py を更新 (2025/06/07 23:45)"
- "🔧 機能改善: 3個のファイルを更新 (2025/06/07 23:43)"
- マージ競合を自動解決
- "📝 ファイルを更新 (2025/06/07 23:32)"
- "🔧 機能改善: 2個のファイルを更新 ほか2件の変更 (2025/06/07 22:56)"
- "🔧 機能改善: 2個のファイルを更新 (2025/06/07 22:47)"
- "🔧 機能改善: 2個のファイルを更新 (2025/06/07 22:46)"
- "🔧 機能改善: fix_all_json.py を更新 (2025/06/07 22:40)"
- resolve: マージコンフリクトを解決
- "📝 ファイルを更新 (2025/06/07 22:34)"
- "🔧 機能改善: 4個のファイルを更新 (2025/06/07 22:24)"
- "🔧 機能改善: 2個のファイルを更新 (2025/06/07 22:24)"
- マージ競合を解決
- "🔧 機能改善: 2個のファイルを更新 (2025/06/07 22:15)"
- 🔧 機能改善: 2個のファイルを更新 (2025/06/07 21:45)
- 📝 更新: 2個のファイルを更新 (2025/06/07 21:42)
- ✨ deploy_metrics.json.new を新規追加 ほか1件の変更 (2025/06/07 21:40)
- 🔧 機能改善: auto_git_flow.py を更新 (2025/06/07 22:04)
- 🔧 機能改善: 2個のファイルを更新 (2025/06/07 21:53)
- 📝 更新: version.json を更新 (2025/06/07 21:32)
- 🔧 機能改善: 253.py" を更新 (2025/06/07 21:32)
- 📝 更新: 2個のファイルを更新 (2025/06/07 18:42)

## [2025-06-06]

### 更新
- 📝 更新: 2個のファイルを更新 (2025/06/06 20:34)

## [2025-06-05]

### 修正
- ナビゲーションバーを削除した

### 更新
- 🔧 機能改善: 10_Manual.py を更新 (2025/06/05 19:07)
- 🔧 機能改善: 10_Manual.py を更新 (2025/06/05 18:57)
- 🔧 機能改善: メイン機能を更新 ほか1件の変更 (2025/06/05 18:43)
- 🔧 機能改善: 253.py" を更新 (2025/06/05 18:20)
- ✨ 22個のファイルを新規追加 ほか2件の変更 (2025/06/05 18:12)
- 📝 更新: .dockerignore を更新 (2025/06/05 09:02)
- 📝 更新: Dockerfile.optimized を更新 (2025/06/05 08:54)
- 🔧 機能改善: 2個のファイルを更新 (2025/06/05 08:48)
- ✨ supabase_client_new.py を新規追加 ほか1件の変更 (2025/06/05 08:30)
- ✨ 2個のファイルを新規追加 ほか1件の変更 (2025/06/05 06:29)
- ✨ 2個のファイルを新規追加 ほか1件の変更 (2025/06/05 00:12)
- ✨ ipaexg.ttf を新規追加 ほか2件の変更 (2025/06/05 00:00)

## [2025-06-04]

### 追加機能
- add 9 files and 1 more changes (2025-06-04 06:38)

### 更新
- 🐛 バグ修正: メイン機能を更新 (2025/06/04 23:45)
- 🔧 機能改善: メイン機能を更新 (2025/06/04 23:39)
- 📝 更新: requirements.txt を更新 (2025/06/04 23:29)
- 📝 更新: requirements.txt を更新 (2025/06/04 23:25)
- 📝 更新: 2個のファイルを更新 (2025/06/04 23:14)
- 📝 更新: .force-rebuild を更新 (2025/06/04 23:12)
- 🔥 NIXPACKS ELIMINATION: Force Railway cache clear with .force-rebuild file and enhanced blocking
- 🛡️ ADD RAILWAY IGNORE: Create .railwayignore to prevent nixpacks.toml deployment issues
- 🚀 FORCE RAILWAY CACHE CLEAR: Update requirements.txt v3 to trigger clean build without nixpacks
- 🚫 FINAL NIXPACKS REMOVAL: Delete nixpacks.toml permanently, add to .gitignore to prevent pip command not found error
- ✨ nixpacks.toml を新規追加 (2025/06/04 22:58)
- 🗑️ FINAL FIX: Remove corrupted nixpacks.toml completely - use Railway defaults for clean SQLAlchemy build
- ✨ nixpacks.toml を新規追加 (2025/06/04 22:55)
- 🔧 NIXPACKS FIX: Remove problematic nixpacks.toml, use Railway defaults for SQLAlchemy install
- 📝 更新: nixpacks.toml を更新 (2025/06/04 22:51)
- 🔧 RAILWAY CRITICAL FIX: Force SQLAlchemy installation with no-cache, nixpacks config, explicit requirements.txt inclusion
- 🚀 Railway SQLAlchemy Fix: Add missing sqlalchemy dependency for ultra-fast deploy (6 packages total, 96% reduction from 129)
- ✨ 3個のファイルを新規追加 (2025/06/04 22:10)
- ✨ cleanup_for_deploy.py を新規追加 ほか1件の変更 (2025/06/04 22:06)
- 🧹 本番デプロイ最適化: 不要なテストファイル削除でプロジェクト軽量化
- ✨ RAILWAY_CHANGELOG_COMPLETE.md を新規追加 ほか1件の変更 (2025/06/04 21:59)
- 🚀 Railway CHANGELOG修正: マルチパス検索+フォールバック機能でデプロイ環境対応
- ✨ CHANGELOG_ERROR_FIXED_SUMMARY.md を新規追加 ほか1件の変更 (2025/06/04 21:50)
- 🔧 CHANGELOGファイル読み込みエラー修正: 絶対パス使用で安定動作を実現
- ✨ FINAL_DEPLOY_SUMMARY.md を新規追加 (2025/06/04 21:40)
- 📋 デプロイエラー解決レポート追加: .dockerignore修正の詳細記録
- 🔧 重要修正: .dockerignoreからrequirements.txtを除外してRailwayデプロイエラーを解決
- ✨ 2個のファイルを新規追加 (2025/06/04 21:34)
- 🔧 Railway デプロイエラー修正: requirements.txt文字化け解決、ビルド設定最適化
- ✨ ULTRA_DEPLOY_REPORT.md を新規追加 (2025/06/04 21:30)
- 🚀 超高速デプロイ最適化完了: 依存関係129個→5個、デプロイ時間75%短縮を実現
- 🚀 超高速デプロイ最適化: 2-3分でデプロイ完了
- 🗑️ 3個のファイルを削除 (2025/06/04 21:19)
- 🔧 機能改善: auto_git_flow.py を更新 (2025/06/04 21:09)
- 🔧 機能改善: 4個のファイルを更新 (2025/06/04 21:00)

## [2025-06-03]

### 追加機能
- add 6 files and 1 more changes (2025-06-03 22:48)
- add 5 files and 1 more changes (2025-06-03 21:49)
- add check_score_table_schema.py and 1 more changes (2025-06-03 21:16)
- add 7 files and 1 more changes (2025-06-03 20:55)
- add 3 files and 1 more changes (2025-06-03 19:56)

### 更新
- update: update 242.py" (2025-06-03 20:11)
- update: update models.py (2025-06-03 05:59)
- update: update models.py and 1 more changes (2025-06-03 05:51)

## [2025-06-02]

### 追加機能
- add 2 files and 1 more changes (2025-06-02 21:36)
- add 2 files and 1 more changes (2025-06-02 21:22)
- add 7 files and 2 more changes (2025-06-02 20:53)
- add 11 files (2025-06-02 20:09)
- add 6 files (2025-06-02 19:26)

### 更新
- Fix Railway deployment issues: Fix main.py syntax errors, improve error handling, and update deployment configuration
- update: update 215.py" (2025-06-02 20:17)
- update: update 215.py" and 1 more changes (2025-06-02 20:14)
- Fix Supabase order syntax error in backup functionality
- Remove round deletion functionality from round setup page

## [2025-06-01]

### 追加機能
- add 2 files and 1 more changes (2025-06-01 21:19)

### 修正
- ポイント集計ページのインデントエラーを修正
- プレイヤー表示順序をID順に固定化
- パット得点計算ロジックの修正 - 4人プレイで3人勝者の場合を+5pt/-15ptに統一

### 更新
- remove: delete 2 files (2025-06-01 22:20)

## [2025-05-31]

### 修正
- CHANGELOG.md, fix: version.json (2025-05-31 20:15)
- "pages/01_\343\203\251\343\202\246\343\203\263\343\203\211\350\250\255\345\256\232.py" (2025-05-31 20:00)
- CHANGELOG.md, fix: version.json (2025-05-31 19:19)
- modules/round_results.py, fix: "pages/01_\343\203\251\343\202\246\343\203\263\343\203\211\350\250\255\345\256\232.py", fix: "pages/03_\343\203\220\343\203\203\343\202\257\343\202\271\343\202\263\343\202\242\345\205\245\345\212\233.py", add: test_player_order_fix.py (2025-05-31 19:01)
- CHANGELOG.md, fix: version.json (2025-05-31 18:31)
- "pages/01_\343\203\251\343\202\246\343\203\263\343\203\211\350\250\255\345\256\232.py", fix: "pages/03_\343\203\220\343\203\203\343\202\257\343\202\271\343\202\263\343\202\242\345\205\245\345\212\233.py" (2025-05-31 18:29)
- "pages/03_\343\203\220\343\203\203\343\202\257\343\202\271\343\202\263\343\202\242\345\205\245\345\212\233.py" (2025-05-31 18:14)
- "pages/03_\343\203\220\343\203\203\343\202\257\343\202\271\343\202\263\343\202\242\345\205\245\345\212\233.py" (2025-05-31 17:55)
- "pages/03_\343\203\220\343\203\203\343\202\257\343\202\271\343\202\263\343\202\242\345\205\245\345\212\233.py" (2025-05-31 17:49)
- "pages/03_\343\203\220\343\203\203\343\202\257\343\202\271\343\202\263\343\202\242\345\205\245\345\212\233.py" (2025-05-31 17:35)
- "pages/03_\343\203\220\343\203\203\343\202\257\343\202\271\343\202\263\343\202\242\345\205\245\345\212\233.py" (2025-05-31 17:25)
- "pages/03_\343\203\220\343\203\203\343\202\257\343\202\271\343\202\263\343\202\242\345\205\245\345\212\233.py" (2025-05-31 17:14)
- ラウンド未確定の処理方法の変更
- 画面遷移方法修正３
- 画面遷移方法修正２
- 画面遷移方法修正
- 不要ファイルを削除した
- グラフ描画を修正した
- ページ遷移の修正
- 順位でグラデーション機能実装

### 更新
- update: update 2 files (2025-05-31 23:04)
- add: auto_git_flow.py, fix: "pages/01_\343\203\251\343\202\246\343\203\263\343\203\211\350\250\255\345\256\232.py" (2025-05-31 17:04)

## [2025-05-29]

### 更新
- Merge: データフレームの書式統一と塗りつぶし機能の修正
- 結果確認画面の名前をグレーに変更６
- 結果確認画面の名前をグレーに変更5
- 結果確認画面の名前をグレーに変更４
- 結果確認画面の名前をグレーに変更３
- 結果確認画面の名前をグレーに変更２
- 結果確認画面の名前をグレーに変更
- 結果確認画面の名前がダークモードで読めないのを修正

## [2025-05-28]

### 更新
- エラーの修正3
- エラーの修正２

## [2025-05-27]

### 修正
- エラーの修正3
- エラーの修正2
- エラーの修正

### 更新
- security: Remove exposed JWT token from repository
- エラーの修正
- エラーの修正3
- エラーの修正3
- エラーの修正2
- エラーの修正

## [2025-05-25]

### 修正
- requirements.txtを7
- requirements.txtを6
- requirements.txtを6
- requirements.txtを5
- requirements.txtを更43
- requirements.txtを更新3
- requirements.txtを更新2
- requirements.txtを更新
- Procfileを移動
- config.tomlを修正
- requirements.txtを修正2
- requirements.txtを修正
- requirements.txtを修正

## [2025-04-06]

### 更新
- ポイント集計をトータルのみに変更した

## [2025-04-05]

### 更新
- 結果確認画面からデバックを削除
- 削除ボタンを復活
- GPの上限を300に変更
- 編集方法を変更
- スコア修正を直した

## [2025-04-02]

### 更新
- ロジックを修正・テーブルも修正

## [2025-03-30]

### 更新
- ラウンド設定を修正２
- ラウンド設定を修正
- マニュアルを更新
- ロジックを修正
- テストケース

## [2025-03-29]

### 更新
- 一旦保存、まだround_resultsが読みだせない

## [2025-03-14]

### 修正
- match points calculation and database update logic

## [2025-03-09]

### 修正
- put ptからputt ptへ修正し統一した
- CALCULATION_LOGIC.mdのリンクを表示した
- ファイル構成を修正した
- ロジックの再確認した

## [2025-03-08]

### 修正
- 表の名前を固定できた

## [2025-03-05]

### 更新
- PDF生成を修正した

## [2025-03-04]

### 更新
- マッチポイントのロジックを修正した
- Merge remote-tracking branch 'origin/main' into develop
- Fix player column stickiness in result confirmation page
- 06_結果確認.py を更新
- 06_結果確認.py を更新

## [2025-03-03]

### 修正
- 表の固定を修正中２
- player名が固定されない修正をした
- 入力画面を修正した
- PDF出力を修正した
- 本番環境のエラーを修正2
- 本番環境のエラーを修正
- dataチェック機能を追加

### 更新
- Merge branch 'develop'
- Merge branch 'develop'
- Merge branch 'develop'
- Merge branch 'develop'
- Merge branch 'develop'
- Merge branch 'develop'

## [2025-03-02]

### 修正
- スコア入力画面修正
- メンバーおよびコース管理を修正した
- コース削除機能を実装した
- ラウンド設定を修正した
- ロジックを修正した

## [2025-03-01]

### 修正
- 3人プレーのゲームポイント計算を修正（自分のポイント×2 - 他のプレイヤーの合計）

### 更新
- ゲーム削除機能を実装した。

## [2025-02-27]

### 更新
- Merge branch 'develop'
- Save local changes before merging
- 修正した
- Supabaseデータ検証機能の拡張：ラウンドIDごとの詳細検証を追加

## [2025-02-25]

### 追加機能
- 更新履歴を見れるようにした
- 更新履歴を追加
- implement changelog generation
- add version management system
- add Supabase backup functionality
- game_ptバックアップスクリプトを追加2
- game_ptの更新処理を追加

### 修正
- 修復
- 微調整
- resolve encoding issues in changelog generation
- backup timestamp timezone to JST

### 更新
- chore: add streamlit-extras dependency
- CHANGELOGの自動更新
- chore: update version management
- chore: preparing for gitignore update
- バージョン管理できるようにした
- backupをSpabaseへ移行した

## [2025-02-23]

### 更新
- 表のフォントを修正した。
- PDFの表示を修正した
- 表にtotal Scoreを追加した

## [2025-02-20]

### 更新
- スマホ画面を修正した
- 結果画面の修正

## [2025-02-19]

### 更新
- リストアのロジックを修正した
- バックアップ画面を作った
- マニュアル画面を作った
- requirements.txtを修正し9
- requirements.txtを修正し8
- requirements.txtを修正し6
- requirements.txtを修正し5
- requirements.txtを修正し4
- requirements.txtを修正し3
- requirements.txtを修正した２
- requirements.txtを修正した
- メイン画面を刷新した

## [2025-02-18]

### 更新
- PDF出力を修正した
- ポイント集計画面のパスワードを入力を修正した
- パスワードを変更した
- スコアを更新した

## [2025-02-16]

### 更新
- ポイント集計画面にパスワードをかけた
- 管理画面でgame ptを修正できるようにした
- スコア入力した

## [2025-02-14]

### 更新
- hoverした時の小数点以下を消した
- スマホの表示を修正したk

## [2025-02-13]

### 更新
- 表のplayerを再度固定した
- グラフ上の数値を整数にした。
- グラフを降順にした
- スコアを入力した

## [2025-02-11]

### 更新
- Merge branch 'develop'
- 集計結果にグラフを追加した。
- Merge branch 'develop'
- 決確認画面を修正した
- Merge branch 'develop'
- 結果確認画面で過去日付表示を修正した
- Merge branch 'develop'
- ポイント集計画面を修正した
- 削除のロジックを変更した

## [2025-02-09]

### 更新
- Merge branch 'develop'
- PDF出力を修正
- 3人プレイのパット戦のロジックを修正
- 集計画面を修正した
- Merge branch 'develop'
- dbを修正
- PDF出力を修正した
- リファクタリングした
- 表示形式は完成したがロジックは未完成
- マッチ戦詳細をわかりやすくした
- ロジックは完成

## [2025-02-08]

### 更新
- ロジックの修正
- フォントを修正
- マージ方法を追加
- ロジックの再設計

## [2025-02-05]

### 更新
- ポイントマイナスを入力できるように修正2
- ポイントマイナスを入力できるように修正
- ポイントマイナスを入力できるように修正
- ポイントの集計方法を修正
- 集計方法を変更
- サイドバーを日本語化
- ロジックを修正した
- requirements.txtを更新した4
- requirements.txtを更新した3
- requirements.txtを更新した2
- requirements.txtを更新した
- Added Dev Container Folder
- Update requirements.txt

## [2025-02-04]

### 更新
- gamepointのロジックを修正した
- トータル判定のみのロジックを修正した

## [2025-02-03]

### 更新
- ポイント集計画面を設置した。
- PDFに出力するように修正した
- ロジックを修正した。アウトプットは未解決

## [2025-02-02]

### 更新
- 可視化した
- 一旦完成形
- 表形式に整えた
- ハンデキャップの見直し
- ロジックを見直し表示方法を変更した
- 過去のコースを選択出来るようにした
- DB内容確認ツール作成check_all_tables.pyを作成
- ハンデキャップメンバー削除を修正
- 20250202

## [2025-01-28]

### 更新
- 20250128
- 画面ができた
- 05_extraを作成

## [2025-01-27]

### 更新
- 02_03_04を作成した。
- 02_round_setup.pyを作成した。
- branchを作成
- Apply .gitignore

## [2025-01-26]

### 更新
- DB構成を追加
- ディレクトリ構成修正
- ディレクトリ構成を追加
- 開発文言の追加
- Initial commit

