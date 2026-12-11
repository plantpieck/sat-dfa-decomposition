import subprocess
from xml.etree import ElementTree

import z3


def test_solver_backend():
    value = z3.Bool("value")
    solver = z3.Solver()
    solver.add(value)
    assert solver.check() == z3.sat
    solver.add(z3.Not(value))
    assert solver.check() == z3.unsat


def test_graphviz_renderer():
    result = subprocess.run(
        ["dot", "-Tsvg"],
        input="digraph { start -> accept }",
        text=True,
        capture_output=True,
        check=True,
    )
    assert ElementTree.fromstring(result.stdout).tag == "{http://www.w3.org/2000/svg}svg"
