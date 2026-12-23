"""Check that every bold number in README.md, and the assumed velocity, match metrics.json.

Each rule is a regex with the number(s) in groups, and the metric(s) they must
equal. Any bold text containing a digit that no rule covers also fails, so a
new number cannot be added to the README without a check.
"""
from __future__ import annotations

import json
import re
import sys

from backlog import ROOT


def rules(m):
    fc = m["forecast"]
    return [
        (r"\*\*(\d+) user stories\*\*", [m["stories"]]),
        (r"in \*\*(\d+) epics\*\*", [m["epics"]]),
        (r"\*\*(\d+) story points\*\* planned", [m["story_points_planned"]]),
        (r"across \*\*(\d+) releases\*\*", [m["releases"]]),
        (r"\*\*(\d+) Must\*\*", [m["moscow"]["Must"]]),
        (r"\*\*(\d+) Should\*\*", [m["moscow"]["Should"]]),
        (r"\*\*(\d+) Could\*\*", [m["moscow"]["Could"]]),
        (r"\*\*(\d+) Won't\*\*", [m["moscow"]["Won't"]]),
        (r"\*\*(\d+) Gherkin scenarios\*\*", [m["scenarios"]]),
        (r"\*\*(\d+)\*\* of them are executable", [m["scenarios_executable"]]),
        (r"\*\*(\d+) automated runs\*\*", [m["executable_test_cases"]]),
        (r"The other \*\*(\d+)\*\* specify", [m["scenarios_spec_only"]]),
        (r"\*\*(\d+) of (\d+)\*\* stories are already built", [m["stories_built_in_prototype"], m["stories"]]),
        (r"assumed (\d+)–(\d+) points per two-week sprint", [m["velocity"]["low"], m["velocity"]["high"]]),
        (r"R1 in \*\*(\d+) to (\d+) sprints\*\*", [fc["R1"]["high"], fc["R1"]["low"]]),
        (r"all three releases in \*\*(\d+) to (\d+) sprints\*\*", [fc["R3"]["high"], fc["R3"]["low"]]),
        (r"Plants \*\*(\d+) defects\*\*", [m["mutants"]]),
    ]


def main() -> int:
    m = json.loads((ROOT / "metrics.json").read_text(encoding="utf-8"))
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    errs, covered = [], set()
    for pattern, expected in rules(m):
        hits = list(re.finditer(pattern, text))
        if len(hits) != 1:
            errs.append(f"expected one match for /{pattern}/, found {len(hits)}")
            continue
        got = [int(g) for g in hits[0].groups()]
        if got != expected:
            errs.append(f"README says {got} for /{pattern}/ but metrics.json says {expected}")
        covered.update(range(*hits[0].span()))
    for bold in re.finditer(r"\*\*([^*\n]+?)\*\*", text):
        if re.search(r"\d", bold.group(1)) and not set(range(*bold.span())) & covered:
            errs.append(f"bold number not covered by any rule: {bold.group(0)}")
    if errs:
        print("FAIL README numbers:")
        for e in errs:
            print("  -", e)
        return 1
    print(f"ok README: {len(rules(m))} quoted numbers match metrics.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
