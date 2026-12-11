import pytest

from src.automata import DFA


def test_complete_table_preserves_symbol_order_and_snapshots_inputs():
    alphabet = ["β", "a"]
    accepting = [1]
    table = [[1, 0], [0, 1]]
    dfa = DFA(alphabet, 1, accepting, table)
    alphabet.reverse()
    accepting.clear()
    table[0][0] = 0
    assert dfa.alphabet == ("β", "a")
    assert dfa.initial == 1
    assert dfa.accepting == {1}
    assert dfa.transitions == ((1, 0), (0, 1))


@pytest.mark.parametrize("finals", [[], [0]])
def test_empty_alphabet_with_one_state(finals):
    assert DFA([], 0, finals, [[]]).transitions == ((),)


@pytest.mark.parametrize(
    ("changes", "message"),
    [
        ({"transitions": []}, "at least one state"),
        ({"transitions": [[0], []]}, r"transitions\[1\] width: expected 1"),
        ({"transitions": [[0, 0]]}, "width: expected 1"),
        ({"transitions": [[None]]}, "integer state"),
        ({"transitions": [[-1]]}, "integer state"),
        ({"transitions": [[1]]}, "integer state"),
        ({"transitions": [[True]]}, "integer state"),
        ({"transitions": [0]}, "must be an array"),
        ({"transitions": {}}, "must be an array"),
        ({"alphabet": "a"}, "must be an array"),
        ({"alphabet": ["a", "a"]}, "distinct"),
        ({"alphabet": ["ab"]}, "single Unicode"),
        ({"alphabet": [""]}, "single Unicode"),
        ({"alphabet": [1]}, "single Unicode"),
        ({"initial": 1}, "initial"),
        ({"initial": False}, "initial"),
        ({"accepting": [1]}, "accepting state"),
        ({"accepting": [0.0]}, "accepting state"),
        ({"accepting": 0}, "collection"),
    ],
)
def test_invalid_dfa(changes, message):
    fields = dict(alphabet=["a"], initial=0, accepting=[], transitions=[[0]])
    with pytest.raises(ValueError, match=message):
        DFA(**(fields | changes))
