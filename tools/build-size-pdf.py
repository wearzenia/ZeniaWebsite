#!/usr/bin/env python3
"""
Makes Assets/zenia-size-chart.pdf from the size charts in tools/collections_data.py
(the same numbers and drawings as the website).

    python3 tools/build-size-pdf.py     (needs Node + Playwright; run by hand, then commit the PDF)
"""
import importlib.util
import os
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("bc", os.path.join(HERE, "build-collections.py"))
bc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bc)

W = bc.SIZE_WORDS["en"]
OUT = os.path.join(bc.ROOT, "Assets", "zenia-size-chart.pdf")


def table(kind, rows, note=""):
    has_chest = rows[0][1] is not None
    cols = ["Size"] + (["Chest"] if has_chest else []) + ["Length"]
    head = "".join(f"<th>{c}</th>" for c in cols)
    body = ""
    for size, chest, length in rows:
        cells = "".join(f"<td><b>{a}</b><small>{b}</small></td>" for a, b in
                        ([bc.inch(chest)] if has_chest else []) + [bc.inch(length)])
        body += f"<tr><th>{size}</th>{cells}</tr>"
    note_html = f"<span>{note}</span>" if note else ""
    return (f'<section><h2>{W["titles"][kind].upper()}{note_html}</h2>'
            f'<table class="c{len(cols)}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></section>')


charts = [(kind, rows) for slug in bc.SIZE_CHARTS for kind, rows in bc.SIZE_CHARTS[slug]]
tables = "".join(table(k, r, W["relaxed"] if k == "kaftan" else "") for k, r in charts)
drawings = "".join(f'<figure>{bc.size_svg(k, "en")}<figcaption>{W["drawing"][k]}</figcaption></figure>' for k, _ in charts)
how = "".join(f"<p><b>{a}</b> — {b}</p>" for a, b in list(W["how"]) + [W["how_kaftan"]])

HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=DM+Sans:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  @page {{ size: 810pt 1215pt; margin: 0; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  html, body {{ width: 1080px; height: 1620px; }}
  body {{ background: #FBF8F4; font-family: 'DM Sans', sans-serif; color: #231D1B; position: relative; }}
  header {{ background: #A3211B; height: 192px; padding: 0 64px; display: flex; justify-content: space-between; align-items: center; }}
  .logo b {{ font-family: 'EB Garamond', serif; font-weight: 400; font-size: 66px; letter-spacing: .08em; color: #fff; display: block; line-height: 1; }}
  .logo i {{ font-family: 'EB Garamond', serif; color: rgba(255,255,255,.9); font-size: 20px; }}
  .title {{ text-align: right; }}
  .title b {{ font-family: 'EB Garamond', serif; font-weight: 400; font-size: 36px; letter-spacing: .1em; color: #D9B27A; display: block; }}
  .title span {{ color: #fff; font-size: 15px; }}
  main {{ padding: 46px 64px 0; }}
  .grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 44px 48px; }}
  h2 {{ font-family: 'EB Garamond', serif; font-weight: 500; font-size: 26px; letter-spacing: .06em; border-bottom: 1px solid #8a7f7a; padding-bottom: 8px; margin-bottom: 14px; display: flex; justify-content: space-between; align-items: baseline; }}
  h2 span {{ font-family: 'DM Sans', sans-serif; font-size: 13px; letter-spacing: 0; color: #5C4A44; font-weight: 400; }}
  table {{ width: 100%; border-collapse: collapse; }}
  thead th {{ background: #231D1B; color: #fff; font-size: 13px; font-weight: 500; padding: 13px 18px; text-align: center; }}
  thead th:first-child {{ text-align: left; }}
  tbody th {{ font-family: 'EB Garamond', serif; font-weight: 400; font-size: 23px; color: #A3211B; text-align: left; padding: 0 18px; }}
  tbody tr {{ height: 57px; border-bottom: 1px solid #e6ddd6; }}
  tbody tr:nth-child(even) {{ background: #F4EEE8; }}
  td {{ text-align: center; line-height: 1.1; }}
  td b {{ font-size: 17px; font-weight: 600; display: block; }}
  td small {{ font-size: 11px; color: #5C4A44; }}
  .c3 th:first-child, .c3 td:first-child {{ width: 38%; }}
  .c2 th:first-child {{ width: 54%; }}
  .measure {{ margin-top: 44px; }}
  .figs {{ display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px; }}
  figure {{ background: #fff; border: 1px solid #e6ddd6; border-radius: 8px; padding: 22px 18px 14px; text-align: center; }}
  figure svg {{ width: 100%; height: 190px; }}
  figcaption {{ font-family: 'EB Garamond', serif; font-size: 20px; margin-top: 8px; }}
  .g {{ fill: #F3EEE8; stroke: #231D1B; stroke-width: 1.2; stroke-linejoin: round; }}
  .d {{ fill: none; stroke: #231D1B; stroke-width: .8; opacity: .55; }}
  .b {{ fill: #231D1B; }}
  .m {{ stroke: #A3211B; stroke-width: 1.1; }}
  .p {{ fill: #A3211B; }}
  .t {{ fill: #A3211B; font: 600 7px 'DM Sans', sans-serif; text-anchor: middle; paint-order: stroke; stroke: #F3EEE8; stroke-width: 2.4; }}
  .how {{ margin-top: 24px; font-size: 15px; }}
  .how p {{ margin-bottom: 16px; }}
  .note {{ border: 1px solid #C9A96E; border-radius: 6px; padding: 12px 18px; font-size: 13px; color: #5C4A44; background: #fff; }}
  footer {{ position: absolute; left: 0; right: 0; bottom: 0; height: 58px; background: #231D1B; color: #fff; padding: 0 64px; display: flex; justify-content: space-between; align-items: center; font-size: 15px; }}
  footer b {{ font-family: 'EB Garamond', serif; font-weight: 400; color: #D9B27A; letter-spacing: .12em; font-size: 19px; }}
</style></head><body>
<header>
  <div class="logo"><b>ZENIA</b><i>Where Comfort Begins…</i></div>
  <div class="title"><b>NIGHTWEAR SIZE CHART</b><span>Garment measurements in inches · cm shown below each value</span></div>
</header>
<main>
  <div class="grid">{tables}</div>
  <section class="measure"><h2>WHERE WE MEASURE<span>{W['flat']}</span></h2>
    <div class="figs">{drawings}</div>
    <div class="how">{how}</div>
    <p class="note">{W['note']}</p>
  </section>
</main>
<footer><b>ZENIA</b><span>Need help with sizing? Call <strong>+91 7718912170</strong></span></footer>
</body></html>"""

JS = """
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: process.argv[3], width: '1080px', height: '1620px', printBackground: true, pageRanges: '1' });
  await b.close();
})();
"""

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        html, js = os.path.join(d, "chart.html"), os.path.join(d, "pdf.js")
        open(html, "w", encoding="utf-8").write(HTML)
        open(js, "w").write(JS)
        subprocess.run(["node", js, html, OUT], check=True)
    print("wrote", os.path.relpath(OUT, bc.ROOT))
