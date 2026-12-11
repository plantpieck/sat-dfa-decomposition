# SAT-based DFA learning and decomposition

This project studies two questions about complete deterministic finite automata. How few states suffice to explain a labeled sample? Can several smaller automata recognize a given language by intersection?

**Day 1 milestone:** formal specification and development environment. The planned learner will search state counts in ascending order using SAT. The planned decomposition procedure will refine candidates with counterexamples until exact equivalence or a bounded impossibility proof.

Read the [specification and worked examples](docs/spec.md) for the input format, guarantees and limits. Solver timings and benchmark results will be reported after implementation.

## Set up and check the environment

Use Python 3.12 and install Graphviz so that `dot` is on PATH. From the repository root on Linux or macOS:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
```

The smoke tests submit satisfiable and unsatisfiable formulas to Z3 and render a tiny DOT graph to SVG. A passing run reports two passed tests.
