# SAT-based DFA learning and decomposition

This project studies two questions about complete deterministic finite automata. How few states suffice to explain a labeled sample? Can several smaller automata recognize a given language by intersection?

**Current milestone (day 2):** the specification, development environment and validated DFA data model are available. The planned learner will search state counts in ascending order using SAT. The planned decomposition procedure will refine candidates with counterexamples until exact equivalence or a bounded impossibility proof.

Read the [specification and worked examples](docs/spec.md) for the input format, guarantees and limits. Solver timings and benchmark results will be reported after implementation.

## Set up and check the environment

Use Python 3.12 and install Graphviz so that `dot` is on PATH. From the repository root on Linux or macOS:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

The smoke tests submit satisfiable and unsatisfiable formulas to Z3 and render a tiny DOT graph to SVG. The DFA tests cover complete and malformed tables, invalid states, Unicode symbols and the empty alphabet.

## Construct a complete DFA

From the repository root:

```python
from src.automata import DFA

even_a = DFA(alphabet=["a"], initial=0, accepting=[0], transitions=[[1], [0]])
assert even_a.transitions[0][0] == 1
```

Each row declares one state and needs one destination per alphabet symbol. Invalid inputs raise `ValueError` on construction. The validated model stores immutable copies of the alphabet, accepting states and transition table.
