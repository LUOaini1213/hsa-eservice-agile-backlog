"""Render process/*.bpmn with bpmn-js and uml/*.mmd with Mermaid in headless Chromium.

  python tools/render_diagrams.py           # write SVG + PNG into */rendered/
  python tools/render_diagrams.py --check   # import/parse only, plus stale check

--check fails if bpmn-js reports any import warning (unknown element, missing
DI, broken reference), if Mermaid cannot parse a diagram, or if a committed
BPMN SVG does not draw exactly the elements in its .bpmn file. Pixel output
depends on fonts, so PNG/SVG bytes are not compared.

Needs `npm ci` (bpmn-js and mermaid, pinned in package.json) and Playwright's
Chromium. No network access at run time.
"""
from __future__ import annotations

import argparse
import os
import pathlib
import re
import sys

from lxml import etree
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
NM = pathlib.Path(os.environ.get("NODE_MODULES_DIR", ROOT / "node_modules"))
BPMN_JS = NM / "bpmn-js" / "dist" / "bpmn-viewer.production.min.js"
BPMN_CSS = [NM / "bpmn-js" / "dist" / "assets" / "diagram-js.css", NM / "bpmn-js" / "dist" / "assets" / "bpmn-js.css"]
MERMAID = NM / "mermaid" / "dist" / "mermaid.min.js"


NOT_DRAWN = {"definitions", "process", "laneSet", "documentation", "messageEventDefinition", "message"}


def bpmn_ids(path: pathlib.Path) -> set[str]:
    """IDs of every semantic element that should appear on the diagram."""
    tree = etree.parse(str(path))
    model = "{http://www.omg.org/spec/BPMN/20100524/MODEL}"
    return {el.get("id") for el in tree.iter() if isinstance(el.tag, str) and el.tag.startswith(model)
            and el.get("id") and el.tag[len(model):] not in NOT_DRAWN}


def render_bpmn(page, path: pathlib.Path):
    page.set_content('<html><body style="margin:0;background:#fff"><div id="c" style="width:4000px;height:1200px"></div></body></html>')
    for css in BPMN_CSS:
        page.add_style_tag(path=str(css))
    page.add_script_tag(path=str(BPMN_JS))
    return page.evaluate(
        """async (xml) => {
            const viewer = new BpmnJS({ container: '#c' });
            const { warnings } = await viewer.importXML(xml);
            const canvas = viewer.get('canvas');
            const inner = canvas.viewbox().inner;
            const c = document.getElementById('c');
            c.style.width = Math.ceil(inner.width + 40) + 'px';
            c.style.height = Math.ceil(inner.height + 40) + 'px';
            canvas.resized();
            canvas.viewbox({ x: inner.x - 20, y: inner.y - 20, width: inner.width + 40, height: inner.height + 40 });
            const { svg } = await viewer.saveSVG();
            const drawn = viewer.get('elementRegistry').getAll().map(e => e.id).filter(id => !id.endsWith('_label'));
            return { warnings: warnings.map(w => w.message), svg, drawn,
                     size: [Math.ceil(inner.width + 40), Math.ceil(inner.height + 40)] };
        }""",
        path.read_text(encoding="utf-8"),
    )


def render_mermaid(page, path: pathlib.Path):
    page.set_content('<html><body style="margin:0;background:#fff"><div id="m"></div></body></html>')
    page.add_script_tag(path=str(MERMAID))
    return page.evaluate(
        """async (text) => {
            mermaid.initialize({ startOnLoad: false, theme: 'neutral', securityLevel: 'strict' });
            try { await mermaid.parse(text); } catch (e) { return { error: String(e.message || e) }; }
            const { svg } = await mermaid.render('d', text);
            document.getElementById('m').innerHTML = svg;
            return { svg };
        }""",
        path.read_text(encoding="utf-8"),
    )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    errs: list[str] = []
    for f in (BPMN_JS, MERMAID):
        if not f.exists():
            print(f"FAIL render: {f.relative_to(ROOT)} missing; run npm ci")
            return 1
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1600, "height": 1000})
        for bpmn in sorted((ROOT / "process").glob("*.bpmn")):
            res = render_bpmn(page, bpmn)
            for w in res["warnings"]:
                errs.append(f"{bpmn.name}: bpmn-js import warning: {w}")
            expected = bpmn_ids(bpmn)
            missing = expected - set(res["drawn"])
            if missing:
                errs.append(f"{bpmn.name}: bpmn-js did not draw {sorted(missing)}")
            svg_path = ROOT / "process" / "rendered" / f"{bpmn.stem}.svg"
            if args.check:
                if not svg_path.exists():
                    errs.append(f"{svg_path.name}: missing, run tools/render_diagrams.py")
                else:
                    in_svg = set(re.findall(r'data-element-id="([^"]+)"', svg_path.read_text(encoding="utf-8")))
                    in_svg = {i for i in in_svg if not i.endswith("_label") and not i.startswith("collab_")}
                    exp = {i for i in expected if not i.startswith("collab_")}
                    if in_svg != exp:
                        errs.append(f"{svg_path.name}: stale; differs from {bpmn.name} by {sorted(in_svg ^ exp)}")
            else:
                svg_path.parent.mkdir(exist_ok=True)
                svg_path.write_text(res["svg"], encoding="utf-8", newline="\n")
                w, h = res["size"]
                page.set_viewport_size({"width": min(w, 4000), "height": min(h, 2000)})
                page.locator("#c").screenshot(path=str(svg_path.with_suffix(".png")))
                page.set_viewport_size({"width": 1600, "height": 1000})
                print(f"rendered {bpmn.name}: {len(res['drawn'])} elements")
        for mmd in sorted((ROOT / "uml").glob("*.mmd")):
            res = render_mermaid(page, mmd)
            if "error" in res:
                errs.append(f"{mmd.name}: Mermaid parse error: {res['error'][:300]}")
                continue
            if not args.check:
                out = ROOT / "uml" / "rendered" / f"{mmd.stem}.svg"
                out.parent.mkdir(exist_ok=True)
                out.write_text(res["svg"], encoding="utf-8", newline="\n")
                page.locator("#m svg").screenshot(path=str(out.with_suffix(".png")))
                print(f"rendered {mmd.name}")
        # Mermaid blocks embedded in Markdown are parsed too (GitHub renders them).
        for md in sorted(ROOT.glob("*.md")) + sorted(ROOT.glob("*/*.md")):
            if "node_modules" in md.parts:
                continue
            blocks = re.findall(r"```mermaid\n(.*?)```", md.read_text(encoding="utf-8"), re.S)
            for i, block in enumerate(blocks):
                tmp = ROOT / "uml" / ".block.mmd"
                tmp.write_text(block, encoding="utf-8")
                try:
                    res = render_mermaid(page, tmp)
                finally:
                    tmp.unlink()
                if "error" in res:
                    errs.append(f"{md.relative_to(ROOT)} mermaid block {i + 1}: {res['error'][:300]}")
        browser.close()
    if errs:
        print(f"FAIL render: {len(errs)} problem(s)")
        for e in errs:
            print("  -", e)
        return 1
    print("ok diagrams: bpmn-js imported every BPMN file without warnings; Mermaid parsed every UML diagram")
    return 0


if __name__ == "__main__":
    sys.exit(main())
