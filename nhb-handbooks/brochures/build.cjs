// Build NHB client documents (proposals, quotations).
// Usage: node brochures/build.cjs <id> [--previews]   e.g. b01 (3-page proposal), b02 (2-page quotation)
// Joins src/<id>/*.html into src/_<id>.html (shares nhb.css, nhb.js, fonts and logos with the handbooks),
// prints an A4 PDF to brochures/, and checks every page for overflow like build.py does.
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const SRC = path.join(ROOT, "src");
const DOCS = {
  b01: { pdf: "NHB-Proposal-Clinics-Hospitals.pdf", title: "NHB Proposal — Clinics &amp; Hospitals", module: "Proposal" },
  b02: { pdf: "NHB-Quotation-Patient-Followup-Dashboard.pdf", title: "NHB Proposal &amp; Quotation — Patient Follow-up and Clinic Dashboard", module: "Quotation" },
  b03: { pdf: "NHB-Quotation-Santosh-Diagnostics.pdf", title: "NHB Proposal &amp; Quotation — Santosh Diagnostics", module: "Quotation" },
};
const ID = process.argv.slice(2).find((a) => !a.startsWith("--")) || "b01";
const DOC = DOCS[ID];
if (!DOC) throw new Error(`Unknown document id ${ID}`);
const PDF = path.join(__dirname, DOC.pdf);

const TEMPLATE = (body) => `<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>${DOC.title}</title>
<link rel="stylesheet" href="nhb.css"></head>
<body data-series="Clinics &amp; Hospitals" data-module="${DOC.module}">
${body}
<script src="nhb.js"></script>
</body></html>`;

const CHECK = () => {
  const out = [];
  document.querySelectorAll(".page").forEach((p) => {
    const n = p.dataset.n;
    p.querySelectorAll(".page-inner").forEach((inner) => {
      if (inner.scrollHeight > inner.clientHeight + 1) out.push(`p${n}: vertical overflow by ${inner.scrollHeight - inner.clientHeight}px`);
      if (inner.scrollWidth > inner.clientWidth + 1) out.push(`p${n}: horizontal overflow by ${inner.scrollWidth - inner.clientWidth}px`);
    });
    p.querySelectorAll("table, .figure, svg, .card, .nhb-card, .later, .tile").forEach((el) => {
      const r = el.getBoundingClientRect(), pr = p.getBoundingClientRect();
      if (r.right > pr.right - 1 || r.left < pr.left + 1) out.push(`p${n}: ${el.tagName.toLowerCase()} crosses page edge`);
    });
  });
  return out;
};

(async () => {
  const previews = process.argv.includes("--previews");
  const parts = fs.readdirSync(path.join(SRC, ID)).filter((f) => f.endsWith(".html")).sort();
  const body = parts.map((f) => fs.readFileSync(path.join(SRC, ID, f), "utf8")).join("\n");
  const htmlPath = path.join(SRC, `_${ID}.html`);
  fs.writeFileSync(htmlPath, TEMPLATE(body));

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: previews ? 2 : 1 });
  await page.goto("file://" + htmlPath);
  await page.waitForFunction("window.__nhbReady === true");
  await page.evaluate("document.fonts.ready");
  await page.waitForTimeout(300);
  const problems = await page.evaluate(CHECK);
  const nPages = await page.evaluate("document.querySelectorAll('.page').length");

  if (previews) {
    const out = path.join(ROOT, "previews", ID);
    fs.mkdirSync(out, { recursive: true });
    for (const f of fs.readdirSync(out)) fs.unlinkSync(path.join(out, f));
    await page.emulateMedia({ media: "print" });
    const els = await page.$$(".page");
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(out, `p${String(i + 1).padStart(2, "0")}.png`) });
  }
  await page.emulateMedia({ media: "print" });
  await page.pdf({ path: PDF, format: "A4", printBackground: true, preferCSSPageSize: true, margin: { top: "0", bottom: "0", left: "0", right: "0" } });
  await browser.close();

  console.log(`${path.basename(PDF)}: ${nPages} pages`);
  if (problems.length) { console.log("LAYOUT PROBLEMS:"); problems.forEach((p) => console.log("  -", p)); process.exitCode = 1; }
  else console.log("Layout check: no overflow, nothing crosses the page edge.");
})();
