"""Validate backlog/stories.yaml and the feature files, and check they agree.

Checks, in order:
  1. JSON Schema (schemas/stories.schema.json).
  2. Gherkin parse of every feature file (official parser).
  3. Cross-references: personas, epics, story-map cells, review issue IDs,
     releases, dependencies (exist, acyclic, never on a later release).
  4. Prioritisation: MoSCoW vs release, WSJF score recomputed from its inputs.
  5. Estimation: Fibonacci points (schema), anchors consistent, every estimate
     is relative to an anchor.
  6. INVEST: each claim is checked against the data it describes.
  7. Acceptance criteria: every story has a scenario; stories built in the
     prototype have an executable one, unbuilt stories have none.
  8. Vertical slicing: one chosen split, scope preserved, every slice vertical.

Exit status 1 with a list of problems if anything fails.
"""
from __future__ import annotations

import json
import sys

import jsonschema

from backlog import ROOT, load_backlog, load_features, load_issue_ids


def lint(data: dict, scenarios, issue_ids: set[str]) -> list[str]:
    errs: list[str] = []
    schema = json.loads((ROOT / "schemas" / "stories.schema.json").read_text(encoding="utf-8"))
    for e in jsonschema.Draft202012Validator(schema).iter_errors(data):
        errs.append(f"schema: {'/'.join(map(str, e.absolute_path))}: {e.message}")
    if errs:
        return errs  # later checks assume the shape is right

    stories = data["stories"]
    by_id = {}
    for s in stories:
        if s["id"] in by_id:
            errs.append(f"{s['id']}: duplicate story id")
        by_id[s["id"]] = s
    personas = {p["id"] for p in data["personas"]}
    epics = {e["id"] for e in data["epics"]}
    releases = [r["id"] for r in data["releases"]]
    rank = {r: i for i, r in enumerate(releases)}
    cells = {(a["activity"], st) for a in data["story_map"] for st in a["steps"]}

    for e in data["epics"]:
        for i in e["issues"]:
            if i not in issue_ids:
                errs.append(f"{e['id']}: issue {i} is not in the review's issue log")
        if not any(s["epic"] == e["id"] for s in stories):
            errs.append(f"{e['id']}: epic has no stories")

    # --- per-story checks ----------------------------------------------------
    by_story: dict[str, list] = {sid: [] for sid in by_id}
    for sc in scenarios:
        if not sc.stories:
            errs.append(f"{sc.file}:{sc.line}: scenario '{sc.name}' is not tagged with a story")
        for sid in sc.stories:
            if sid not in by_story:
                errs.append(f"{sc.file}:{sc.line}: tag @{sid} names no story")
            else:
                by_story[sid].append(sc)
        in_exec_dir = sc.file.startswith("features/executable/")
        if sc.executable != in_exec_dir:
            errs.append(f"{sc.file}:{sc.line}: @executable tag and folder disagree")
        if not in_exec_dir and "@spec" not in sc.tags:
            errs.append(f"{sc.file}:{sc.line}: specification scenario lacks @spec")

    anchors = {a["story"]: a["points"] for a in data["estimation"]["anchors"]}
    for aid, pts in anchors.items():
        if aid not in by_id:
            errs.append(f"anchor {aid} is not a story")
        elif by_id[aid]["estimate"]["points"] != pts:
            errs.append(f"anchor {aid}: anchor says {pts} points, story says {by_id[aid]['estimate']['points']}")
        elif by_id[aid]["estimate"]["relative_to"] != aid:
            errs.append(f"anchor {aid}: an anchor is estimated relative to itself")

    for s in stories:
        sid = s["id"]
        pts = s["estimate"]["points"]
        if s["as_a"] not in personas:
            errs.append(f"{sid}: persona {s['as_a']} not defined")
        if s["epic"] not in epics:
            errs.append(f"{sid}: epic {s['epic']} not defined")
        if (s["map"]["activity"], s["map"]["step"]) not in cells:
            errs.append(f"{sid}: story-map cell {s['map']} not in the backbone")
        for i in s["issues"]:
            if i not in issue_ids:
                errs.append(f"{sid}: issue {i} is not in the review's issue log")

        # release and MoSCoW
        if s["moscow"] == "Won't":
            if s["release"] is not None:
                errs.append(f"{sid}: a Won't story cannot be in a release")
        else:
            if s["release"] not in rank:
                errs.append(f"{sid}: release {s['release']} not defined")
            if s["moscow"] == "Must" and s["release"] != releases[0]:
                errs.append(f"{sid}: a Must story belongs in the first release ({releases[0]})")

        # dependencies
        for d in s["depends_on"]:
            if d == sid:
                errs.append(f"{sid}: depends on itself")
            elif d not in by_id:
                errs.append(f"{sid}: depends on unknown story {d}")
            elif s["release"] is not None:
                dr = by_id[d]["release"]
                if dr is None or rank.get(dr, 99) > rank.get(s["release"], 99):
                    errs.append(f"{sid}: depends on {d}, which is planned in a later release ({dr})")

        # WSJF
        w = s["wsjf"]
        expected = round((w["business_value"] + w["time_criticality"] + w["risk_reduction"]) / pts, 2)
        if abs(w["score"] - expected) > 0.005:
            errs.append(f"{sid}: WSJF score {w['score']} but inputs give {expected}")

        # estimation
        if s["estimate"]["relative_to"] not in anchors:
            errs.append(f"{sid}: estimated relative to {s['estimate']['relative_to']}, which is not an anchor story")

        # INVEST, each claim checked against the data
        inv = s["invest"]
        same_release_deps = [d for d in s["depends_on"] if d in by_id and by_id[d]["release"] == s["release"]]
        unknown_deps = s["release"] is None and bool(s["depends_on"])
        independent = not same_release_deps and not unknown_deps
        if inv["independent"]["ok"] != independent:
            errs.append(f"{sid}: INVEST independent={inv['independent']['ok']} but same-release dependencies are {same_release_deps or 'none'}")
        if inv["small"]["ok"] != (pts <= 8):
            errs.append(f"{sid}: INVEST small={inv['small']['ok']} but the estimate is {pts} points (sprint limit 8)")
        if not inv["small"]["ok"] and s["moscow"] != "Won't":
            errs.append(f"{sid}: a story that is not small must be split before it is planned into a release")
        if not inv["valuable"]["ok"]:
            errs.append(f"{sid}: a story that is not valuable to a persona does not belong in the backlog")
        if not inv["estimable"]["ok"]:
            errs.append(f"{sid}: an inestimable story needs a spike, not a release slot")
        has_ac = bool(by_story.get(sid))
        if inv["testable"]["ok"] != has_ac:
            errs.append(f"{sid}: INVEST testable={inv['testable']['ok']} but it has {len(by_story.get(sid, []))} acceptance scenarios")
        if not has_ac:
            errs.append(f"{sid}: no acceptance scenario")

        executable = [sc for sc in by_story.get(sid, []) if sc.executable]
        if s["implemented_in_prototype"] and not executable:
            errs.append(f"{sid}: marked as built in the prototype but has no executable scenario")
        if not s["implemented_in_prototype"] and executable:
            errs.append(f"{sid}: has executable scenarios but is marked as not built")

    # dependency cycles
    state: dict[str, int] = {}

    def visit(n: str, path: list[str]):
        if state.get(n) == 1:
            errs.append("dependency cycle: " + " -> ".join(path + [n]))
            return
        if state.get(n) == 2 or n not in by_id:
            return
        state[n] = 1
        for d in by_id[n]["depends_on"]:
            visit(d, path + [n])
        state[n] = 2

    for sid in by_id:
        visit(sid, [])

    # --- vertical slicing ------------------------------------------------------
    sp = data["splitting"]
    chosen = [o for o in sp["options"] if o["chosen"]]
    if len(chosen) != 1:
        errs.append(f"splitting: exactly one option must be chosen, found {len(chosen)}")
    dims = [o["dimension"] for o in sp["options"]]
    if len(set(dims)) != len(dims):
        errs.append("splitting: options must split along different dimensions")
    for o in sp["options"]:
        total = sum(sl["points"] for sl in o["slices"])
        if total != sp["parent"]["points"]:
            errs.append(f"splitting {o['id']}: slices total {total} points, parent is {sp['parent']['points']} (scope must be preserved)")
        for sl in o["slices"]:
            if not {"question", "result"} <= set(sl["layers"]):
                errs.append(f"splitting {sl['id']}: horizontal slice (layers {sl['layers']}); a vertical slice runs from question to result")
            if o["chosen"]:
                if not sl.get("stories"):
                    errs.append(f"splitting {sl['id']}: the chosen option must map slices to backlog stories")
                    continue
                pts = sum(by_id[x]["estimate"]["points"] for x in sl["stories"] if x in by_id)
                if pts != sl["points"]:
                    errs.append(f"splitting {sl['id']}: {sl['points']} points but its stories total {pts}")
    return errs


def main() -> int:
    try:
        scenarios = load_features()
    except Exception as e:  # gherkin syntax errors
        print(f"FAIL gherkin parse: {e}")
        return 1
    try:
        data = load_backlog()
    except Exception as e:  # YAML syntax errors
        print(f"FAIL backlog YAML: {e}")
        return 1
    errs = lint(data, scenarios, load_issue_ids())
    if errs:
        print(f"FAIL backlog lint: {len(errs)} problem(s)")
        for e in errs:
            print("  -", e)
        return 1
    print(f"ok backlog lint: {len(data['stories'])} stories, {len(scenarios)} scenarios "
          f"({sum(s.executable for s in scenarios)} executable) parsed and cross-checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
