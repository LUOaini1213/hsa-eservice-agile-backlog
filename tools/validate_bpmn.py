"""Validate process/*.bpmn against the OMG BPMN 2.0 XSD, then lint the model.

XSD validation catches unknown elements, misplaced attributes and dangling
IDREFs (sourceRef/targetRef). The lint adds what the XSD cannot express:
  - every flow node, sequence flow and message flow is drawn (has DI);
  - every DI element points at something that exists;
  - every node is reachable from a start event and can reach an end event;
  - start events have no incoming flow, end events no outgoing flow;
  - every branch out of an exclusive gateway is labelled;
  - every flow node sits in exactly one lane;
  - message flows cross pools.
The vendored XSDs are checked against the SHA-256 values in schemas/bpmn/SOURCE.md.
"""
from __future__ import annotations

import hashlib
import pathlib
import re
import sys

from lxml import etree

ROOT = pathlib.Path(__file__).resolve().parents[1]
XSD_DIR = ROOT / "schemas" / "bpmn"
NS = {
    "bpmn": "http://www.omg.org/spec/BPMN/20100524/MODEL",
    "bpmndi": "http://www.omg.org/spec/BPMN/20100524/DI",
}
NODE_TAGS = ["startEvent", "endEvent", "intermediateThrowEvent", "intermediateCatchEvent", "task", "userTask",
             "serviceTask", "manualTask", "sendTask", "receiveTask", "scriptTask", "businessRuleTask",
             "exclusiveGateway", "parallelGateway", "inclusiveGateway", "eventBasedGateway", "subProcess", "callActivity"]


def check_xsd_hashes() -> list[str]:
    errs = []
    listed = dict(re.findall(r"`([0-9a-f]{64})`\s*\|\s*`([A-Za-z0-9]+\.xsd)`", (XSD_DIR / "SOURCE.md").read_text(encoding="utf-8")))
    expected = {name: digest for digest, name in listed.items()}
    for xsd in sorted(XSD_DIR.glob("*.xsd")):
        got = hashlib.sha256(xsd.read_bytes()).hexdigest()
        if expected.get(xsd.name) != got:
            errs.append(f"{xsd.name}: SHA-256 {got[:12]}... does not match SOURCE.md")
    if len(expected) != 5:
        errs.append(f"SOURCE.md lists {len(expected)} XSD hashes, expected 5")
    return errs


def lint(tree) -> list[str]:
    errs: list[str] = []
    root = tree.getroot()
    ids = {el.get("id") for el in root.iter() if el.get("id")}
    di_targets = {el.get("bpmnElement") for el in root.iter(f"{{{NS['bpmndi']}}}BPMNShape")} | \
                 {el.get("bpmnElement") for el in root.iter(f"{{{NS['bpmndi']}}}BPMNEdge")}
    for t in di_targets:
        if t not in ids:
            errs.append(f"DI refers to missing element {t}")

    pool_of: dict[str, str] = {}
    for part in root.iterfind(".//bpmn:participant", NS):
        if part.get("processRef"):
            pool_of[part.get("processRef")] = part.get("id")
        pool_of[part.get("id")] = part.get("id")

    for proc in root.iterfind("bpmn:process", NS):
        pid = proc.get("id")
        nodes = {}
        for tag in NODE_TAGS:
            for el in proc.iterfind(f"bpmn:{tag}", NS):
                nodes[el.get("id")] = (tag, el)
        flows = [(f.get("id"), f.get("sourceRef"), f.get("targetRef"), f.get("name") or "")
                 for f in proc.iterfind("bpmn:sequenceFlow", NS)]
        out_f: dict[str, list] = {n: [] for n in nodes}
        in_f: dict[str, list] = {n: [] for n in nodes}
        for fid, s, t, name in flows:
            if s not in nodes or t not in nodes:
                errs.append(f"{pid}/{fid}: sequence flow must connect flow nodes of the same process")
                continue
            out_f[s].append((fid, t, name))
            in_f[t].append((fid, s, name))
            if fid not in di_targets:
                errs.append(f"{pid}/{fid}: sequence flow is not drawn (no BPMNEdge)")
        for nid, (tag, el) in nodes.items():
            label = f"{pid}/{nid} ({tag})"
            if nid not in di_targets:
                errs.append(f"{label}: not drawn (no BPMNShape)")
            if tag == "startEvent" and in_f[nid]:
                errs.append(f"{label}: start event has incoming flow")
            if tag == "endEvent" and out_f[nid]:
                errs.append(f"{label}: end event has outgoing flow")
            if tag != "startEvent" and not in_f[nid]:
                errs.append(f"{label}: no incoming sequence flow")
            if tag != "endEvent" and not out_f[nid]:
                errs.append(f"{label}: no outgoing sequence flow")
            if tag == "exclusiveGateway" and len(out_f[nid]) > 1:
                for fid, _t, name in out_f[nid]:
                    if not name.strip():
                        errs.append(f"{label}: branch {fid} has no condition label")
        starts = [n for n, (t, _) in nodes.items() if t == "startEvent"]
        ends = {n for n, (t, _) in nodes.items() if t == "endEvent"}
        if not starts or not ends:
            errs.append(f"{pid}: needs at least one start and one end event")

        def reach(frontier, edges):
            seen = set(frontier)
            while frontier:
                n = frontier.pop()
                for _f, m, _ in edges.get(n, []):
                    if m not in seen:
                        seen.add(m)
                        frontier.append(m)
            return seen

        fwd = reach(list(starts), out_f)
        back = reach(list(ends), in_f)
        for nid in nodes:
            if nid not in fwd:
                errs.append(f"{pid}/{nid}: not reachable from a start event")
            if nid not in back:
                errs.append(f"{pid}/{nid}: cannot reach an end event")

        lane_refs: dict[str, int] = {}
        for ref in proc.iterfind(".//bpmn:lane/bpmn:flowNodeRef", NS):
            lane_refs[ref.text] = lane_refs.get(ref.text, 0) + 1
        if proc.find(".//bpmn:lane", NS) is not None:
            for nid in nodes:
                if lane_refs.get(nid, 0) != 1:
                    errs.append(f"{pid}/{nid}: in {lane_refs.get(nid, 0)} lanes, expected 1")
        for nid in nodes:
            pool_of[nid] = pool_of.get(pid, pid)

    for mf in root.iterfind(".//bpmn:messageFlow", NS):
        s, t = mf.get("sourceRef"), mf.get("targetRef")
        if mf.get("id") not in di_targets:
            errs.append(f"{mf.get('id')}: message flow is not drawn")
        if pool_of.get(s) is not None and pool_of.get(s) == pool_of.get(t):
            errs.append(f"{mf.get('id')}: message flow must cross pools")
    return errs


def main(paths: list[str]) -> int:
    files = [pathlib.Path(p) for p in paths] or sorted((ROOT / "process").glob("*.bpmn"))
    errs = check_xsd_hashes()
    schema = etree.XMLSchema(etree.parse(str(XSD_DIR / "BPMN20.xsd")))
    for f in files:
        try:
            tree = etree.parse(str(f))
        except etree.XMLSyntaxError as e:
            errs.append(f"{f.name}: not well-formed XML: {e}")
            continue
        if not schema.validate(tree):
            for e in schema.error_log:
                errs.append(f"{f.name}:{e.line}: XSD: {e.message}")
            continue
        errs.extend(f"{f.name}: {m}" for m in lint(tree))
    if errs:
        print(f"FAIL BPMN: {len(errs)} problem(s)")
        for e in errs:
            print("  -", e)
        return 1
    print(f"ok BPMN: {len(files)} file(s) valid against the BPMN 2.0 XSD and lint-clean")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
