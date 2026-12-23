"""Generate every derived artefact from backlog/stories.yaml and the feature files.

  python tools/generate.py          # write
  python tools/generate.py --check  # fail if any committed artefact is stale

Outputs:
  backlog/story-map.md        story map (backbone x release)
  backlog/backlog.md          ordered backlog with INVEST, WSJF and estimates
  backlog/jira-import.csv     Jira Cloud CSV import (Issue Id / Parent Id hierarchy)
  release/forecast.json       forecast numbers (the burn-up chart is drawn from this)
  release/burnup-forecast.svg/png
  release/release-plan.md     tables between GENERATED markers
  metrics.json                every number the README quotes
  docs/index.html, docs/assets/*   GitHub Pages view
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import html
import io
import json
import math
import shutil
import sys

import yaml

from backlog import ROOT, load_backlog, load_features

GEN_START = "<!-- GENERATED:START -->"
GEN_END = "<!-- GENERATED:END -->"


def ordered(stories, releases):
    """Release by release; within a release, highest WSJF first among the
    stories whose same-release dependencies are already placed."""
    rank = {r["id"]: i for i, r in enumerate(releases)}
    out = []
    for rid in [r["id"] for r in releases] + [None]:
        todo = [s for s in stories if s["release"] == rid]
        ids = {s["id"] for s in todo}
        placed: set[str] = set()
        while todo:
            ready = [s for s in todo if all(d in placed or d not in ids for d in s["depends_on"])] or todo
            nxt = sorted(ready, key=lambda s: (-s["wsjf"]["score"], s["id"]))[0]
            out.append(nxt)
            placed.add(nxt["id"])
            todo.remove(nxt)
    assert len(out) == len(stories) and all(s["release"] in rank or s["release"] is None for s in out)
    return out


def release_points(data):
    out = {}
    for r in data["releases"]:
        out[r["id"]] = sum(s["estimate"]["points"] for s in data["stories"] if s["release"] == r["id"])
    return out


# ------------------------------------------------------------------ backlog --
def story_map_md(data) -> str:
    acts = [a["activity"] for a in data["story_map"]]
    lines = ["# User story map", "",
             "Generated from `backlog/stories.yaml` by `tools/generate.py`; do not edit by hand.", "",
             "Read left to right for the user's journey (backbone), top to bottom for priority. "
             "Each row below the backbone is a release; a release is a thin slice across the whole journey, "
             "not a finished column. Stories marked with a check mark are built in the prototype and have executable acceptance tests.", "",
             "| Release | " + " | ".join(acts) + " |",
             "|---|" + "---|" * len(acts),
             "| *Steps* | " + " | ".join("<br>".join(f"*{st}*" for st in a["steps"]) for a in data["story_map"]) + " |"]
    rows = [(r["id"], f"**{r['id']}** {r['name']}") for r in data["releases"]] + [(None, "**Won't (this time)**")]
    for rid, label in rows:
        cells = []
        for a in acts:
            items = [s for s in ordered(data["stories"], data["releases"]) if s["release"] == rid and s["map"]["activity"] == a]
            cells.append("<br>".join(f"{s['id']} {s['title']} ({s['estimate']['points']}){' ✓' if s['implemented_in_prototype'] else ''}" for s in items) or " ")
        lines.append(f"| {label} | " + " | ".join(cells) + " |")
    lines += ["", "Numbers in brackets are story points. Release goals:", ""]
    for r in data["releases"]:
        lines.append(f"- **{r['id']} {r['name']}.** {r['goal']}")
    return "\n".join(lines) + "\n"


def backlog_md(data, scenarios) -> str:
    by_story = {}
    for sc in scenarios:
        for sid in sc.stories:
            by_story.setdefault(sid, []).append(sc)
    personas = {p["id"]: p["name"] for p in data["personas"]}
    lines = ["# Ordered product backlog", "",
             "Generated from `backlog/stories.yaml` by `tools/generate.py`; do not edit by hand.", "",
             "Order: release, then WSJF (cost of delay / job size), highest first, except that a story never comes before a same-release story it depends on. "
             "WSJF inputs use the modified Fibonacci scale 1-20 and are the author's assumptions for discussion in the inception workshop. "
             "INVEST columns are lint-checked against the data: *I* = no dependency inside the same release, *S* = 8 points or fewer, *T* = has acceptance scenarios.", "",
             "| # | Story | Epic | Release | MoSCoW | Points | BV+TC+RR | WSJF | I | N | V | E | S | T | AC (exec/spec) | Built |",
             "|---|---|---|---|---|---:|---|---:|---|---|---|---|---|---|---|---|"]
    tick = lambda b: "✓" if b else "✗"
    for i, s in enumerate(ordered(data["stories"], data["releases"]), 1):
        w = s["wsjf"]
        inv = s["invest"]
        scs = by_story.get(s["id"], [])
        ex = sum(sc.executable for sc in scs)
        lines.append(
            f"| {i} | **{s['id']}** {s['title']} | {s['epic']} | {s['release'] or '-'} | {s['moscow']} | {s['estimate']['points']} | "
            f"{w['business_value']}+{w['time_criticality']}+{w['risk_reduction']} | {w['score']:.2f} | "
            + " | ".join(tick(inv[k]["ok"]) for k in ["independent", "negotiable", "valuable", "estimable", "small", "testable"])
            + f" | {ex}/{len(scs) - ex} | {'yes' if s['implemented_in_prototype'] else 'no'} |")
    lines += ["", "## Story cards", ""]
    for s in ordered(data["stories"], data["releases"]):
        lines += [f"### {s['id']} {s['title']}", "",
                  f"**As** {s['as_a']} ({personas[s['as_a']]}), **I want** {s['i_want']}, **so that** {s['so_that']}.", "",
                  f"- Epic {s['epic']} · {s['release'] or 'not planned'} · {s['moscow']} · {s['estimate']['points']} points "
                  f"(relative to {s['estimate']['relative_to']}: {s['estimate']['rationale']})",
                  f"- WSJF {s['wsjf']['score']:.2f}: {s['wsjf_rationale']}",
                  f"- Depends on: {', '.join(s['depends_on']) or 'nothing'} · Review issues: {', '.join(s['issues']) or 'none'}",
                  "- Acceptance: " + ("; ".join(f"[{sc.name}](../{sc.file}#L{sc.line}){' (executable)' if sc.executable else ''}" for sc in by_story.get(s["id"], [])) or "none"),
                  "- INVEST notes: " + "; ".join(f"{k[0].upper()}: {v['note']}" for k, v in s["invest"].items()), ""]
    return "\n".join(lines)


def jira_csv(data, scenarios) -> str:
    by_story = {}
    for sc in scenarios:
        for sid in sc.stories:
            by_story.setdefault(sid, []).append(sc)
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["Issue Id", "Parent Id", "Issue Type", "Summary", "Description", "Priority", "Story Points", "Labels", "Fix Version"])
    prio = {"Must": "Highest", "Should": "High", "Could": "Medium", "Won't": "Lowest"}
    epic_num = {}
    for i, e in enumerate(data["epics"], 1):
        epic_num[e["id"]] = i
        w.writerow([i, "", "Epic", f"{e['id']} {e['name']}", f"{e['goal']}\n\nOutcome measure: {e['outcome_measure']}", "", "", "hsa-checker", ""])
    for j, s in enumerate(ordered(data["stories"], data["releases"]), 100):
        ac = "\n".join(f"* {sc.name}{' (automated)' if sc.executable else ''}" for sc in by_story.get(s["id"], []))
        desc = (f"As {s['as_a']}, I want {s['i_want']}, so that {s['so_that']}.\n\n"
                f"Acceptance scenarios (features/):\n{ac}\n\nEstimate rationale: {s['estimate']['rationale']}\n"
                f"WSJF {s['wsjf']['score']:.2f} = ({s['wsjf']['business_value']}+{s['wsjf']['time_criticality']}+{s['wsjf']['risk_reduction']})/{s['estimate']['points']}\n"
                f"Depends on: {', '.join(s['depends_on']) or 'none'}")
        w.writerow([j, epic_num[s["epic"]], "Story", f"{s['id']} {s['title']}", desc, prio[s["moscow"]],
                    s["estimate"]["points"], " ".join(["hsa-checker", s["moscow"].replace("'", "").lower()]), s["release"] or ""])
    return buf.getvalue()


# ----------------------------------------------------------------- forecast --
def forecast(data, assumptions) -> dict:
    v = assumptions["velocity_points_per_sprint"]
    pts = release_points(data)
    cum, out = 0, []
    for r in data["releases"]:
        cum += pts[r["id"]]
        out.append({"release": r["id"], "name": r["name"], "points": pts[r["id"]], "cumulative_points": cum,
                    "sprints": {k: math.ceil(cum / v[k]) for k in ("high", "likely", "low")}})
    total = cum
    horizon = math.ceil(total / v["low"])
    return {
        "label": "FORECAST from assumed velocities; no sprint has been run; not actuals",
        "sprint_length_weeks": assumptions["sprint_length_weeks"],
        "velocity": v,
        "planned_points": total,
        "unplanned_points": sum(s["estimate"]["points"] for s in data["stories"] if s["release"] is None),
        "releases": out,
        "burnup": {k: [min(total, v[k] * s) for s in range(horizon + 1)] for k in ("low", "likely", "high")},
    }


def chart_labels(fc) -> list[str]:
    """Text the SVG must show: every forecast input the chart is drawn from."""
    v = fc["velocity"]
    return ["FORECAST burn-up", "not actuals", f"({v['low']}-{v['high']} pts/sprint)", f"Forecast at {v['likely']} pts/sprint",
            f"({fc['sprint_length_weeks']} weeks each"] + [f"{r['release']} ({r['cumulative_points']} pts)" for r in fc["releases"]]


def chart_id(fc) -> str:
    """Written into the PNG, so --check can tell which forecast it was drawn from."""
    return "forecast.json sha256 " + hashlib.sha256(json.dumps(fc, indent=2).encode()).hexdigest()


def draw_burnup(fc, svg_path, png_path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"svg.fonttype": "none", "svg.hashsalt": "burnup", "font.size": 10})
    n = len(fc["burnup"]["low"])
    xs = list(range(n))
    fig, ax = plt.subplots(figsize=(9, 5), dpi=110)
    ax.fill_between(xs, fc["burnup"]["low"], fc["burnup"]["high"], color="#9ec5e8", alpha=0.45, label="Forecast range (8-14 pts/sprint)".replace("8-14", f"{fc['velocity']['low']}-{fc['velocity']['high']}"))
    ax.plot(xs, fc["burnup"]["likely"], color="#1f5f99", lw=2, ls="--", label=f"Forecast at {fc['velocity']['likely']} pts/sprint")
    ax.step(xs, [fc["planned_points"]] * n, color="#333", lw=1.5, where="post", label="Planned scope (R1-R3)")
    for r in fc["releases"]:
        ax.axhline(r["cumulative_points"], color="#999", lw=0.8, ls=":")
        ax.text(n - 0.6, r["cumulative_points"] + 1.2, f"{r['release']} ({r['cumulative_points']} pts)", ha="right", fontsize=9, color="#444")
    ax.set_xlim(0, n - 1)
    ax.set_ylim(0, fc["planned_points"] * 1.12)
    ax.set_xlabel(f"Sprint ({fc['sprint_length_weeks']} weeks each, after Sprint 0)")
    ax.set_ylabel("Story points done (forecast)")
    ax.set_title("FORECAST burn-up: assumed velocity, not actuals (no sprint has been run)", fontsize=11, fontweight="bold")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper left", fontsize=9, frameon=False)
    ax.text(0.99, 0.02, "FORECAST", transform=ax.transAxes, ha="right", va="bottom", fontsize=28, color="#c0392b", alpha=0.18, fontweight="bold")
    fig.tight_layout()
    fig.savefig(svg_path, metadata={"Date": None})
    fig.savefig(png_path, metadata={"Software": None, "Description": chart_id(fc)})
    plt.close(fig)


def release_plan_tables(data, fc) -> str:
    v = fc["velocity"]
    lines = ["| Release | Goal | Points | Cumulative | Sprints at " + f"{v['high']} / {v['likely']} / {v['low']} pts | Weeks (likely) |",
             "|---|---|---:|---:|---|---:|"]
    goals = {r["id"]: r["goal"] for r in data["releases"]}
    for r in fc["releases"]:
        s = r["sprints"]
        lines.append(f"| **{r['release']}** {r['name']} | {goals[r['release']]} | {r['points']} | {r['cumulative_points']} | "
                     f"{s['high']} / {s['likely']} / {s['low']} | {s['likely'] * fc['sprint_length_weeks']} |")
    lines += ["", f"Not planned (Won't this time): {fc['unplanned_points']} points (S-25, needs a discovery spike with SHARE's owners).", "",
              "Stories per release, in backlog order:", ""]
    for r in data["releases"]:
        items = [s for s in ordered(data["stories"], data["releases"]) if s["release"] == r["id"]]
        lines.append(f"- **{r['id']}**: " + ", ".join(f"{s['id']} ({s['estimate']['points']})" for s in items))
    return "\n".join(lines)


def uat_scenarios_md(data, scenarios) -> str:

    release = {s["id"]: s["release"] or "-" for s in data["stories"]}
    lines = ["# Acceptance scenarios for UAT", "",
             "Generated from `features/` by `tools/generate.py`; do not edit by hand. "
             "Every scenario is listed with how it is verified. *Automated* scenarios run in CI against the prototype; "
             "in UAT they are re-run by a person on the UAT build. *Manual* scenarios need human judgement or assistive technology. "
             "*Specification* scenarios describe stories not built in the prototype; they become UAT scenarios when built.", "",
             "The Result column is blank on purpose: no UAT has been run.", "",
             "| ID | Scenario | Stories | Release | Verification | Result | Defect ref |",
             "|---|---|---|---|---|---|---|"]
    for i, sc in enumerate(sorted(scenarios, key=lambda x: (min(release[s].replace("-", "~") for s in x.stories) if x.stories else "~", x.file, x.line)), 1):
        kind = "Automated" if sc.executable else ("Manual" if "@manual" in sc.tags else "Specification")
        runs = f" ({sc.executions} examples)" if sc.executions > 1 else ""
        lines.append(f"| UAT-{i:02d} | [{sc.name}](../{sc.file}#L{sc.line}){runs} | "
                     + ", ".join(f"{x}" for x in sc.stories) + f" | {', '.join(sorted({release[x] for x in sc.stories}))} | {kind} |  |  |")
    return "\n".join(lines) + "\n"


# ------------------------------------------------------------------ metrics --
def metrics(data, scenarios, fc) -> dict:
    import mutate  # noqa: E402  (tools/ is on sys.path)
    import xml.etree.ElementTree as ET
    stories = data["stories"]
    bpmn = {}
    for name in ("as-is", "to-be"):
        root = ET.parse(ROOT / "process" / f"{name}.bpmn").getroot()
        tags = [el.tag.split("}")[1] for el in root.iter()]
        bpmn[name] = {"tasks": sum(t.endswith("Task") or t == "task" for t in tags),
                      "gateways": sum(t.endswith("Gateway") for t in tags)}
    return {
        "epics": len(data["epics"]),
        "stories": len(stories),
        "stories_built_in_prototype": sum(s["implemented_in_prototype"] for s in stories),
        "story_points_total": sum(s["estimate"]["points"] for s in stories),
        "story_points_planned": fc["planned_points"],
        "releases": len(data["releases"]),
        "moscow": {m: sum(s["moscow"] == m for s in stories) for m in ["Must", "Should", "Could", "Won't"]},
        "scenarios": len(scenarios),
        "scenarios_executable": sum(sc.executable for sc in scenarios),
        "scenarios_spec_only": sum(not sc.executable for sc in scenarios),
        "executable_test_cases": sum(sc.executions for sc in scenarios if sc.executable),
        "bpmn": bpmn,
        "mutants": len(mutate.MUTANTS),
        "mutant_groups": {g: sum(m.group == g for m in mutate.MUTANTS) for g in sorted({m.group for m in mutate.MUTANTS})},
        "forecast": {r["release"]: r["sprints"] for r in fc["releases"]},
        "velocity": fc["velocity"],
    }


# --------------------------------------------------------------------- site --
SITE_ASSETS = {
    "assets/as-is.svg": ROOT / "process" / "rendered" / "as-is.svg",
    "assets/to-be.svg": ROOT / "process" / "rendered" / "to-be.svg",
    "assets/checker-sequence.svg": ROOT / "uml" / "rendered" / "checker-sequence.svg",
    "assets/checker-activity.svg": ROOT / "uml" / "rendered" / "checker-activity.svg",
    "assets/burnup-forecast.svg": ROOT / "release" / "burnup-forecast.svg",
}


def site_html(data, scenarios, fc, m) -> str:
    e = html.escape
    by_story = {}
    for sc in scenarios:
        for sid in sc.stories:
            by_story.setdefault(sid, []).append(sc)
    acts = [a["activity"] for a in data["story_map"]]
    rows = []
    for r in data["releases"] + [{"id": None, "name": "Won't (this time)"}]:
        cells = []
        for a in acts:
            cards = "".join(
                f'<div class="card{" built" if s["implemented_in_prototype"] else ""}" title="{e(s["title"])}">'
                f'<b>{s["id"]}</b> {e(s["title"])}<span class="pts">{s["estimate"]["points"]}</span></div>'
                for s in ordered(data["stories"], data["releases"]) if s["release"] == r["id"] and s["map"]["activity"] == a)
            cells.append(f"<td>{cards}</td>")
        rows.append(f'<tr><th scope="row">{e((r["id"] + " ") if r["id"] else "")}{e(r["name"])}</th>{"".join(cells)}</tr>')
    story_rows = []
    for s in ordered(data["stories"], data["releases"]):
        scs = by_story.get(s["id"], [])
        ex = sum(sc.executable for sc in scs)
        inv = "".join("✓" if s["invest"][k]["ok"] else "✗" for k in ["independent", "negotiable", "valuable", "estimable", "small", "testable"])
        story_rows.append(
            f'<tr><td><b>{s["id"]}</b></td><td>{e(s["title"])}<div class="muted">As {e(s["as_a"])}, I want {e(s["i_want"])}, so that {e(s["so_that"])}.</div></td>'
            f'<td>{s["release"] or "–"}</td><td>{s["moscow"]}</td><td class="n">{s["estimate"]["points"]}</td><td class="n">{s["wsjf"]["score"]:.2f}</td>'
            f'<td class="mono">{inv}</td><td class="n">{ex} / {len(scs) - ex}</td></tr>')
    fcr = "".join(f'<tr><td>{r["release"]} {e(r["name"])}</td><td class="n">{r["points"]}</td><td class="n">{r["cumulative_points"]}</td>'
                  f'<td class="n">{r["sprints"]["high"]}–{r["sprints"]["low"]}</td></tr>' for r in fc["releases"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HSA Checker Backlog</title>
<meta name="description" content="Independent agile business analysis package for a medical-device market-entry checker: BPMN, story map, backlog, executable acceptance criteria, forecast.">
<style>
:root {{ --bg:#fbfbfa; --fg:#1d1f21; --muted:#5f6368; --line:#d9dbde; --card:#fff; --accent:#1f5f99; --built:#e6f2ea; --builtline:#5a9f6e; }}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{ --bg:#16181b; --fg:#e8e8e6; --muted:#a3a7ad; --line:#353a40; --card:#1f2226; --accent:#8cbcf0; --built:#1d3326; --builtline:#5fae78; }} }}
:root[data-theme="dark"] {{ --bg:#16181b; --fg:#e8e8e6; --muted:#a3a7ad; --line:#353a40; --card:#1f2226; --accent:#8cbcf0; --built:#1d3326; --builtline:#5fae78; }}
* {{ box-sizing:border-box }}
body {{ margin:0; background:var(--bg); color:var(--fg); font:15px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif }}
main {{ max-width:1180px; margin:0 auto; padding:24px 16px 64px }}
h1 {{ font-size:1.7rem; margin:.2em 0 }} h2 {{ margin-top:2.2em; font-size:1.25rem; border-bottom:1px solid var(--line); padding-bottom:.3em }}
.note {{ border-left:4px solid var(--accent); padding:.6em 1em; background:var(--card); }}
.muted {{ color:var(--muted); font-size:.88em }}
.stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px; margin:1.2em 0 }}
.stat {{ background:var(--card); border:1px solid var(--line); border-radius:8px; padding:10px 12px }}
.stat b {{ display:block; font-size:1.5rem }}
.scroll {{ overflow-x:auto; border:1px solid var(--line); border-radius:8px; background:var(--card) }}
table {{ border-collapse:collapse; width:100% }} th,td {{ border-bottom:1px solid var(--line); padding:6px 8px; text-align:left; vertical-align:top }}
.map {{ min-width:980px }} .map td {{ min-width:130px }} .map th[scope=row] {{ width:140px; font-size:.9em }}
.card {{ background:var(--bg); border:1px solid var(--line); border-radius:6px; padding:4px 6px; margin:0 0 6px; font-size:.82em; position:relative; padding-right:24px }}
.card.built {{ background:var(--built); border-color:var(--builtline) }}
.pts {{ position:absolute; right:5px; top:4px; font-weight:600; color:var(--muted) }}
.n {{ text-align:right; font-variant-numeric:tabular-nums }} .mono {{ font-family:ui-monospace,Consolas,monospace; letter-spacing:.1em }}
img.diagram {{ display:block; max-width:none; height:auto; background:#fff }}
img.fit {{ max-width:100%; height:auto; background:#fff; border-radius:6px }}
a {{ color:var(--accent) }}
</style>
</head>
<body><main>
<p class="muted">Independent portfolio work. Not commissioned by, affiliated with or endorsed by the Health Sciences Authority. Built from public pages only; no workshop, sprint or user test has taken place.</p>
<h1>Device market-entry checker: agile BA package</h1>
<p>A product backlog, process models and executable acceptance criteria for the redesign proposed in an independent UX review of HSA's medical-device e-services
(<a href="https://github.com/LUOaini1213/hsa-eservice-ux-review">review</a>, <a href="https://luoaini1213.github.io/hsa-eservice-ux-review/">prototype</a>).
Source and walkthrough: <a href="https://github.com/LUOaini1213/hsa-eservice-agile-backlog">GitHub repository</a>.</p>
<div class="stats">
<div class="stat"><b>{m['stories']}</b>user stories in {m['epics']} epics</div>
<div class="stat"><b>{m['story_points_planned']}</b>points planned in {m['releases']} releases</div>
<div class="stat"><b>{m['scenarios']}</b>Gherkin scenarios</div>
<div class="stat"><b>{m['executable_test_cases']}</b>automated runs against the prototype</div>
<div class="stat"><b>{m['mutants']}</b>planted defects, all caught in CI</div>
</div>
<h2>User story map</h2>
<p class="muted">Backbone left to right, releases top to bottom. Green cards are built in the prototype and have executable acceptance tests. Numbers are story points.</p>
<div class="scroll"><table class="map"><thead><tr><th></th>{"".join(f"<th>{e(a)}</th>" for a in acts)}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>
<h2>Process: As-Is and To-Be (BPMN 2.0)</h2>
<p>As-Is: persona P1's current journey, {m['bpmn']['as-is']['tasks']} tasks, two dead ends and nine interpretive decisions. To-Be: the same goal with the checker. Files: <a href="https://github.com/LUOaini1213/hsa-eservice-agile-backlog/tree/main/process">process/</a> (open in bpmn.io or Camunda Modeler).</p>
<div class="scroll"><img class="diagram" src="assets/as-is.svg" alt="As-Is BPMN diagram" width="1800"></div>
<p></p>
<div class="scroll"><img class="diagram" src="assets/to-be.svg" alt="To-Be BPMN diagram" width="1500"></div>
<h2>UML: the checker's main flow</h2>
<div class="stats"><div><img class="fit" src="assets/checker-sequence.svg" alt="UML sequence diagram"></div><div><img class="fit" src="assets/checker-activity.svg" alt="UML activity diagram"></div></div>
<h2>Ordered backlog</h2>
<p class="muted">Order: release, then WSJF. INVEST column order I N V E S T, each claim lint-checked against the data. AC = executable / specification-only scenarios.</p>
<div class="scroll"><table><thead><tr><th>ID</th><th>Story</th><th>Release</th><th>MoSCoW</th><th>Pts</th><th>WSJF</th><th>INVEST</th><th>AC</th></tr></thead><tbody>{"".join(story_rows)}</tbody></table></div>
<h2>Release forecast</h2>
<p class="note"><b>Forecast, not actuals.</b> Velocity is assumed at {fc['velocity']['low']}–{fc['velocity']['high']} points per {fc['sprint_length_weeks']}-week sprint (likely {fc['velocity']['likely']}). No team exists and no sprint has been run.</p>
<div class="scroll"><table><thead><tr><th>Release</th><th>Points</th><th>Cumulative</th><th>Sprints (best–worst)</th></tr></thead><tbody>{fcr}</tbody></table></div>
<p><img class="fit" src="assets/burnup-forecast.svg" alt="Forecast burn-up chart with assumed velocity range"></p>
</main></body></html>
"""


# --------------------------------------------------------------------- main --
def build(check: bool) -> int:
    data = load_backlog()
    scenarios = load_features()
    assumptions = yaml.safe_load((ROOT / "release" / "assumptions.yaml").read_text(encoding="utf-8"))
    v = assumptions["velocity_points_per_sprint"]
    if not (0 < v["low"] <= v["likely"] <= v["high"]):
        print(f"FAIL forecast: velocity range must satisfy 0 < low <= likely <= high, got {v}")
        return 1
    fc = forecast(data, assumptions)
    m = metrics(data, scenarios, fc)
    plan_path = ROOT / "release" / "release-plan.md"
    plan = plan_path.read_text(encoding="utf-8")
    a, b = plan.index(GEN_START), plan.index(GEN_END)
    new_plan = plan[: a + len(GEN_START)] + "\n" + release_plan_tables(data, fc) + "\n" + plan[b:]
    outputs = {
        ROOT / "backlog" / "story-map.md": story_map_md(data),
        ROOT / "backlog" / "backlog.md": backlog_md(data, scenarios),
        ROOT / "backlog" / "jira-import.csv": jira_csv(data, scenarios),
        ROOT / "release" / "forecast.json": json.dumps(fc, indent=2) + "\n",
        plan_path: new_plan,
        ROOT / "metrics.json": json.dumps(m, indent=2) + "\n",
        ROOT / "docs" / "index.html": site_html(data, scenarios, fc, m),
        ROOT / "uat" / "acceptance-scenarios.md": uat_scenarios_md(data, scenarios),
    }
    stale = []
    for path, text in outputs.items():
        if check:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8", newline="\n")
    svg, png = ROOT / "release" / "burnup-forecast.svg", ROOT / "release" / "burnup-forecast.png"
    if check:
        if not svg.exists() or not png.exists():
            stale.append("release/burnup-forecast.svg/png")
        else:
            body = svg.read_text(encoding="utf-8")
            for must in chart_labels(fc):
                if must not in body:
                    stale.append(f"release/burnup-forecast.svg (missing label '{must}')")
            if chart_id(fc).encode() not in png.read_bytes():
                stale.append("release/burnup-forecast.png (drawn from another forecast)")
        for rel, src in SITE_ASSETS.items():
            dst = ROOT / "docs" / rel
            if not dst.exists() or dst.read_bytes() != src.read_bytes():
                stale.append(f"docs/{rel}")
    else:
        draw_burnup(fc, svg, png)
        for rel, src in SITE_ASSETS.items():
            dst = ROOT / "docs" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
    if stale:
        print("FAIL generated artefacts are stale (run python tools/generate.py): " + ", ".join(stale))
        return 1
    print("ok generated artefacts " + ("are up to date" if check else "written"))
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    sys.exit(build(ap.parse_args().check))
