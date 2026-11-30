from copy import deepcopy

from modules.calculation_logic import calculate_player_points
from modules.match_analyzer import create_match_matrix, create_detailed_match_results


def test_excluded_pair_has_no_match_points_but_keeps_other_points():
    players = {pid: {"Player": str(pid), "Front Score": 39 + pid,
                     "Back Score": 39 + pid, "Total Score": 78 + pid * 2,
                     "Extra Score": 39 + pid, "Front Putt": 14 + pid,
                     "Back Putt": 14 + pid, "Extra Putt": 14 + pid,
                     "Front GP": pid, "Back GP": pid, "Extra GP": pid}
               for pid in (1, 2)}
    ordinary = calculate_player_points(deepcopy(players), [1, 2], {(1, 2): 0, (2, 1): 0}, set(), {"has_extra": True})
    rules = {"excluded_match_pairs": [[2, 1]]}
    excluded = calculate_player_points(deepcopy(players), [1, 2], {}, set(),
                                      {"has_extra": True, "rule_settings": rules})
    assert ordinary[1]["Match Pt"] != 0
    for pid in players:
        for column in ("Match Front", "Match Back", "Match Total", "Match Extra", "Match Pt"):
            assert excluded[pid][column] == 0
        for column in ("Game Pt", "Putt Pt"):
            assert excluded[pid][column] == ordinary[pid][column]
    matrix = create_match_matrix(players, {}, set(), rules)
    assert matrix.loc["1", "2"] == matrix.loc["2", "1"] == "対戦なし"
    details = create_detailed_match_results(players, {}, set(), rules)
    assert details.iloc[0, 0] == details.iloc[1, 0] == "対戦なし"


def test_only_registered_total_only_pair_is_calculated():
    players = {pid: {"Player": str(pid), "Front Score": front, "Back Score": back,
                     "Total Score": front + back, "Extra Score": 0}
               for pid, front, back in [(1, 53, 56), (2, 51, 48), (11, 46, 46)]}
    handicaps = {(1, 2): 0, (2, 1): 0}
    total_only = {frozenset((1, 2))}
    result = calculate_player_points(deepcopy(players), [1, 2, 11], handicaps, total_only, {})
    assert [result[pid]["Match Pt"] for pid in (1, 2, 11)] == [-10, 10, 0]
    matrix = create_match_matrix(players, handicaps, total_only)
    assert matrix.loc["1", "11"] == matrix.loc["2", "11"] == "対戦なし"
    details = create_detailed_match_results(players, handicaps, total_only)
    assert details.iloc[0, 0] == "-10"
    assert details.iloc[1, 0] == "+10"
    assert details.iloc[2, 1] == details.iloc[2, 2] == "対戦なし"
