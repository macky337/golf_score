from copy import deepcopy
from types import SimpleNamespace

import pytest

from modules.round_calculation import calculate_from_snapshot
from modules.round_persistence import save_calculation_atomic
from modules.round_validation import validate_round_data


@pytest.mark.parametrize('mode,expected_match', [('normal', 30), ('total', 10), ('excluded', 0), ('missing', 0)])
def test_two_player_calculation_and_save(mode, expected_match):
    rows = [dict(member_id=pid, member={'name': str(pid)},
                 front_score=front, back_score=back, extra_score=0,
                 front_putt=putt, back_putt=putt, extra_putt=0,
                 front_game_pt=gp, back_game_pt=0, extra_game_pt=0)
            for pid, front, back, putt, gp in [(1, 40, 42, 15, 20), (2, 43, 44, 17, 12)]]
    round_data = {'num_players': 2, 'has_extra': False, 'rule_settings': {
        'excluded_match_pairs': [[1, 2]] if mode == 'excluded' else []}}
    handicaps = [] if mode == 'missing' else [dict(player_1_id=1, player_2_id=2,
        player_1_to_2=0, player_2_to_1=0, total_only=mode == 'total')]
    original = deepcopy(rows)
    result = calculate_from_snapshot(rows, round_data, handicaps)
    assert validate_round_data(round_data, rows) == []
    assert rows == original
    assert result[1]['Match Pt'] == expected_match
    assert result[2]['Match Pt'] == -expected_match
    assert result[1]['Game Pt'] == 8
    assert result[2]['Game Pt'] == -8
    assert result[1]['Putt Pt'] == 20
    assert result[2]['Putt Pt'] == -20
    assert result[1]['Total Pt'] == expected_match + 28
    assert sum(p['Total Pt'] for p in result.values()) == 0
    calls = []
    class Client:
        def rpc(self, name, params):
            calls.append((name, params))
            return SimpleNamespace(execute=lambda: SimpleNamespace(data={}))
    save_calculation_atomic(Client(), 123, result, expected_scores=rows, expected_round=round_data)
    assert len(calls) == 1
    assert calls[0][1]['p_results'][0]['match_pt'] == expected_match
    assert len(calls[0][1]['p_results']) == 2


def test_two_player_tie_and_incomplete_round():
    rows = [dict(member_id=pid, front_score=40, back_score=0, extra_score=0,
                 front_putt=15, back_putt=0, extra_putt=0,
                 front_game_pt=3, back_game_pt=0, extra_game_pt=0) for pid in (1, 2)]
    handicap = [dict(player_1_id=1, player_2_id=2, player_1_to_2=0, player_2_to_1=0, total_only=True)]
    result = calculate_from_snapshot(rows, {'num_players': 2}, handicap)
    assert all(p['Total Pt'] == 0 for p in result.values())
    assert validate_round_data({'num_players': 2}, rows)
