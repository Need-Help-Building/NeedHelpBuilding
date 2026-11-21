"""Build NHB handbook PDFs.

Usage:  python build.py 01            (builds one module)
        python build.py 01 --previews (also writes a PNG per page to previews/<module>/)

Each module lives in src/<id>/ as numbered HTML partials (00-front.html, 01-...). They are joined into
src/_<id>.html, rendered in headless Chromium and printed to an A4 PDF. Every page is checked for overflow
so no text is ever silently cut off.
"""
import sys, pathlib, asyncio
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"

MODULES = {
    "01": ("NHB-01-Digital-World.pdf", "Understanding the Digital World", "Module 01"),
    "02": ("NHB-02-Digital-Marketing.pdf", "Digital Marketing and Online Visibility", "Module 02"),
    "03": ("NHB-03-Branding-Design.pdf", "Branding and Graphic Design", "Module 03"),
    "04": ("NHB-04-Software-Applications.pdf", "Software and Applications", "Module 04"),
    "05": ("NHB-05-AI-Automation.pdf", "AI and Business Automation", "Module 05"),
    "06": ("NHB-06-Website-Planning.pdf", "Website Planning and Structure", "Module 06"),
    "07": ("NHB-07-Infrastructure.pdf", "Understanding Website Infrastructure", "Module 07"),
    "08": ("NHB-08-Testing-QA.pdf", "Testing and Quality Assurance", "Module 08"),
    "09": ("NHB-09-NHB-Services.pdf", "Understanding NHB and Its Services", "Module 09"),
    "10": ("NHB-10-Customer-Requirements.pdf", "Understanding Customer Requirements", "Module 10"),
    "00": ("NHB-00-Master-Index.pdf", "Master Index", "Series Index"),
}

TEMPLATE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="nhb.css"></head>
<body data-series="Digital Awareness Handbook" data-module="{module}">
{body}
<script src="nhb.js"></script>
</body></html>"""

CHECK = """() => {
  const out = [];
  document.querySelectorAll('.page').forEach(p => {
    const n = p.dataset.n;
    p.querySelectorAll('.page-inner').forEach(inner => {
      if (inner.scrollHeight > inner.clientHeight + 1) out.push(`p${n}: vertical overflow by ${inner.scrollHeight - inner.clientHeight}px`);
      if (inner.scrollWidth > inner.clientWidth + 1) out.push(`p${n}: horizontal overflow by ${inner.scrollWidth - inner.clientWidth}px`);
    });
    p.querySelectorAll('table, .figure, svg, .card, .nhb-card').forEach(el => {
      const r = el.getBoundingClientRect(), pr = p.getBoundingClientRect();
      if (r.right > pr.right - 1 || r.left < pr.left + 1) out.push(`p${n}: ${el.tagName.toLowerCase()}.${el.className.baseVal ?? el.className} crosses page edge`);
    });
    const missing = p.querySelector('[data-ref]') && [...p.querySelectorAll('[data-ref]')].filter(e => e.textContent === '??');
    if (missing && missing.length) out.push(`p${n}: ${missing.length} unresolved TOC refs`);
  });
  return out;
}"""


async def build(mod: str, previews: bool):
    pdf_name, title, module_label = MODULES[mod]
    parts = sorted((SRC / mod).glob("*.html"))
    body = "\n".join(p.read_text(encoding="utf-8") for p in parts)
    html_path = SRC / f"_{mod}.html"
    html_path.write_text(TEMPLATE.format(title=f"NHB {module_label} — {title}", module=module_label, body=body), encoding="utf-8")

    async with async_playwright() as pw:
        browser = await pw.chromium.launch()
        page = await browser.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2 if previews else 1)
        await page.goto(html_path.as_uri())
        await page.wait_for_function("window.__nhbReady === true")
        await page.evaluate("document.fonts.ready")
        await page.wait_for_timeout(300)
        problems = await page.evaluate(CHECK)
        n_pages = await page.evaluate("document.querySelectorAll('.page').length")
        if previews:
            out = ROOT / "previews" / mod
            out.mkdir(parents=True, exist_ok=True)
            for f in out.glob("*.png"):
                f.unlink()
            els = await page.query_selector_all(".page")
            await page.emulate_media(media="print")
            for i, el in enumerate(els, 1):
                await el.screenshot(path=str(out / f"p{i:02d}.png"))
        await page.emulate_media(media="print")
        await page.pdf(path=str(ROOT / pdf_name), format="A4", print_background=True, prefer_css_page_size=True,
                       margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
        await browser.close()

    print(f"{pdf_name}: {n_pages} pages")
    if problems:
        print("LAYOUT PROBLEMS:")
        for p in problems:
            print("  -", p)
    else:
        print("Layout check: no overflow, nothing crosses the page edge, all TOC refs resolved.")


if __name__ == "__main__":
    mods = [a for a in sys.argv[1:] if not a.startswith("--")]
    for m in mods:
        asyncio.run(build(m, "--previews" in sys.argv))
