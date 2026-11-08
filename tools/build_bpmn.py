"""Generate the As-Is and To-Be BPMN 2.0 models (semantics + diagram interchange).

The models are declared below as lanes, nodes on a column grid and flows; this
script writes standard BPMN 2.0 XML with BPMNDI coordinates, so the files open
in bpmn.io, Camunda Modeler or any BPMN 2.0 tool. Hand edits in a modeler are
fine too: CI validates whatever is in process/*.bpmn, and `--check` only
reports when the committed file differs from this generator's output.

As-Is follows the task analysis in the UX review (persona P1, Class B importer
and wholesaler, journey observed on 15 October 2026). To-Be follows the
prototype. Neither was produced with or for HSA.
"""
from __future__ import annotations

import argparse
import pathlib
import sys
from xml.sax.saxutils import escape as _escape


def escape(text: str) -> str:
    return _escape(text, {'"': "&quot;"})

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "process"

COL_W = 160
ROW_H = 120
LANE_TOP_PAD = 70
LANE_BOTTOM_PAD = 20
POOL_X = 20
POOL_LABEL_W = 30
POOL_GAP = 40
SIZES = {
    "startEvent": (36, 36), "endEvent": (36, 36), "intermediateThrowEvent": (36, 36),
    "exclusiveGateway": (50, 50), "parallelGateway": (50, 50),
    "task": (120, 80), "userTask": (120, 80), "serviceTask": (120, 80), "manualTask": (120, 80),
    "sendTask": (120, 80), "receiveTask": (120, 80),
}

# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------
AS_IS = {
    "id": "as_is",
    "title": "As-Is: finding out what is needed to bring a Class B device to market (persona P1)",
    "pools": [
        {"id": "pool_applicant", "name": "Applicant company (persona P1)", "process": "proc_applicant",
         "lanes": [("lane_re", "Regulatory executive"), ("lane_ca", "Corppass administrator")]},
        {"id": "pool_share", "name": "HSA SHARE e-service (black box)", "collapsed": True},
    ],
    "cols": 20,
    "nodes": [
        ("start", "startEvent", "Device to bring to market", "lane_re", 0, 0),
        ("t_overview", "userTask", "Open Registration overview", "lane_re", 1, 0),
        ("t_route_btn", "userTask", "Click \"Check device's route\" (opens google.com)", "lane_re", 2, 0),
        ("t_checker", "userTask", "Follow link to requirements checker (HTTP 404)", "lane_re", 3, 0),
        ("t_table", "userTask", "Interpret route table against the device", "lane_re", 4, 0),
        ("t_guide", "userTask", "Read route guide conditions", "lane_re", 5, 0),
        ("g_agree", "exclusiveGateway", "Overview and guide agree?", "lane_re", 6, 0),
        ("t_stricter", "userTask", "Take the stricter reading or ask HSA", "lane_re", 7, 1),
        ("g_agree_m", "exclusiveGateway", "", "lane_re", 8, 0),
        ("t_docs", "userTask", "Note documents for the route", "lane_re", 9, 0),
        ("t_fees", "userTask", "Add application and evaluation fees", "lane_re", 10, 0),
        ("t_licences", "userTask", "Work out licences from licence pages", "lane_re", 11, 0),
        ("t_qms", "userTask", "Work out acceptable QMS evidence", "lane_re", 12, 0),
        ("t_lic_fee", "userTask", "Find licence fee and multiply", "lane_re", 13, 0),
        ("t_access", "userTask", "Find SHARE access steps in Quick Guide PDF", "lane_re", 14, 0),
        ("p_split", "parallelGateway", "", "lane_re", 15, 0),
        ("t_prepare", "manualTask", "Prepare documents and QMS certificate", "lane_re", 16, 0),
        ("t_grant", "userTask", "Add SHARE e-service and grant access", "lane_ca", 16, 0),
        ("p_join", "parallelGateway", "", "lane_re", 17, 0),
        ("t_submit", "sendTask", "Submit licence and registration applications", "lane_re", 18, 0),
        ("end", "endEvent", "Applications submitted", "lane_re", 19, 0),
    ],
    "flows": [
        ("f1", "start", "t_overview", ""), ("f2", "t_overview", "t_route_btn", ""), ("f3", "t_route_btn", "t_checker", ""),
        ("f4", "t_checker", "t_table", ""), ("f5", "t_table", "t_guide", ""), ("f6", "t_guide", "g_agree", ""),
        ("f7", "g_agree", "g_agree_m", "Yes"), ("f8", "g_agree", "t_stricter", "No"), ("f9", "t_stricter", "g_agree_m", ""),
        ("f10", "g_agree_m", "t_docs", ""), ("f11", "t_docs", "t_fees", ""), ("f12", "t_fees", "t_licences", ""),
        ("f13", "t_licences", "t_qms", ""), ("f14", "t_qms", "t_lic_fee", ""), ("f15", "t_lic_fee", "t_access", ""),
        ("f16", "t_access", "p_split", ""), ("f17", "p_split", "t_prepare", ""), ("f18", "p_split", "t_grant", ""),
        ("f19", "t_prepare", "p_join", ""), ("f20", "t_grant", "p_join", ""), ("f21", "p_join", "t_submit", ""),
        ("f22", "t_submit", "end", ""),
    ],
    "message_flows": [("m1", "t_submit", "pool_share", "Applications")],
    "annotations": [
        ("a1", "A-01: dead end", "t_route_btn"),
        ("a2", "A-02: dead end", "t_checker"),
        ("a3", "Decisions 1-2; A-03, A-16", "t_table"),
        ("a4", "A-04: wrong immediate route forfeits fees", "g_agree"),
        ("a5", "Decisions 3-4; A-08, A-09", "t_fees"),
        ("a6", "Decisions 5-8; A-06", "t_qms"),
        ("a7", "Decision 9: steps only in a PDF", "t_access"),
    ],
}

TO_BE = {
    "id": "to_be",
    "title": "To-Be: the same goal with the market-entry checker",
    "pools": [
        {"id": "pool_applicant", "name": "Applicant company (persona P1)", "process": "proc_applicant",
         "lanes": [("lane_re", "Regulatory executive"), ("lane_ca", "Corppass administrator")]},
        {"id": "pool_checker", "name": "Market-entry checker", "process": "proc_checker",
         "lanes": [("lane_sys", "Rules transcribed from HSA pages")]},
        {"id": "pool_share", "name": "HSA SHARE e-service (black box)", "collapsed": True},
    ],
    "cols": 14,
    "nodes": [
        ("start", "startEvent", "Device to bring to market", "lane_re", 0, 0),
        ("t_open", "userTask", "Open the checker from any HSA entry point", "lane_re", 1, 0),
        ("t_answer", "userTask", "Answer up to 9 factual questions", "lane_re", 2, 0),
        ("g_class", "exclusiveGateway", "Risk class known?", "lane_re", 3, 0),
        ("t_classify", "userTask", "Classify with HSA self-help tools", "lane_re", 3, 1),
        ("t_send", "sendTask", "Submit answers", "lane_re", 4, 0),
        ("t_review", "receiveTask", "Review the one-page result", "lane_re", 6, 0),
        ("g_warn", "exclusiveGateway", "Result shows a warning?", "lane_re", 7, 0),
        ("t_confirm", "userTask", "Confirm the flagged condition with HSA", "lane_re", 8, 1),
        ("g_warn_m", "exclusiveGateway", "", "lane_re", 9, 0),
        ("p_split", "parallelGateway", "", "lane_re", 10, 0),
        ("t_prepare", "manualTask", "Prepare documents from the checklist", "lane_re", 11, 0),
        ("t_grant", "userTask", "Add SHARE e-service and grant access", "lane_ca", 11, 0),
        ("p_join", "parallelGateway", "", "lane_re", 12, 0),
        ("t_submit", "sendTask", "Submit licence and registration applications together", "lane_re", 13, 0),
        ("end", "endEvent", "Applications submitted", "lane_re", 14, 0),
        ("c_start", "startEvent", "Answers received", "lane_sys", 4, 0),
        ("c_rules", "serviceTask", "Compute licences, route, fees, documents, access, warnings", "lane_sys", 5, 0),
        ("c_end", "endEvent", "Result shown", "lane_sys", 6, 0),
    ],
    "flows": [
        ("f1", "start", "t_open", ""), ("f2", "t_open", "t_answer", ""), ("f3", "t_answer", "g_class", ""),
        ("f4", "g_class", "t_send", "Yes"), ("f5", "g_class", "t_classify", "No"), ("f6", "t_classify", "t_answer", ""),
        ("f7", "t_send", "t_review", ""), ("f8", "t_review", "g_warn", ""),
        ("f9", "g_warn", "g_warn_m", "No"), ("f10", "g_warn", "t_confirm", "Yes"), ("f11", "t_confirm", "g_warn_m", ""),
        ("f12", "g_warn_m", "p_split", ""), ("f13", "p_split", "t_prepare", ""), ("f14", "p_split", "t_grant", ""),
        ("f15", "t_prepare", "p_join", ""), ("f16", "t_grant", "p_join", ""), ("f17", "p_join", "t_submit", ""),
        ("f18", "t_submit", "end", ""),
        ("c1", "c_start", "c_rules", ""), ("c2", "c_rules", "c_end", ""),
    ],
    "message_flows": [
        ("m1", "t_send", "c_start", "Answers"),
        ("m2", "c_end", "t_review", "Result"),
        ("m3", "t_submit", "pool_share", "Applications"),
    ],
    "annotations": [
        ("a1", "S-01: no dead ends", "t_open"),
        ("a2", "S-03 to S-10", "t_answer"),
        ("a3", "S-18, S-19", "g_warn"),
        ("a4", "S-22, S-23", "p_split"),
    ],
    "message_starts": ["c_start"],
    "message_ends": ["c_end"],
}

MODELS = [AS_IS, TO_BE]


# ---------------------------------------------------------------------------
# Layout and serialisation
# ---------------------------------------------------------------------------
def layout(model):
    """Return pool, lane and node bounds as dicts of (x, y, w, h)."""
    pools, lanes, nodes = {}, {}, {}
    width = POOL_LABEL_W + (model["cols"] + 1) * COL_W + 40
    y = 20
    node_by_lane: dict[str, list] = {}
    for n in model["nodes"]:
        node_by_lane.setdefault(n[3], []).append(n)
    for pool in model["pools"]:
        if pool.get("collapsed"):
            pools[pool["id"]] = (POOL_X, y, width, 60)
            y += 60 + POOL_GAP
            continue
        top = y
        for lane_id, _ in pool["lanes"]:
            rows = max((n[5] for n in node_by_lane.get(lane_id, [])), default=0) + 1
            h = LANE_TOP_PAD + rows * ROW_H + LANE_BOTTOM_PAD
            lanes[lane_id] = (POOL_X + POOL_LABEL_W, y, width - POOL_LABEL_W, h)
            for nid, kind, _name, _lane, col, row in node_by_lane.get(lane_id, []):
                w, hh = SIZES[kind]
                cx = POOL_X + POOL_LABEL_W + 20 + col * COL_W + 60
                cy = y + LANE_TOP_PAD + row * ROW_H + 40
                nodes[nid] = (cx - w // 2, cy - hh // 2, w, hh)
            y += h
        pools[pool["id"]] = (POOL_X, top, width, y - top)
        y += POOL_GAP
    return pools, lanes, nodes


def _c(b):
    x, y, w, h = b
    return x + w / 2, y + h / 2


def route(src, tgt, src_kind, tgt_kind):
    sx, sy, sw, sh = src
    tx, ty, tw, th = tgt
    scx, scy = _c(src)
    tcx, tcy = _c(tgt)
    if tx > sx + sw:  # forward
        if abs(scy - tcy) < 1:
            return [(sx + sw, scy), (tx, tcy)]
        if src_kind.endswith("Gateway"):
            return [(scx, sy + sh if tcy > scy else sy), (scx, tcy), (tx, tcy)]
        if tgt_kind.endswith("Gateway"):
            return [(sx + sw, scy), (tcx, scy), (tcx, ty + th if scy > tcy else ty)]
        mid = (sx + sw + tx) / 2
        return [(sx + sw, scy), (mid, scy), (mid, tcy), (tx, tcy)]
    if abs(scx - tcx) < 1:  # same column
        return [(scx, sy + sh), (tcx, ty)] if tcy > scy else [(scx, sy), (tcx, ty + th)]
    # backward
    if tcy < scy - 1:
        return [(sx, scy), (tcx, scy), (tcx, ty + th)]
    if tcy > scy + 1:
        return [(sx, scy), (tcx, scy), (tcx, ty)]
    low = max(sy + sh, ty + th) + 25
    return [(scx, sy + sh), (scx, low), (tcx, low), (tcx, ty + th)]


def message_route(src, tgt):
    scx, scy = _c(src)
    tcx, tcy = _c(tgt)
    sx, sy, sw, sh = src
    tx, ty, tw, th = tgt
    if tgt[2] > 400:  # collapsed pool: drop straight down/up from the source
        tcx = scx
    if tcy > scy:
        start, end = (scx, sy + sh), (tcx, ty)
    else:
        start, end = (scx, sy), (tcx, ty + th)
    if abs(scx - tcx) < 1:
        return [start, end]
    midy = (start[1] + end[1]) / 2
    return [start, (scx, midy), (tcx, midy), end]


def to_xml(model) -> str:
    pools, lanes, nodes = layout(model)
    kinds = {n[0]: n[1] for n in model["nodes"]}
    names = {n[0]: n[2] for n in model["nodes"]}
    lane_of = {n[0]: n[3] for n in model["nodes"]}
    pool_of_lane = {lid: p["id"] for p in model["pools"] for lid, _ in p.get("lanes", [])}
    incoming: dict[str, list] = {}
    outgoing: dict[str, list] = {}
    for fid, s, t, _ in model["flows"]:
        outgoing.setdefault(s, []).append(fid)
        incoming.setdefault(t, []).append(fid)

    L = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL"',
         '                  xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI"',
         '                  xmlns:dc="http://www.omg.org/spec/DD/20100524/DC"',
         '                  xmlns:di="http://www.omg.org/spec/DD/20100524/DI"',
         f'                  id="defs_{model["id"]}" targetNamespace="https://github.com/LUOaini1213/hsa-eservice-agile-backlog"',
         '                  exporter="tools/build_bpmn.py" exporterVersion="1.0">']
    L.append(f'  <bpmn:collaboration id="collab_{model["id"]}">')
    L.append(f'    <bpmn:documentation>{escape(model["title"])}. Independent model, not produced with or for HSA.</bpmn:documentation>')
    for p in model["pools"]:
        ref = f' processRef="{p["process"]}"' if not p.get("collapsed") else ""
        L.append(f'    <bpmn:participant id="{p["id"]}" name="{escape(p["name"])}"{ref}/>')
    for mid, s, t, name in model["message_flows"]:
        L.append(f'    <bpmn:messageFlow id="{mid}" name="{escape(name)}" sourceRef="{s}" targetRef="{t}"/>')
    L.append('  </bpmn:collaboration>')

    for p in model["pools"]:
        if p.get("collapsed"):
            continue
        L.append(f'  <bpmn:process id="{p["process"]}" name="{escape(p["name"])}" isExecutable="false">')
        L.append(f'    <bpmn:laneSet id="ls_{p["process"]}">')
        for lid, lname in p["lanes"]:
            L.append(f'      <bpmn:lane id="{lid}" name="{escape(lname)}">')
            for n in model["nodes"]:
                if n[3] == lid:
                    L.append(f'        <bpmn:flowNodeRef>{n[0]}</bpmn:flowNodeRef>')
            L.append('      </bpmn:lane>')
        L.append('    </bpmn:laneSet>')
        for nid, kind, name, lane, _c1, _r in model["nodes"]:
            if pool_of_lane[lane] != p["id"]:
                continue
            attrs = f' id="{nid}"' + (f' name="{escape(name)}"' if name else "")
            body = [f'      <bpmn:incoming>{f}</bpmn:incoming>' for f in incoming.get(nid, [])]
            body += [f'      <bpmn:outgoing>{f}</bpmn:outgoing>' for f in outgoing.get(nid, [])]
            if nid in model.get("message_starts", []) or nid in model.get("message_ends", []):
                body.append(f'      <bpmn:messageEventDefinition id="med_{nid}"/>')
            L.append(f'    <bpmn:{kind}{attrs}>')
            L.extend(body)
            L.append(f'    </bpmn:{kind}>')
        for fid, s, t, name in model["flows"]:
            if pool_of_lane[lane_of[s]] != p["id"]:
                continue
            nm = f' name="{escape(name)}"' if name else ""
            L.append(f'    <bpmn:sequenceFlow id="{fid}"{nm} sourceRef="{s}" targetRef="{t}"/>')
        for aid, text, target in model["annotations"]:
            if pool_of_lane[lane_of[target]] != p["id"]:
                continue
            L.append(f'    <bpmn:textAnnotation id="{aid}"><bpmn:text>{escape(text)}</bpmn:text></bpmn:textAnnotation>')
            L.append(f'    <bpmn:association id="as_{aid}" sourceRef="{aid}" targetRef="{target}"/>')
        L.append('  </bpmn:process>')

    # Diagram interchange
    L.append(f'  <bpmndi:BPMNDiagram id="dia_{model["id"]}" name="{escape(model["title"])}">')
    L.append(f'    <bpmndi:BPMNPlane id="plane_{model["id"]}" bpmnElement="collab_{model["id"]}">')

    def shape(el, b, extra=""):
        x, y, w, h = b
        L.append(f'      <bpmndi:BPMNShape id="{el}_di" bpmnElement="{el}"{extra}><dc:Bounds x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"/></bpmndi:BPMNShape>')

    def edge(el, pts):
        L.append(f'      <bpmndi:BPMNEdge id="{el}_di" bpmnElement="{el}">')
        for x, y in pts:
            L.append(f'        <di:waypoint x="{x:g}" y="{y:g}"/>')
        L.append('      </bpmndi:BPMNEdge>')

    for pid, b in pools.items():
        shape(pid, b, ' isHorizontal="true"')
    for lid, b in lanes.items():
        shape(lid, b, ' isHorizontal="true"')
    for nid, b in nodes.items():
        shape(nid, b, ' isMarkerVisible="true"' if kinds[nid] == "exclusiveGateway" else "")
    ann_bounds = {}
    for aid, text, target in model["annotations"]:
        x, y, w, h = nodes[target]
        ab = (x + w / 2 - 10, y - 62, 140, 40)
        ann_bounds[aid] = ab
        shape(aid, ab)
    for fid, s, t, _ in model["flows"]:
        pts = route(nodes[s], nodes[t], kinds[s], kinds[t])
        edge(fid, pts)
    for mid, s, t, _ in model["message_flows"]:
        sb = nodes.get(s) or pools[s]
        tb = nodes.get(t) or pools[t]
        edge(mid, message_route(sb, tb))
    for aid, _text, target in model["annotations"]:
        ax, ay, aw, ah = ann_bounds[aid]
        x, y, w, h = nodes[target]
        edge(f"as_{aid}", [(ax, ay + ah), (ax, y)])
    L.append('    </bpmndi:BPMNPlane>')
    L.append('  </bpmndi:BPMNDiagram>')
    L.append('</bpmn:definitions>')
    return "\n".join(L) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="fail if committed files differ from generator output")
    args = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    stale = []
    for m in MODELS:
        path = OUT / f"{m['id'].replace('_', '-')}.bpmn"
        xml = to_xml(m)
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != xml:
                stale.append(path.name)
        else:
            path.write_text(xml, encoding="utf-8", newline="\n")
            print(f"wrote {path.relative_to(ROOT)}")
    if stale:
        print("FAIL stale BPMN (re-run tools/build_bpmn.py): " + ", ".join(stale))
        return 1
    if args.check:
        print("ok BPMN files match the generator")
    return 0


if __name__ == "__main__":
    sys.exit(main())
