#!/usr/bin/env python3
"""Checks every notebook before it is merged.

- the file is valid notebook JSON
- every code cell is valid Python (Colab "!" and "%" lines are skipped)
- no outputs are saved (outputs can leak keys or personal data, and make diffs noisy)
- nothing that looks like a secret is written into the notebook
Exit code 1 if any check fails.
"""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET_PATTERNS = [
    re.compile(r"""(api[_-]?key|password|token|secret)\s*=\s*['"][^'"<{]{8,}['"]""", re.I),
    re.compile(r"eyJ[A-Za-z0-9_-]{20,}\.[A-Za-z0-9_-]{20,}"),  # JWT-looking strings
]


def check(path):
    problems = []
    try:
        nb = json.loads(path.read_text())
    except json.JSONDecodeError as e:
        return [f"not valid JSON: {e}"]
    if "cells" not in nb:
        return ["no cells found"]
    for i, cell in enumerate(nb["cells"], 1):
        src = "".join(cell.get("source", []))
        for pat in SECRET_PATTERNS:
            if pat.search(src):
                problems.append(f"cell {i}: looks like a secret is written in the notebook")
        if cell.get("cell_type") != "code":
            continue
        if cell.get("outputs"):
            problems.append(f"cell {i}: has saved outputs (clear outputs before committing)")
        code = "\n".join(
            "" if line.lstrip().startswith(("!", "%")) else line for line in src.splitlines()
        )
        try:
            ast.parse(code)
        except SyntaxError as e:
            problems.append(f"cell {i}: syntax error on line {e.lineno}: {e.msg}")
    return problems


def main():
    notebooks = sorted((ROOT / "notebooks").glob("*.ipynb"))
    failed = False
    for nb in notebooks:
        problems = check(nb)
        status = "ok" if not problems else "FAILED"
        print(f"{status:6} {nb.relative_to(ROOT)}")
        for p in problems:
            print(f"       - {p}")
        failed |= bool(problems)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
