"""Mutation check: plant known defects and require a check to catch each one.

A green CI run is only evidence if the checks can fail. Each mutant below is a
realistic mistake in the backlog, the acceptance criteria, the process models,
the prototype under test, the test harness, or the published numbers. For each
one the runner copies the repository to a temporary folder, applies the edit,
runs the check that should catch it and requires that check to report a finding.
A crash or a browser timeout is not a finding, so it does not count. It first
runs every check on an unmodified copy and requires them all to PASS.

  python tools/mutate.py                 # all mutants
  python tools/mutate.py --group bpmn    # one group
  python tools/mutate.py --list

Each edit must match exactly once, so a mutant can never silently become a
no-op after the files change.
"""
from __future__ import annotations

import argparse
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass

ROOT = pathlib.Path(__file__).resolve().parents[1]
PY = sys.executable

CHECKS = {
    "lint": [PY, "tools/lint_backlog.py"],
    "bpmn": [PY, "tools/validate_bpmn.py"],
    "acceptance": [PY, "-m", "pytest", "tests/acceptance", "-x", "-q"],
    "harness": [PY, "tools/check_harness.py", "--static"],
    "harness-bind": [PY, "tools/check_harness.py"],
    "generate": [PY, "tools/generate.py", "--check"],
    "readme": [PY, "tools/check_readme.py"],
    "render": [PY, "tools/render_diagrams.py", "--check"],
}


def reported(check: str, code: int, out: str) -> bool:
    """True if the check failed because it found something, not because it broke."""
    if code == 0:
        return False
    if check == "acceptance":
        return "AssertionError" in out
    return any(ln.startswith("FAIL") for ln in out.splitlines())


@dataclass
class Mutant:
    id: str
    group: str
    what: str
    file: str
    edits: list  # [(find, replace), ...]
    check: str


def m(id, group, what, file, find, replace, check):
    return Mutant(id, group, what, file, [(find, replace)], check)


MUTANTS: list[Mutant] = [
    # --- backlog: stories.yaml -------------------------------------------------
    m("B01", "backlog", "story loses its 'so that' (no stated value)", "backlog/stories.yaml",
      "    so_that: I am not sent to google.com or a 404 page at the moment I need the answer\n", "", "lint"),
    m("B02", "backlog", "estimate off the Fibonacci scale (4 points)", "backlog/stories.yaml",
      'estimate: {points: 5, relative_to: S-14, rationale: "Like S-14 it adds', 'estimate: {points: 4, relative_to: S-14, rationale: "Like S-14 it adds', "lint"),
    m("B03", "backlog", "WSJF score does not follow from its inputs", "backlog/stories.yaml",
      "score: 15.0}", "score: 51.0}", "lint"),
    m("B04", "backlog", "13-point story ticked as Small", "backlog/stories.yaml",
      'small: {ok: false, note: "13 points; split after a discovery spike."}', 'small: {ok: true, note: "13 points; split after a discovery spike."}', "lint"),
    m("B05", "backlog", "dependency on a story that does not exist", "backlog/stories.yaml",
      "depends_on: [S-29]\n    estimate: {points: 3", "depends_on: [S-99]\n    estimate: {points: 3", "lint"),
    m("B06", "backlog", "dependency cycle S-04 -> S-11 -> S-04", "backlog/stories.yaml",
      'depends_on: []\n    estimate: {points: 3, relative_to: S-14, rationale: "Same size as S-14: one question, one blocker',
      'depends_on: [S-11]\n    estimate: {points: 3, relative_to: S-14, rationale: "Same size as S-14: one question, one blocker', "lint"),
    m("B07", "backlog", "R1 story depends on an R2 story", "backlog/stories.yaml",
      "depends_on: [S-03, S-11]", "depends_on: [S-03, S-12]", "lint"),
    m("B08", "backlog", "unbuilt story claimed as built in the prototype", "backlog/stories.yaml",
      "implemented_in_prototype: false\n    depends_on: [S-05]", "implemented_in_prototype: true\n    depends_on: [S-05]", "lint"),
    m("B09", "backlog", "story cites a review issue that does not exist", "backlog/stories.yaml",
      "issues: [A-04]", "issues: [A-99]", "lint"),
    m("B10", "backlog", "Must-have story planned outside the first release", "backlog/stories.yaml",
      "release: R1\n    moscow: Must\n    implemented_in_prototype: false\n    depends_on: []\n    estimate: {points: 3",
      "release: R2\n    moscow: Must\n    implemented_in_prototype: false\n    depends_on: []\n    estimate: {points: 3", "lint"),
    m("B11", "backlog", "anchor story re-estimated without updating the anchor", "backlog/stories.yaml",
      "story: S-14\n      points: 3", "story: S-14\n      points: 5", "lint"),
    m("B12", "backlog", "horizontal slice (rules only) in a split", "backlog/stories.yaml",
      'title: "Class A: notification and licences only", points: 5, layers: [question, rules, result]}',
      'title: "Class A: notification and licences only", points: 5, layers: [rules]}', "lint"),
    m("B13", "backlog", "two split options marked as chosen", "backlog/stories.yaml",
      "      chosen: false\n      reason: Rejected for R1.", "      chosen: true\n      reason: Rejected for R1.", "lint"),
    m("B14", "backlog", "split loses scope (slices no longer add up to the parent)", "backlog/stories.yaml",
      "title: \"P1's exact case end to end, all facts known\", points: 13", "title: \"P1's exact case end to end, all facts known\", points: 8", "lint"),
    m("B15", "backlog", "YAML syntax error", "backlog/stories.yaml",
      "  - id: S-07\n    epic: E1", "  - id: S-07\n   epic: E1", "lint"),

    # --- acceptance criteria: feature files -------------------------------------
    m("G01", "gherkin", "misspelt Scenario keyword", "features/executable/checker_questions.feature",
      "  Scenario: A Class A importer answers only three questions", "  Scenaro: A Class A importer answers only three questions", "lint"),
    m("G02", "gherkin", "scenario with no steps", "features/spec/take_away.feature",
      "    Given I am on the result page with an Importer's licence and the IBR Condition 1 route\n"
      "    When I choose \"Start these applications in SHARE\"\n"
      "    Then I am asked to log in with Corppass\n"
      "    And the licence and registration applications open with my activity, class and approvals filled in\n", "", "lint"),
    m("G03", "gherkin", "scenario not traced to any story", "features/spec/adverse_event.feature",
      "  @S-33\n  Scenario: Consent accepts only one answer", "  Scenario: Consent accepts only one answer", "lint"),
    m("G04", "gherkin", "manual UAT scenario tagged as automated", "features/spec/manual_uat.feature",
      "  @S-14\n  Scenario: A finance colleague", "  @S-14 @executable\n  Scenario: A finance colleague", "lint"),
    m("G05", "gherkin", "scenario tagged with a story that does not exist", "features/executable/checker_trust.feature",
      "  @S-22 @executable", "  @S-42 @executable", "lint"),
    m("G06", "gherkin", "wrong expected figure in an acceptance criterion", "features/executable/checker_result.feature",
      'the indicative first-year fees are "$3,780"', 'the indicative first-year fees are "$3,870"', "acceptance"),

    # --- process models ------------------------------------------------------------
    m("D01", "bpmn", "sequence flow points at a missing node", "process/as-is.bpmn",
      'sourceRef="t_table" targetRef="t_guide"/>', 'sourceRef="t_table" targetRef="t_guidee"/>', "bpmn"),
    Mutant("D02", "bpmn", "element not in the BPMN 2.0 schema", "process/as-is.bpmn",
           [('<bpmn:userTask id="t_docs" name="Note documents for the route">', '<bpmn:humanTask id="t_docs" name="Note documents for the route">'),
            ('      <bpmn:outgoing>f11</bpmn:outgoing>\n    </bpmn:userTask>', '      <bpmn:outgoing>f11</bpmn:outgoing>\n    </bpmn:humanTask>')], "bpmn"),
    m("D03", "bpmn", "task missing from the diagram (no DI shape)", "process/as-is.bpmn",
      '      <bpmndi:BPMNShape id="t_fees_di" bpmnElement="t_fees"><dc:Bounds x="1670" y="90" width="120" height="80"/></bpmndi:BPMNShape>\n', "", "bpmn"),
    m("D04", "bpmn", "sequence flow deleted, leaving an orphan task", "process/as-is.bpmn",
      '    <bpmn:sequenceFlow id="f11" sourceRef="t_docs" targetRef="t_fees"/>\n', "", "bpmn"),
    m("D05", "bpmn", "unlabelled branch out of an exclusive gateway", "process/to-be.bpmn",
      '<bpmn:sequenceFlow id="f9" name="No" sourceRef="g_warn"', '<bpmn:sequenceFlow id="f9" sourceRef="g_warn"', "bpmn"),
    m("D06", "bpmn", "message flow inside one pool", "process/to-be.bpmn",
      'sourceRef="t_submit" targetRef="pool_share"/>', 'sourceRef="t_submit" targetRef="t_prepare"/>', "bpmn"),
    m("D07", "bpmn", "task placed in two lanes", "process/as-is.bpmn",
      '      <bpmn:lane id="lane_ca" name="Corppass administrator">\n',
      '      <bpmn:lane id="lane_ca" name="Corppass administrator">\n        <bpmn:flowNodeRef>t_docs</bpmn:flowNodeRef>\n', "bpmn"),

    m("D08", "uml", "UML sequence diagram syntax error", "uml/checker-sequence.mmd",
      "    P1->>UI: Open the checker", "    P1->>: Open the checker", "render"),
    m("D09", "bpmn", "To-Be BPMN changed without re-rendering its SVG", "process/to-be.bpmn",
      '<bpmn:sequenceFlow id="f18" sourceRef="t_submit" targetRef="end"/>',
      '<bpmn:sequenceFlow id="f18" sourceRef="t_submit" targetRef="end"/>\n    <bpmn:sequenceFlow id="f19" name="Rework" sourceRef="t_submit" targetRef="t_prepare"/>', "render"),

    # --- prototype under test (acceptance tests must catch these) -------------
    m("P01", "prototype", "licence fee transcribed wrong", "prototype/rules.js",
      "export const LICENCE_FEE = 1110;", "export const LICENCE_FEE = 1100;", "acceptance"),
    m("P02", "prototype", "application fee transcribed wrong", "prototype/rules.js",
      "export const APPLICATION_FEE = 560;", "export const APPLICATION_FEE = 650;", "acceptance"),
    m("P03", "prototype", "Class B immediate evaluation fee wrong", "prototype/rules.js",
      "B: { immediate: [1000, null]", "B: { immediate: [1100, null]", "acceptance"),
    m("P04", "prototype", "EU and TGA counted as two approvals for Class B", "prototype/rules.js",
      'if (a.deviceClass === "B" || a.mra !== "no") n -= 1;', 'if (a.deviceClass !== "B" && a.mra !== "no") n -= 1;', "acceptance"),
    m("P05", "prototype", "MRA question shown for Class B", "prototype/rules.js",
      'has(a.approvals, "TGA") && a.deviceClass !== "B",', 'has(a.approvals, "TGA"),', "acceptance"),
    m("P06", "prototype", "validation message changed", "prototype/app.js",
      '"Choose an option."', '"Please choose."', "acceptance"),
    m("P07", "prototype", "ticking an agency no longer clears 'None of these'", "prototype/app.js",
      "if (other !== input && (input.dataset.exclusive || other.dataset.exclusive)) other.checked = false;",
      "if (other !== input && input.dataset.exclusive) other.checked = false;", "acceptance"),
    m("P08", "prototype", "progress counter loses its upper bound", "prototype/app.js",
      "const upper = Math.max(now, visibleQuestions(guess).length);", "const upper = now;", "acceptance"),
    m("P09", "prototype", "focus not moved to the new question", "prototype/app.js",
      '  document.getElementById("qh").focus();\n', "", "acceptance"),
    m("P10", "prototype", "forfeiture warning dropped", "prototype/rules.js",
      "if (routes[0].forfeitWarning) {", "if (false && routes[0].forfeitWarning) {", "acceptance"),
    m("P11", "prototype", "retailers told they need a wholesaler's licence", "prototype/rules.js",
      'if (acts.includes("wholesale") || acts.includes("reexport")) {', 'if (acts.includes("wholesale") || acts.includes("reexport") || acts.includes("retail")) {', "acceptance"),
    m("P12", "prototype", "source links open in the same tab", "prototype/app.js",
      'class: "src", target: "_blank", rel: "noopener"', 'class: "src", rel: "noopener"', "acceptance"),
    m("P13", "prototype", "Back returns to the first question", "prototype/app.js",
      'onclick: () => { state.step -= 1; render(); } }, "Back")', 'onclick: () => { state.step = 0; render(); } }, "Back")', "acceptance"),
    m("P14", "prototype", "a document dropped from the checklist", "prototype/rules.js",
      '    "Letter of Authorisation",\n', "", "acceptance"),

    m("P15", "prototype", "safety issue ignored for IBR Condition 1", "prototype/rules.js",
      'n >= 1 && marketed && clean && neverRejected) add("ibr1"', 'n >= 1 && marketed && neverRejected) add("ibr1"', "acceptance"),
    m("P16", "prototype", "past rejection ignored for IBR Condition 1", "prototype/rules.js",
      'n >= 1 && marketed && clean && neverRejected) add("ibr1"', 'n >= 1 && marketed && clean) add("ibr1"', "acceptance"),
    m("P17", "prototype", "excluded implant offered the expedited Class D route", "prototype/rules.js",
      'if (!excluded && n >= 2 && neverRejected) add("edr"', 'if (n >= 2 && neverRejected) add("edr"', "acceptance"),
    m("P18", "prototype", "drug-device full evaluation fee wrong", "prototype/rules.js",
      'full: [75600, 310]', 'full: [76500, 310]', "acceptance"),
    m("P19", "prototype", "expedited Class D evaluation fee wrong", "prototype/rules.js",
      'edr: [5930, 180]', 'edr: [5390, 180]', "acceptance"),
    m("P20", "prototype", "abridged Class B evaluation fee wrong", "prototype/rules.js",
      'abridged: [2010, 100]', 'abridged: [2100, 100]', "acceptance"),
    m("P21", "prototype", "no warning that ACRA registration comes first", "prototype/rules.js",
      'if (a.acra === "no") blockers', 'if (false) blockers', "acceptance"),
    m("P22", "prototype", "manufacturer's licence omitted", "prototype/rules.js",
      'if (acts.includes("manufacture")) out.push', 'if (false) out.push', "acceptance"),
    m("P23", "prototype", "expedited Class C (ECR-2) evaluation fee wrong", "prototype/rules.js",
      'ecr2: [3340, 120]', 'ecr2: [3430, 120]', "acceptance"),
    m("P24", "prototype", "safety issue ignored for IBR Condition 2", "prototype/rules.js",
      'n >= 2 && clean && neverRejected) add("ibr2"', 'n >= 2 && neverRejected) add("ibr2"', "acceptance"),
    m("P25", "prototype", "past rejection ignored for IBR Condition 2", "prototype/rules.js",
      'n >= 2 && clean && neverRejected) add("ibr2"', 'n >= 2 && clean) add("ibr2"', "acceptance"),
    m("P26", "prototype", "safety issue ignored for a Class B mobile application", "prototype/rules.js",
      'app && n >= 1 && clean && neverRejected) add("ibrApp"', 'app && n >= 1 && neverRejected) add("ibrApp"', "acceptance"),
    m("P27", "prototype", "past rejection ignored for a Class B mobile application", "prototype/rules.js",
      'app && n >= 1 && clean && neverRejected) add("ibrApp"', 'app && n >= 1 && clean) add("ibrApp"', "acceptance"),
    m("P28", "prototype", "safety issue ignored for a Class C mobile application", "prototype/rules.js",
      'app && n >= 1 && clean && neverRejected) add("cImmediateApp"', 'app && n >= 1 && neverRejected) add("cImmediateApp"', "acceptance"),
    m("P29", "prototype", "past rejection ignored for a Class C mobile application", "prototype/rules.js",
      'app && n >= 1 && clean && neverRejected) add("cImmediateApp"', 'app && n >= 1 && clean) add("cImmediateApp"', "acceptance"),
    m("P30", "prototype", "safety issue ignored for ECR-1", "prototype/rules.js",
      'n >= 1 && marketed && clean && neverRejected) add("ecr1"', 'n >= 1 && marketed && neverRejected) add("ecr1"', "acceptance"),
    m("P31", "prototype", "past rejection ignored for ECR-1", "prototype/rules.js",
      'n >= 1 && marketed && clean && neverRejected) add("ecr1"', 'n >= 1 && marketed && clean) add("ecr1"', "acceptance"),
    m("P32", "prototype", "excluded joint implant offered ECR-1", "prototype/rules.js",
      'if (!excluded && n >= 1 && marketed && clean && neverRejected) add("ecr1"', 'if (n >= 1 && marketed && clean && neverRejected) add("ecr1"', "acceptance"),
    m("P33", "prototype", "past rejection ignored for ECR-2 (stricter reading not applied)", "prototype/rules.js",
      'if (!excluded && n >= 2 && neverRejected) add("ecr2"', 'if (!excluded && n >= 2) add("ecr2"', "acceptance"),
    m("P34", "prototype", "excluded joint implant offered ECR-2", "prototype/rules.js",
      'if (!excluded && n >= 2 && neverRejected) add("ecr2"', 'if (n >= 2 && neverRejected) add("ecr2"', "acceptance"),
    m("P35", "prototype", "past rejection ignored for EDR (stricter reading not applied)", "prototype/rules.js",
      'if (!excluded && n >= 2 && neverRejected) add("edr"', 'if (!excluded && n >= 2) add("edr"', "acceptance"),
    m("P36", "prototype", "false conflict warning for IBR Condition 2", "prototype/rules.js",
      'add("ibr2", "immediate", t, { forfeitWarning: true });',
      'add("ibr2", "immediate", t, { forfeitWarning: true, sourcesDiffer: "S03 and S06 differ." });', "acceptance"),
    m("P37", "prototype", "no answer for retail plus re-export", "prototype/rules.js",
      '} else if (acts.includes("retail") && !supplies(a)) {', '} else if (false) {', "acceptance"),

    # --- test harness --------------------------------------------------------------
    m("H01", "harness", "a Then step's assertion removed", "tests/acceptance/test_acceptance.py",
      "    assert m and m.group(1) == amount, text\n", "    pass\n", "harness"),
    m("H02", "harness", "a feature file no longer bound to the tests", "tests/acceptance/test_acceptance.py",
      'scenarios("checker_trust.feature")\n', "", "harness-bind"),
    m("H03", "harness", "test server serves the wrong folder", "tests/acceptance/conftest.py",
      'os.environ.get("PROTOTYPE_DIR", ROOT / "prototype")', 'os.environ.get("PROTOTYPE_DIR", ROOT / "docs")', "acceptance"),

    # --- release forecast and published numbers -----------------------------------
    m("F01", "forecast", "velocity range inverted", "release/assumptions.yaml",
      "  low: 8 ", "  low: 16 ", "generate"),
    m("F02", "forecast", "burn-up chart no longer labelled as a forecast", "release/burnup-forecast.svg",
      "FORECAST burn-up: assumed velocity, not actuals", "Burn-up", "generate"),
    m("F03", "forecast", "story points changed without regenerating the release plan", "backlog/stories.yaml",
      'estimate: {points: 5, relative_to: S-14, rationale: "Bigger than S-14: state encoding',
      'estimate: {points: 8, relative_to: S-14, rationale: "Bigger than S-14: state encoding', "generate"),
    m("R01", "readme", "README quotes a wrong story count", "README.md",
      "**34 user stories**", "**35 user stories**", "readme"),
]


def copy_repo(dst: pathlib.Path):
    ignore = shutil.ignore_patterns(".git", ".venv", "node_modules", "__pycache__", ".pytest_cache")
    shutil.copytree(ROOT, dst, ignore=ignore)


def run(check: str, cwd: pathlib.Path) -> tuple[int, str]:
    env = {**os.environ, "NODE_MODULES_DIR": str(ROOT / "node_modules"), "PYTHONIOENCODING": "utf-8"}
    p = subprocess.run(CHECKS[check], cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env)
    return p.returncode, (p.stdout + p.stderr)


def apply(mut: Mutant, root: pathlib.Path):
    path = root / mut.file
    text = path.read_text(encoding="utf-8")
    for find, repl in mut.edits:
        n = text.count(find)
        if n != 1:
            raise RuntimeError(f"{mut.id}: edit matches {n} times in {mut.file}, expected exactly 1")
        text = text.replace(find, repl)
    path.write_text(text, encoding="utf-8", newline="\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--group", choices=sorted({x.group for x in MUTANTS}))
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args()
    muts = [x for x in MUTANTS if not args.group or x.group == args.group]
    if args.list:
        for x in muts:
            print(f"{x.id} [{x.group}] {x.what} -> caught by '{x.check}'")
        return 0
    with tempfile.TemporaryDirectory() as tmp:
        base = pathlib.Path(tmp) / "baseline"
        copy_repo(base)
        for check in sorted({x.check for x in muts}):
            code, out = run(check, base)
            if code != 0:
                print(f"FAIL baseline: check '{check}' fails on the unmodified repository:\n{out[-2000:]}")
                return 1
        print(f"baseline: {len({x.check for x in muts})} checks pass on the unmodified repository")
        survivors = []
        for x in muts:
            work = pathlib.Path(tmp) / x.id
            copy_repo(work)
            apply(x, work)
            t = time.time()
            code, out = run(x.check, work)
            caught = reported(x.check, code, out)
            last = [ln for ln in out.strip().splitlines() if ln.strip()]
            why = next((ln.strip() for ln in last if ln.strip().startswith(("-", "FAIL", "E ", "FAILED"))), last[-1] if last else "")
            print(f"{'caught  ' if caught else 'SURVIVED'} {x.id} [{x.group}] {x.what} ({x.check}, {time.time() - t:.0f}s): {why[:150]}")
            if not caught:
                survivors.append(x.id)
            shutil.rmtree(work, ignore_errors=True)
    if survivors:
        print(f"FAIL mutation check: {len(survivors)} of {len(muts)} planted defects survived: {', '.join(survivors)}")
        return 1
    print(f"ok mutation check: all {len(muts)} planted defects were caught")
    return 0


if __name__ == "__main__":
    sys.exit(main())
