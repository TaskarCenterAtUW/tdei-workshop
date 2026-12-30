#!/usr/bin/env python3
"""Checks that every TDEI library function the notebooks use still exists and takes the same arguments.

Run it after scripts/generate_client.py. It doesn't contact TDEI. Exit code 1 if anything is missing.
"""
import ast
import inspect
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import tdei_client  # noqa: E402
import tdei_helpers  # noqa: E402, F401  (its imports from the library must work too)


def class_name(node):
    """Return "OSWApi" for code like OSWApi(tdei), if the library has that class."""
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and hasattr(tdei_client, node.func.id):
        return node.func.id
    return None


def check(path):
    problems, count = [], 0
    code = []
    for cell in json.loads(path.read_text())["cells"]:
        if cell["cell_type"] == "code":
            code += ["" if line.lstrip().startswith(("!", "%")) else line for line in "".join(cell["source"]).splitlines()]
    tree = ast.parse("\n".join(code))
    variables = {}  # for example osw -> OSWApi
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom) and node.module == "tdei_client":
            problems += [f"{a.name} is gone from the library" for a in node.names if not hasattr(tdei_client, a.name)]
        if isinstance(node, ast.Assign) and class_name(node.value):
            variables.update({t.id: class_name(node.value) for t in node.targets if isinstance(t, ast.Name)})
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
            continue
        owner = node.func.value
        group = variables.get(owner.id) if isinstance(owner, ast.Name) else class_name(owner)
        if not group or not group.endswith("Api"):
            continue
        count += 1
        name = f"{group}.{node.func.attr}()"
        function = getattr(getattr(tdei_client, group), node.func.attr, None)
        if function is None:
            problems.append(f"{name} is gone from the library")
            continue
        try:
            inspect.signature(function).bind(None, *node.args, **{k.arg: k.value for k in node.keywords})
        except TypeError as error:
            problems.append(f"{name}: {error}")
    return count, problems


def main():
    failed = False
    for path in sorted((ROOT / "notebooks").glob("*.ipynb")):
        count, problems = check(path)
        print(f"{'FAILED' if problems else 'ok':6} {path.relative_to(ROOT)} ({count} library calls)")
        for problem in problems:
            print(f"       - {problem}")
        failed |= bool(problems)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
