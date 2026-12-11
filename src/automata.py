"""Complete DFAs with zero-based states and an ordered alphabet."""

from dataclasses import dataclass


def _array(value, field):
    if not isinstance(value, (list, tuple)):
        raise ValueError(f"{field} must be an array")
    return tuple(value)


def _check_state(state, size, field):
    if type(state) is not int or not 0 <= state < size:
        raise ValueError(f"{field} must be an integer state in [0, {size})")


@dataclass(frozen=True, slots=True)
class DFA:
    """Row q, column j gives the successor of q on alphabet[j].

    The number of rows declares the states. Construction validates every
    row, including unreachable ones, and snapshots mutable input arrays.
    To load a specification example, use DFA(data["alphabet"], **data["target"]).
    """

    alphabet: tuple[str, ...]
    initial: int
    accepting: frozenset[int]
    transitions: tuple[tuple[int, ...], ...]

    def __post_init__(self):
        alphabet = _array(self.alphabet, "alphabet")
        if any(not isinstance(symbol, str) or len(symbol) != 1 for symbol in alphabet):
            raise ValueError("alphabet symbols must be single Unicode characters")
        if len(set(alphabet)) != len(alphabet):
            raise ValueError("alphabet symbols must be distinct")

        rows = _array(self.transitions, "transitions")
        size = len(rows)
        if size == 0:
            raise ValueError("transitions must declare at least one state")
        _check_state(self.initial, size, "initial")

        if not isinstance(self.accepting, (list, tuple, set, frozenset)):
            raise ValueError("accepting must be a collection of states")
        for state in self.accepting:
            _check_state(state, size, "accepting state")

        table = []
        for state, row in enumerate(rows):
            row = _array(row, f"transitions[{state}]")
            if len(row) != len(alphabet):
                raise ValueError(f"transitions[{state}] width: expected {len(alphabet)}, got {len(row)}")
            for column, target in enumerate(row):
                _check_state(target, size, f"transitions[{state}][{column}]")
            table.append(row)

        object.__setattr__(self, "alphabet", alphabet)
        object.__setattr__(self, "accepting", frozenset(self.accepting))
        object.__setattr__(self, "transitions", tuple(table))
