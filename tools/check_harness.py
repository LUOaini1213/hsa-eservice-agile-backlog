"""Check that the acceptance-test harness can actually fail.

  --static   only the source check (fast)
  (default)  source check plus binding check

Source check: every @then step in tests/acceptance must assert something
(`assert` or Playwright `expect(...)`). A Then step that asserts nothing
passes against any prototype.

Binding check: pytest must collect exactly one test per executable scenario
run in features/executable (Scenario Outline rows count separately). A feature
file that is not bound to step definitions would otherwise be silently skipped.
"""
from __future__ import annotations

import ast
import re
import subprocess
import sys

from backlog import ROOT, load_features

STEPS = ROOT / "tests" / "acceptance" / "test_acceptance.py"


def _is_then(dec) -> bool:
    return isinstance(dec, ast.Call) and isinstance(dec.func, ast.Name) and dec.func.id == "then"


def _asserts(fn) -> bool:
    for node in ast.walk(fn):
        if isinstance(node, ast.Assert):
            return True
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "expect":
            return True
    return False


def static_check() -> list[str]:
    tree = ast.parse(STEPS.read_text(encoding="utf-8"))
    errs, n = [], 0
    for fn in tree.body:
        if isinstance(fn, ast.FunctionDef) and any(_is_then(d) for d in fn.decorator_list):
            n += 1
            if not _asserts(fn):
                errs.append(f"Then step '{fn.name}' (line {fn.lineno}) makes no assertion")
    if n == 0:
        errs.append("no Then steps found")
    return errs


def binding_check() -> list[str]:
    expected = sum(sc.executions for sc in load_features() if sc.executable)
    p = subprocess.run([sys.executable, "-m", "pytest", "tests/acceptance", "--collect-only", "-q"],
                       cwd=ROOT, capture_output=True, text=True)
    m = re.search(r"(\d+) tests? collected", p.stdout)
    got = int(m.group(1)) if m else -1
    if got != expected:
        return [f"pytest collected {got} acceptance tests but the feature files define {expected} executable runs"]
    return []


def main() -> int:
    errs = static_check()
    if "--static" not in sys.argv:
        errs += binding_check()
    if errs:
        print("FAIL harness:")
        for e in errs:
            print("  -", e)
        return 1
    print("ok harness: every Then step asserts" + ("" if "--static" in sys.argv else "; every executable scenario is bound"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
