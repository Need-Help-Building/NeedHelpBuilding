---
name: nhb-quotation
description: Create NeedHelpBuilding (NHB) client proposals and quotations as formal two-page A4 PDFs in the NHB brand (black letterhead, NHB logo, yellow accents, Geist and Geist Mono). Use whenever the user asks for an NHB brochure, proposal, quotation, quote, pricing sheet or scope document for a client (clinics, hospitals, diagnostic centres or any business), or wants to change one. Contains everything needed on a new computer: setup commands, the full HTML/CSS template with the logo built in, the build script, writing rules, the pricing catalogue and a library of scope terms.
---

# NHB proposal & quotation PDFs

This skill produces a **formal, two-page A4 PDF** in the NeedHelpBuilding style. Page 1 is a letter with outcomes and deliverables; page 2 is pricing, supporting detail and scope terms. Everything needed is in this file: nothing has to be downloaded from the NHB website or found later.

The output looks like this:

- **Page 1:** black letterhead band (NHB logo, "NeedHelpBuilding", "Proposal & Quotation", date) with a yellow rule segment under it → uppercase title and "Prepared for …" line → To/From box → Subject, "Dear Sir/Madam," and a 2–3 sentence letter → **01 Outcomes** (2 × 2 numbered grid) → **02 Deliverables** (numbered table) → footer.
- **Page 2:** slim black letterhead (logo, "Proposal & Quotation · Client") → **03 Quotation** (single price table) or **03 Pricing · Two options** (two cards, the recommended one emphasised) → **04** supporting detail (e.g. SEO/AEO/GEO table or "What Option B adds") → **05 Scope notes & terms** (two-column numbered list) → footer with page number.

---

## 0. Installing this skill

- **Claude Code (any computer):** save this file as `~/.claude/skills/nhb-quotation/SKILL.md` (all projects) or `<project>/.claude/skills/nhb-quotation/SKILL.md` (one project). Start a new session; ask for "an NHB quotation for <client>".
- **Claude apps (claude.ai / desktop):** put this file in a folder named `nhb-quotation`, zip the folder, and upload it under Settings → Capabilities → Skills. Building PDFs needs a session that can run Node.js (Claude Code, or an app session with code execution).

---

## 1. One-time setup on a new computer

Do this once per computer. All commands are for a terminal (macOS Terminal, Linux shell, or Windows PowerShell).

### 1.1 Install Node.js 20 or newer

Check first:

```bash
node -v
```

If it prints `v20` or higher, skip ahead. Otherwise install the LTS version:

- **macOS:** `brew install node` (Homebrew), or the LTS installer from https://nodejs.org
- **Windows:** `winget install OpenJS.NodeJS.LTS`, then open a new PowerShell window
- **Ubuntu/Debian:** `curl -fsSL https://deb.nodesource.com/setup_22.x | sudo -E bash - && sudo apt-get install -y nodejs`

### 1.2 Create the workspace

The workspace lives at `~/nhb-quotes` (on Windows `%USERPROFILE%\nhb-quotes`). If it already exists with `build.mjs`, `templates/quotation.html` and `node_modules/`, skip to section 2.

```bash
mkdir -p ~/nhb-quotes/templates ~/nhb-quotes/docs ~/nhb-quotes/out ~/nhb-quotes/previews
cd ~/nhb-quotes
npm init -y
npm install playwright@1.65.2 geist@1.9.2
npx playwright install chromium
```

On Windows PowerShell use `mkdir $HOME\nhb-quotes\templates, $HOME\nhb-quotes\docs, $HOME\nhb-quotes\out, $HOME\nhb-quotes\previews` and `cd $HOME\nhb-quotes` for the first two lines; the npm lines are the same.

On Linux, if Chromium fails to start with a missing-library error, run `npx playwright install --with-deps chromium` (needs sudo).

What these give you:

- `playwright` drives Chromium to print the HTML to PDF and take preview images.
- `geist` contains the brand fonts. The template loads them from `node_modules/geist/dist/fonts/…`, so the fonts work offline and are always the exact files used.
- If a Chrome or Chromium is already installed and you do not want Playwright's copy, set `CHROMIUM_PATH` to its executable when building (e.g. `CHROMIUM_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" node build.mjs …`).

### 1.3 Write the two project files

Create both files exactly as given below (sections 6 and 7):

- `~/nhb-quotes/build.mjs` (section 6)
- `~/nhb-quotes/templates/quotation.html` (section 7)

Then check the setup by building the template itself:

```bash
cd ~/nhb-quotes
node build.mjs templates/quotation.html --previews
```

Expected output ends with `Checks passed: fonts loaded, no overflow, nothing crosses the page edge.` and creates `out/quotation.pdf` (2 pages) plus `previews/quotation/p01.png` and `p02.png`.

Final layout:

```
nhb-quotes/
  build.mjs                  build + checks
  templates/quotation.html   master template (a complete worked example)
  docs/<client-slug>.html    one file per client document
  out/<client-slug>.pdf      finished PDFs
  previews/<client-slug>/    p01.png, p02.png for review
  node_modules/              playwright, geist (fonts)
```

`docs/` and `templates/` must stay exactly one folder below the project root, because the font paths in the HTML are `../node_modules/…`.

---

## 2. Workflow for every new document

1. **Collect the facts.** Client name, who it is addressed to, what is being sold, every price (one-time, monthly, per unit), what is extra, and any options. If a price or scope item is unclear, ask once, in one message, before building. Never invent prices; use only the user's figures or the catalogue in section 4 (and say which catalogue prices you reused).
2. **Copy the template:** `cp templates/quotation.html docs/<client-slug>.html` (slug: lowercase, hyphens, e.g. `santosh-diagnostics`).
3. **Edit the copy:** change the `<title>`, the date (today, written like `4 December 2026`), the title and "Prepared for" line, To box, Subject, letter, 01 Outcomes, 02 Deliverables, page-2 letterhead client name, 03 pricing, 04 detail section and 05 terms. Use only the components in section 8. Follow the writing rules in section 3.
4. **Build with previews:** `node build.mjs docs/<client-slug>.html --previews`
5. **Fix every reported problem** and rebuild until the checks pass (section 9 lists fixes for overflow).
6. **Look at both preview PNGs** (`previews/<client-slug>/p01.png`, `p02.png`). Check: totals line up, nothing is clipped, no orphan word on its own line in a heading, the recommended option stands out, the page-2 bottom is not more than about a quarter empty (if it is, add a useful term or a detail row).
7. **Deliver** `out/<client-slug>.pdf` to the user with a short summary: what is in it, and a numbered list of the assumptions they should confirm (anything you inferred rather than were told, e.g. revision period, what is extra, page count, payment terms).

When the user asks for a change to an existing document, edit `docs/<client-slug>.html`, rebuild with `--previews`, re-check, and send the PDF again.

---

## 3. Writing rules (house style)

These come from the owner's feedback on earlier documents. Follow all of them.

**Tone**
- Very formal, simple and professional. Minimal text: say what we offer and what the client gets, not the whole story.
- Calm, never salesy or eager. No exclamation marks, no "amazing", "best", "cutting-edge", "limited time", "don't miss". When there is a recommended option, let the layout and the numbers carry it; the words stay plain ("Recommended", "The scope we discussed.").
- Do not oversell. Do not promise rankings, AI citations, revenue or patient numbers.
- Address the reader as "you/your"; we are "we" / "NeedHelpBuilding (NHB)".

**Structure (always this order)**
1. Letterhead with "Proposal & Quotation" and the date.
2. Title (what it is, 2–5 words, uppercase by CSS) and one line "Prepared for <Client>" or "For <audience>" (e.g. "For clinics and hospitals").
3. To/From box. To: "The Owner / Administrator" plus the client name; if the client is generic (a brochure for many clinics), leave a blank fill line (`<span class="fill"></span>`) under "The Owner / Administrator".
4. "Subject: …" kept short (3–7 words), then "Dear Sir/Madam,", then a 2–3 sentence letter: what we propose, the one credibility line if relevant, and "The quotation follows on page 2." (or "Two pricing options follow on page 2.").
5. **01 Outcomes first**: exactly four outcomes, each a short bold heading plus one sentence about what the client can now do or see. Outcomes before deliverables, always.
6. **02 Deliverables**: numbered table, 6–8 rows, each row one line or two.
7. Page 2: **03 Quotation** (or **03 Pricing · Two options**), **04** supporting detail, **05 Scope notes & terms**.
8. **No signature block, no "Yours sincerely", no closing line, no "Accepted by" box.**

**Content rules**
- Two A4 pages. Never three unless the user asks.
- Prices in Indian rupees with the ₹ sign and Indian digit grouping: ₹2,000 · ₹25,000 · ₹1,00,000 · ₹12,50,000. In tables write amounts without ₹ when the section bar already says "Amounts in ₹"; totals always carry ₹.
- Always state "exclusive of GST" (in the 03 bar and as term 1).
- Do not present work in phases ("Phase 1 / Phase 2 / later"). Propose what is being sold now; a bigger scope is shown as a second option, not as a later phase.
- Do not offer a CMS or "update the website yourself" features.
- Never name cities or say where NHB is expanding (no Lucknow, Bangalore, Lakhimpur or any other city). Never say a product is being trialled, piloted or launched, or that we are looking for first customers.
- **SocialGenie** (NHB's WhatsApp tool) is introduced with this exact credibility line when it is part of the offer: "we will integrate **SocialGenie**, our own curated tool, tested in 3+ cities and connected through Meta's official WhatsApp Business signup." Do not add other claims about it.
- When a bundle is cheaper than buying parts separately, show the standalone price **struck through** beside the offered price, both on the line item and on the total (component in section 8.7). Add a term that the reduced rate applies only when taken together.
- Include every scope term that prevents a later dispute (section 5): what is included, what is extra, who provides what, what happens after approval, what is not guaranteed, ownership and data, when work starts.
- Hospitals or larger sites: add "For hospitals, scope and pricing are confirmed after a walkthrough of departments and reception flow."
- Spelling: Indian/British English (optimised, centre, enquiries). Use "WhatsApp", "Google Business Profile", "Search Console", "SEO", "AEO", "GEO".

---

## 4. Brand and price facts

**Company details (use exactly)**
- Name: NeedHelpBuilding (short form NHB; write "NeedHelpBuilding (NHB)" in the From box)
- Website: needhelpbuilding.com
- Email: hello@needhelpbuilding.com
- Phone: +91 92190 61093
- Footer line on every page: `NeedHelpBuilding · needhelpbuilding.com · hello@needhelpbuilding.com · +91 92190 61093`, page number on the right as `01 / 02`.

**Logo:** the NHB wordmark (N and B in ivory, H in yellow). It is built into the template as inline SVG (`<svg class="logo" …>`); the ivory parts use `currentColor` and the H is `#ffd000`. Never replace it with text, never recolour the H, and only place it on the black letterhead.

**Colours**

| Token | Hex | Use |
|---|---|---|
| `--ink` | #171717 | text, letterhead band, black section bars, borders |
| `--ink-2` / `--ink-3` | #1f1f1e / #2c2b29 | body and secondary text |
| `--paper` | #fbfaf6 | page background |
| `--ivory` / `--ivory-2` | #f5f3ed / #edeae2 | light section bars, table headers, extra rows |
| `--sun` | #ffd000 | NHB yellow: numbers, rule segment, totals row, tags |
| `--sun-deep` | #e6bb00 | underline of light section bars |
| `--sun-soft` | #fff3b8 | note strip on the recommended option |
| `--muted` / `--faint` | #5f5c55 / #8c887f | labels, struck prices |
| `--line` / `--line-strong` | #e3e0d7 / #cdc9bd | table and grid dividers |

**Fonts:** Geist (all text) and Geist Mono (labels, numbers in section bars, table headers, footer page number). No other fonts. Sizes: title 21pt bold uppercase; letter 10pt; tables 9.3pt; terms 8.3pt; labels 7–7.5pt mono uppercase with wide letter-spacing.

**Pricing catalogue (confirmed in past quotations; reuse only when the same service is sold again, and tell the user which you reused)**

| Service | Price |
|---|---|
| SocialGenie WhatsApp setup and onboarding | ₹10,000 one-time |
| SocialGenie plan | ₹1,000 fixed per month + ₹2 per message (AI usage) |
| Clinic dashboard: wireframes, sitemap, build, SocialGenie API integration | ₹20,000 one-time |
| Website + Google Business Profile + SEO/GEO/AEO/Search Console + consistent branding + funnel to dashboard + unlimited revisions for 12 months, when bundled with the WhatsApp + dashboard scope | ₹25,000 (standalone rate ₹50,000, shown struck through) |
| Two-option clinic quotation | Option A ₹30,000 one-time; Option B ₹55,000 one-time (~~₹80,000~~); both + monthly plan |
| Website (5 pages) + WhatsApp booking form + SEO/AEO/GEO set up and tested (Santosh Diagnostics) | ₹25,000 one-time; domain and hosting extra at actuals |

Monthly example line used on the two-option page: "Both options share the same monthly plan (e.g. 500 messages = ₹2,000 a month)." (₹1,000 + 500 × ₹2).

---

## 5. Terms library (section 05)

Pick every term that applies, adapt the client name, and keep 8–13 terms. Bold only the key phrase. Order: money → scope → client responsibilities → exclusions/guarantees → ownership → start.

1. All amounts are in Indian rupees and **exclusive of GST**.
2. The monthly plan is **₹1,000 fixed** (charged every month, whatever the usage) **+ ₹2 per message sent**.
3. **Domain and hosting are not included** in ₹X. They are bought in <Client>'s name and billed at actuals, with yearly renewals.
4. The website covers the N pages listed in 02. Additional pages or features are quoted separately.
5. The dashboard covers the screens in the approved wireframes and sitemap. Changes after approval are quoted separately.
6. Changes after design approval are quoted separately.
7. Unlimited revisions (Option B) cover changes to the delivered dashboard, website and Google profile for 12 months from go-live. New features or new pages are quoted separately.
8. The clinic provides its WhatsApp Business number, Meta verification documents, patient list and message content. WhatsApp approvals depend on Meta's review and timelines.
9. <Client> provides the content (e.g. test list and prices, logo, photos, timings, address, WhatsApp number) and is responsible for the accuracy of prices and medical details.
10. Patient consent to receive WhatsApp messages is the clinic's responsibility.
11. Bookings arrive as WhatsApp messages and are confirmed by your staff. Automated replies, reminders and online payments are not included.
12. Search rankings and AI citations depend on Google and AI platforms and are not guaranteed. Testing confirms the setup is correct.
13. The ₹X rate for <work> applies only with Option A. Taken separately, it is quoted at the standalone rate.
14. Not included: social media management, advertising (and Google Business Profile management when not sold).
15. Third-party charges not listed in this quotation, if any, are payable at actuals.
16. Patient data remains the property of the clinic. / Patient details shared through bookings remain with <Client>.
17. The website and its access are handed over on full payment.
18. Work begins once this scope is confirmed in writing.
19. For hospitals, scope and pricing are confirmed after a walkthrough of departments and reception flow.

Do not add payment schedules, revision counts, timelines or penalties unless the user gives them.

---

## 6. File: `build.mjs`

Usage: `node build.mjs docs/<name>.html` for the PDF only, add `--previews` for PNG previews. It writes `out/<name>.pdf`, checks that Geist and Geist Mono really loaded, and checks that nothing on any page overflows or crosses the page edge. It exits with code 1 and prints the problems if a check fails.

```js
// NHB quotation builder: HTML -> A4 PDF + PNG previews + layout check.
// Usage: node build.mjs docs/<name>.html            (PDF only)
//        node build.mjs docs/<name>.html --previews (PDF + previews/<name>/pNN.png)
import { chromium } from "playwright";
import fs from "node:fs";
import path from "node:path";
import { pathToFileURL } from "node:url";

const input = process.argv.slice(2).find((a) => !a.startsWith("--"));
if (!input) { console.error("Usage: node build.mjs docs/<name>.html [--previews]"); process.exit(2); }
const previews = process.argv.includes("--previews");
const src = path.resolve(input);
const name = path.basename(src, ".html");
const outDir = path.resolve("out");
fs.mkdirSync(outDir, { recursive: true });

// CHROMIUM_PATH lets you use an already-installed Chrome/Chromium instead of "npx playwright install chromium".
const browser = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const page = await browser.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: previews ? 2 : 1 });
await page.goto(pathToFileURL(src).href, { waitUntil: "load" });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(200);

// 1. Fonts must be the real Geist / Geist Mono, never a fallback.
const fonts = await page.evaluate(() => {
  const loaded = (fam) => [...document.fonts].some((f) => f.family.replace(/["']/g, "") === fam && f.status === "loaded");
  return { geist: loaded("Geist"), mono: loaded("Geist Mono") };
});

// 2. Nothing may overflow a page or cross its edge.
const problems = await page.evaluate(() => {
  const out = [];
  document.querySelectorAll(".page").forEach((p, i) => {
    const n = String(i + 1).padStart(2, "0");
    const pr = p.getBoundingClientRect();
    p.querySelectorAll(".page-inner").forEach((inner) => {
      if (inner.scrollHeight > inner.clientHeight + 1) out.push(`page ${n}: content too tall by ${inner.scrollHeight - inner.clientHeight}px (~${((inner.scrollHeight - inner.clientHeight) / 3.78).toFixed(1)}mm)`);
      if (inner.scrollWidth > inner.clientWidth + 1) out.push(`page ${n}: content too wide by ${inner.scrollWidth - inner.clientWidth}px`);
    });
    p.querySelectorAll("table, .opt, .outs, .recx, .meta, .sec").forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.right > pr.right - 1 || r.left < pr.left + 1) out.push(`page ${n}: .${el.className || el.tagName} crosses the page edge`);
    });
  });
  return out;
});
const nPages = await page.evaluate(() => document.querySelectorAll(".page").length);

await page.emulateMedia({ media: "print" });
if (previews) {
  const dir = path.resolve("previews", name);
  fs.rmSync(dir, { recursive: true, force: true });
  fs.mkdirSync(dir, { recursive: true });
  const els = await page.$$(".page");
  for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(dir, `p${String(i + 1).padStart(2, "0")}.png`) });
  console.log(`Previews: previews/${name}/p01.png ... p${String(els.length).padStart(2, "0")}.png`);
}
const pdf = path.join(outDir, `${name}.pdf`);
await page.pdf({ path: pdf, format: "A4", printBackground: true, preferCSSPageSize: true, margin: { top: "0", right: "0", bottom: "0", left: "0" } });
await browser.close();

console.log(`PDF: out/${name}.pdf (${nPages} page${nPages === 1 ? "" : "s"})`);
let failed = false;
if (!fonts.geist || !fonts.mono) { failed = true; console.log(`FONT PROBLEM: Geist loaded=${fonts.geist}, Geist Mono loaded=${fonts.mono}. Run "npm install" and keep docs/ one level below the project root.`); }
if (problems.length) { failed = true; console.log("LAYOUT PROBLEMS:"); problems.forEach((p) => console.log("  - " + p)); }
if (!failed) console.log("Checks passed: fonts loaded, no overflow, nothing crosses the page edge.");
process.exitCode = failed ? 1 : 0;
```

---

## 7. File: `templates/quotation.html`

The complete master template. It is a finished worked example (Santosh Diagnostics: website + WhatsApp booking, single price), so copying it and replacing the content always starts from a layout that fits. All CSS is inside it; the logo is the inline `<svg class="logo">` (appears twice: full letterhead and slim letterhead).

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>NHB Proposal &amp; Quotation — Santosh Diagnostics</title>
<style>
/* ---------- NHB quotation design system (self-contained) ---------- */
@font-face { font-family: "Geist"; font-weight: 100 900; font-style: normal; src: url("../node_modules/geist/dist/fonts/geist-sans/Geist-Variable.woff2") format("woff2"); }
@font-face { font-family: "Geist Mono"; font-weight: 100 900; font-style: normal; src: url("../node_modules/geist/dist/fonts/geist-mono/GeistMono-Variable.woff2") format("woff2"); }

:root {
  --ivory: #f5f3ed; --ivory-2: #edeae2; --paper: #fbfaf6;
  --ink: #171717; --ink-2: #1f1f1e; --ink-3: #2c2b29;
  --sun: #ffd000; --sun-deep: #e6bb00; --sun-soft: #fff3b8;
  --muted: #5f5c55; --faint: #8c887f; --line: #e3e0d7; --line-strong: #cdc9bd;
  --sans: "Geist", "Segoe UI", system-ui, sans-serif;
  --mono: "Geist Mono", ui-monospace, Consolas, monospace;
}
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { background: #6f6c66; font-family: var(--sans); color: var(--ink); font-size: 12pt; line-height: 1.55; text-rendering: optimizeLegibility; -webkit-font-smoothing: antialiased; }
@media screen { .page { margin: 0 auto 10mm; box-shadow: 0 2px 18px rgb(0 0 0 / .25); } }
h1, h2, h3, h4 { text-wrap: balance; }
p { text-wrap: pretty; }
strong, b { font-weight: 600; }
.mt-2 { margin-top: 2mm; } .mt-3 { margin-top: 3mm; } .mt-4 { margin-top: 4mm; } .mt-5 { margin-top: 5mm; } .mt-6 { margin-top: 6mm; }
.spacer { flex: 1; }

/* Page: A4, paper background, content box inset 18 mm left/right */
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; background: var(--paper); break-after: page; }
.page:last-child { break-after: auto; }
.page-inner { position: absolute; left: 18mm; right: 18mm; overflow: hidden; display: flex; flex-direction: column; }
.page-inner.first { top: 38mm; bottom: 22mm; }   /* under the full letterhead */
.page-inner.next  { top: 30mm; bottom: 22mm; }   /* under the slim letterhead */

/* Letterhead: black band, logo, document block, ink rule with a yellow segment */
.lh { position: absolute; left: 0; right: 0; top: 0; height: 30mm; }
.lh .band { position: absolute; inset: 0; background: var(--ink); }
.lh .in { position: absolute; left: 18mm; right: 18mm; top: 11mm; display: flex; justify-content: space-between; align-items: flex-start; }
.lh .logo { height: 6.6mm; width: auto; display: block; margin-top: 1.8mm; color: var(--ivory); }
.lh .name { font-family: var(--mono); font-size: 7.5pt; letter-spacing: .12em; text-transform: uppercase; color: var(--ivory); margin-top: 2mm; }
.lh .doc { text-align: right; font-family: var(--mono); font-size: 7.5pt; letter-spacing: .1em; text-transform: uppercase; color: #a9a59c; line-height: 1.6; }
.lh .doc b { color: var(--sun); font-weight: 600; }
.lh .rule { position: absolute; left: 18mm; right: 18mm; bottom: 0; height: .6mm; background: var(--ink); }
.lh .rule::after { content: ""; position: absolute; left: 0; top: .6mm; width: 38mm; height: 1.1mm; background: var(--sun); }
.lh.slim { height: 22mm; }
.lh.slim .in { top: 8mm; }
.lh.slim .logo { height: 4.6mm; margin-top: 1.3mm; }

/* Footer on every page */
.foot { position: absolute; left: 18mm; right: 18mm; bottom: 9mm; border-top: 1px solid var(--line-strong); padding-top: 2.4mm; display: flex; justify-content: space-between; font-size: 8pt; color: var(--muted); }
.foot b { color: var(--ink); font-weight: 600; }
.foot .pg { font-family: var(--mono); letter-spacing: .08em; display: flex; align-items: center; gap: 2mm; color: var(--ink); }
.foot .pg::before { content: ""; width: 2mm; height: 2mm; background: var(--sun); box-shadow: 0 0 0 .3mm var(--ink); }

/* Title block, To/From box, letter */
.title { font-weight: 700; font-size: 21pt; line-height: 1.12; letter-spacing: -.025em; text-transform: uppercase; }
.title-sub { font-weight: 600; font-size: 10.5pt; letter-spacing: .03em; text-transform: uppercase; margin-top: 2mm; }
.meta { display: grid; grid-template-columns: 1.4fr 1fr; border: .35mm solid var(--ink); background: #fff; font-size: 9.5pt; line-height: 1.4; }
.meta > div { padding: 2.2mm 3.4mm; }
.meta > div + div { border-left: .35mm solid var(--ink); }
.meta .k { font-family: var(--mono); font-size: 7pt; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); display: block; margin-bottom: .6mm; }
.meta .fill { display: block; border-bottom: 1px dashed var(--line-strong); height: 5mm; }
.letter { font-size: 10pt; line-height: 1.55; color: var(--ink-2); }
.letter p + p { margin-top: 2mm; }
.letter .subject { font-weight: 600; color: var(--ink); }

/* Section bars: .sec (black, page-1 sections and pricing), .sec.light (ivory, supporting sections) */
.sec { display: flex; justify-content: space-between; align-items: center; background: var(--ink); color: var(--ivory); padding: 2mm 3.4mm 1.8mm; }
.sec .t { font-weight: 600; font-size: 9.5pt; letter-spacing: .08em; text-transform: uppercase; display: flex; gap: 2.6mm; align-items: center; }
.sec .t .n { font-family: var(--mono); font-weight: 500; color: var(--sun); }
.sec .s { font-family: var(--mono); font-size: 7pt; letter-spacing: .1em; text-transform: uppercase; color: var(--sun); }
.sec.light { background: var(--ivory-2); color: var(--ink); border-bottom: .4mm solid var(--sun-deep); }
.sec.light .t .n, .sec.light .s { color: #9a7b00; }

/* Outcomes: 2 x 2 numbered grid */
.outs { display: grid; grid-template-columns: 1fr 1fr; border: .35mm solid var(--ink); border-top: 0; background: #fff; }
.outs > div { padding: 2.4mm 3.6mm 2.6mm; display: grid; grid-template-columns: 7mm 1fr; column-gap: 2mm; }
.outs > div:nth-child(even) { border-left: 1px solid var(--line-strong); }
.outs > div:nth-child(n+3) { border-top: 1px solid var(--line-strong); }
.outs .i { width: 6mm; height: 6mm; display: grid; place-items: center; background: var(--sun); box-shadow: 0 0 0 .3mm var(--ink); font-family: var(--mono); font-size: 7.5pt; margin-top: .4mm; }
.outs h3 { font-size: 10.8pt; font-weight: 600; letter-spacing: -.01em; line-height: 1.3; }
.outs p { font-size: 9.2pt; line-height: 1.45; color: var(--ink-3); margin-top: .6mm; }

/* Tables: always wrap in <div class="tw"> */
.tw { width: 100%; flex: none; }
table.qt { width: 100%; border-collapse: collapse; font-size: 9.3pt; line-height: 1.42; background: #fff; border: .35mm solid var(--ink); }
.sec + .tw table.qt, .sec.light + .tw table.qt { border-top: 0; }
table.qt th { text-align: left; font-family: var(--mono); font-weight: 500; font-size: 7.3pt; letter-spacing: .09em; text-transform: uppercase; color: var(--muted); padding: 1.8mm 2.8mm 1.5mm; border-bottom: .35mm solid var(--ink); background: var(--ivory-2); white-space: nowrap; }
table.qt td { padding: 1.45mm 2.8mm; border-bottom: 1px solid var(--line); vertical-align: top; }
table.qt tr:last-child td { border-bottom: 0; }
table.qt td.n { font-family: var(--mono); color: var(--muted); width: 9mm; }
table.qt td.p { font-weight: 600; }
table.qt th.amt, table.qt td.amt { text-align: right; white-space: nowrap; }
table.qt td.amt { font-weight: 600; font-variant-numeric: tabular-nums; }
table.qt td.inc { text-align: right; white-space: nowrap; font-family: var(--mono); font-size: 7.6pt; letter-spacing: .08em; text-transform: uppercase; color: var(--muted); }
table.qt tr.tot td { background: var(--sun); font-weight: 700; border-top: .35mm solid var(--ink); border-bottom: .35mm solid var(--ink); }
table.qt tr.tot td.amt { font-size: 12pt; }
table.qt tr.ex td { background: var(--ivory); }
table.qt tr.sub td { background: var(--ivory); font-weight: 600; }

/* Strikethrough for a standalone (higher) price shown beside the offered price */
s.was { font-weight: 400; color: var(--muted); text-decoration-thickness: .3mm; margin-right: 1.6mm; }

/* Two pricing options side by side; .opt.b is the recommended one */
.opts { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm; align-items: stretch; }
.opt { border: .35mm solid var(--ink); background: #fff; display: flex; flex-direction: column; }
.opt.b { border-width: .6mm; box-shadow: 1.4mm 1.4mm 0 var(--ink); }
.opt .oh { display: flex; justify-content: space-between; align-items: center; padding: 2.2mm 3.4mm 2mm; border-bottom: .35mm solid var(--ink); background: var(--ivory-2); }
.opt.b .oh { background: var(--ink); color: var(--ivory); }
.opt .ok { font-weight: 600; font-size: 9.5pt; letter-spacing: .06em; text-transform: uppercase; }
.opt .tag { font-family: var(--mono); font-size: 7pt; letter-spacing: .1em; text-transform: uppercase; background: var(--sun); color: var(--ink); padding: .7mm 1.6mm .5mm; }
table.ol { width: 100%; border-collapse: collapse; font-size: 9pt; line-height: 1.4; margin-top: 1.4mm; }
table.ol td { padding: 1.4mm 3.4mm; vertical-align: top; }
table.ol td.a { text-align: right; font-weight: 600; white-space: nowrap; font-variant-numeric: tabular-nums; }
ul.ob { list-style: none; padding: .6mm 3.4mm 0; font-size: 9pt; line-height: 1.4; }
ul.ob li { position: relative; padding-left: 4.4mm; }
ul.ob li + li { margin-top: .7mm; }
ul.ob li::before { content: ""; position: absolute; left: 0; top: .45em; width: 1.8mm; height: 1.8mm; background: var(--sun); box-shadow: 0 0 0 .25mm var(--ink); }
.opt .otot { margin: auto 3.4mm 0; padding-top: 2.2mm; border-top: 1px solid var(--line-strong); display: flex; justify-content: space-between; align-items: baseline; font-size: 9pt; color: var(--muted); }
.opt .otot b { font-size: 17pt; font-weight: 700; letter-spacing: -.02em; color: var(--ink); }
.opt .otot .pr { display: flex; align-items: baseline; }
.opt .otot s.was { font-size: 11pt; margin-right: 2.4mm; }
.opt .omon { margin: .6mm 3.4mm 0; font-size: 9pt; font-weight: 600; text-align: right; }
.opt .onote { margin-top: 1.6mm; padding: 1.6mm 3.4mm; font-size: 8.3pt; line-height: 1.35; color: var(--ink-3); background: var(--ivory); border-top: 1px solid var(--line); }
.opt.b .onote { background: var(--sun-soft); }
.quiet { font-size: 9pt; line-height: 1.45; color: var(--ink-3); }

/* Three-column detail block (e.g. what the recommended option adds) */
.recx { border: .35mm solid var(--ink); border-top: 0; background: #fff; display: grid; grid-template-columns: 1fr 1fr 1fr; }
.recx > div { padding: 2.4mm 3.2mm 2.6mm; }
.recx > div + div { border-left: 1px solid var(--line-strong); }
.recx .ch { font-family: var(--mono); font-size: 7pt; letter-spacing: .1em; text-transform: uppercase; display: inline-block; padding: .7mm 1.6mm .5mm; box-shadow: 0 0 0 .3mm var(--ink); margin-bottom: 2mm; }
.recx dt { font-weight: 600; font-size: 9.2pt; line-height: 1.3; margin-top: 1.6mm; display: flex; align-items: center; gap: 1.6mm; }
.recx dt::before { content: ""; width: 1.8mm; height: 1.8mm; background: var(--ink); flex: none; }
.recx dl > dt:first-child { margin-top: 0; }
.recx dd { font-size: 8.2pt; line-height: 1.38; color: var(--ink-3); padding-left: 3.4mm; margin-top: .3mm; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

/* Scope notes & terms: numbered, two columns */
ol.terms { padding-left: 5mm; font-size: 8.3pt; line-height: 1.36; color: var(--ink-2); columns: 2; column-gap: 7mm; }
ol.terms li { break-inside: avoid; margin-bottom: .8mm; }
ol.terms li::marker { font-family: var(--mono); font-size: 7.5pt; color: var(--muted); }
ol.terms b { font-weight: 600; color: var(--ink); }
</style>
</head>
<body>

<!-- ======================================================= PAGE 1: letter, outcomes, deliverables -->
<section class="page">
  <div class="lh">
    <div class="band"></div>
    <div class="in">
      <div><svg class="logo" xmlns="http://www.w3.org/2000/svg" aria-label="NeedHelpBuilding" viewBox="0 88 842 343"><path fill="currentColor" d="M56 428L108 428L108 426L108 424L108 335L108 246L109 246L110 245L131 273L152 301L165 319L179 338L189 350L198 363L223 395L248 428L303 428L359 428L359 423L359 418L326 371L293 324L267 286L240 249L200 192L159 136L143 114L127 92L65 91L3 91L3 259L3 428L56 428ZM671 428L744 428L754 427L764 425L774 422L784 419L790 415L796 412L802 408L808 403L814 398L819 393L824 386L828 379L830 374L833 368L835 362L836 356L837 347L838 339L837 330L836 321L834 313L831 306L826 297L822 288L813 280L804 271L797 267L790 263L782 260L774 257L774 257L774 256L781 252L789 248L796 242L804 236L809 229L815 222L818 215L821 209L823 201L825 194L825 186L826 179L825 170L824 161L821 153L819 146L816 140L813 134L808 128L802 121L798 117L792 112L788 109L784 106L776 102L768 98L759 96L751 93L744 92L736 91L666 91L597 91L597 127L597 164L649 164L700 165L705 166L709 168L714 172L719 175L722 181L725 187L725 194L725 200L723 206L721 211L715 216L710 221L704 223L698 225L647 225L597 225L597 261L598 296L655 297L712 298L716 299L718 300L724 304L729 307L732 312L736 317L738 321L739 324L739 332L739 340L737 344L734 350L730 353L726 357L720 360L714 362L656 363L597 363L597 396L597 428L671 428Z"/><path fill="#ffd000" d="M528 428L588 428L589 259L589 91L529 91L468 91L468 153L468 215L467 215L466 216L418 215L370 215L364 215L359 215L359 153L359 91L301 91L243 91L243 172L243 253L278 302L312 352L335 384L358 418L359 357L359 297L414 297L468 297L468 363L468 428L528 428Z"/></svg><div class="name">NeedHelpBuilding</div></div>
      <div class="doc"><b>Proposal &amp; Quotation</b><br>Date: 4 December 2026</div>
    </div>
    <div class="rule"></div>
  </div>

  <div class="page-inner first">
    <div class="title">Website &amp; WhatsApp Booking</div>
    <div class="title-sub">Prepared for Santosh Diagnostics</div>

    <div class="meta mt-4">
      <div><span class="k">To</span>The Owner / Administrator<br>Santosh Diagnostics</div>
      <div><span class="k">From</span>NeedHelpBuilding (NHB)<br>hello@needhelpbuilding.com</div>
    </div>

    <div class="letter mt-4">
      <p class="subject">Subject: Website and WhatsApp booking system</p>
      <p>Dear Sir/Madam,</p>
      <p>We propose a new website for Santosh Diagnostics with a WhatsApp booking system, so patients can find your tests online and book a test or home collection on WhatsApp. SEO, AEO and GEO are set up and tested before handover. The quotation follows on page 2.</p>
    </div>

    <div class="sec mt-4"><span class="t"><span class="n">01</span>Outcomes</span><span class="s">What you get</span></div>
    <div class="outs">
      <div><span class="i">1</span><div><h3>Found when patients search</h3><p>Your centre and tests appear in Google searches and AI answers for diagnostics nearby.</p></div></div>
      <div><span class="i">2</span><div><h3>Bookings on WhatsApp</h3><p>Patients choose a test, date and home collection or visit; the request arrives on your WhatsApp.</p></div></div>
      <div><span class="i">3</span><div><h3>Tests and packages, clearly listed</h3><p>Patients see tests, packages and preparation online, with fewer repeat phone calls.</p></div></div>
      <div><span class="i">4</span><div><h3>A credible first impression</h3><p>Timings, location and contact details, consistent and easy to find on any phone.</p></div></div>
    </div>

    <div class="sec mt-4"><span class="t"><span class="n">02</span>Deliverables</span><span class="s">Included in ₹25,000</span></div>
    <div class="tw"><table class="qt">
      <tr><th>S. No.</th><th style="width:48mm">Deliverable</th><th>Details</th></tr>
      <tr><td class="n">1</td><td class="p">Sitemap &amp; design</td><td>Page structure and design, approved by you before the build starts</td></tr>
      <tr><td class="n">2</td><td class="p">Website pages</td><td>Home, About, Tests &amp; packages, Home collection, Contact &amp; location</td></tr>
      <tr><td class="n">3</td><td class="p">WhatsApp booking</td><td>Booking form (name, test, preferred date and time, home collection or visit) that sends a ready-filled request to your WhatsApp number</td></tr>
      <tr><td class="n">4</td><td class="p">WhatsApp buttons</td><td>Book and chat buttons on every page</td></tr>
      <tr><td class="n">5</td><td class="p">SEO</td><td>Titles, descriptions and headings; sitemap.xml; Google Search Console setup</td></tr>
      <tr><td class="n">6</td><td class="p">AEO &amp; GEO</td><td>FAQs, structured data and AI-crawler access, so search answers and AI assistants can read your centre's details</td></tr>
      <tr><td class="n">7</td><td class="p">Testing</td><td>SEO, AEO and GEO tested before handover; test report shared (see 04)</td></tr>
      <tr><td class="n">8</td><td class="p">Launch &amp; handover</td><td>Go-live on your domain, staff walkthrough and access handed over</td></tr>
    </table></div>
  </div>

  <div class="foot"><span><b>NeedHelpBuilding</b> · needhelpbuilding.com · hello@needhelpbuilding.com · +91 92190 61093</span><span class="pg">01 / 02</span></div>
</section>

<!-- ======================================================= PAGE 2: quotation, details, terms -->
<section class="page">
  <div class="lh slim">
    <div class="band"></div>
    <div class="in">
      <svg class="logo" xmlns="http://www.w3.org/2000/svg" aria-label="NeedHelpBuilding" viewBox="0 88 842 343"><path fill="currentColor" d="M56 428L108 428L108 426L108 424L108 335L108 246L109 246L110 245L131 273L152 301L165 319L179 338L189 350L198 363L223 395L248 428L303 428L359 428L359 423L359 418L326 371L293 324L267 286L240 249L200 192L159 136L143 114L127 92L65 91L3 91L3 259L3 428L56 428ZM671 428L744 428L754 427L764 425L774 422L784 419L790 415L796 412L802 408L808 403L814 398L819 393L824 386L828 379L830 374L833 368L835 362L836 356L837 347L838 339L837 330L836 321L834 313L831 306L826 297L822 288L813 280L804 271L797 267L790 263L782 260L774 257L774 257L774 256L781 252L789 248L796 242L804 236L809 229L815 222L818 215L821 209L823 201L825 194L825 186L826 179L825 170L824 161L821 153L819 146L816 140L813 134L808 128L802 121L798 117L792 112L788 109L784 106L776 102L768 98L759 96L751 93L744 92L736 91L666 91L597 91L597 127L597 164L649 164L700 165L705 166L709 168L714 172L719 175L722 181L725 187L725 194L725 200L723 206L721 211L715 216L710 221L704 223L698 225L647 225L597 225L597 261L598 296L655 297L712 298L716 299L718 300L724 304L729 307L732 312L736 317L738 321L739 324L739 332L739 340L737 344L734 350L730 353L726 357L720 360L714 362L656 363L597 363L597 396L597 428L671 428Z"/><path fill="#ffd000" d="M528 428L588 428L589 259L589 91L529 91L468 91L468 153L468 215L467 215L466 216L418 215L370 215L364 215L359 215L359 153L359 91L301 91L243 91L243 172L243 253L278 302L312 352L335 384L358 418L359 357L359 297L414 297L468 297L468 363L468 428L528 428Z"/></svg>
      <div class="doc"><b>Proposal &amp; Quotation</b> · Santosh Diagnostics</div>
    </div>
    <div class="rule"></div>
  </div>

  <div class="page-inner next">
    <div class="sec"><span class="t"><span class="n">03</span>Quotation</span><span class="s">Amounts in ₹ · exclusive of GST</span></div>
    <div class="tw"><table class="qt">
      <tr><th>S. No.</th><th>Item</th><th class="amt">Amount</th></tr>
      <tr><td class="n">1</td><td><b>Website</b>: sitemap, design and five pages, mobile-first</td><td class="inc">Included</td></tr>
      <tr><td class="n">2</td><td><b>WhatsApp booking system</b>: booking form and WhatsApp buttons</td><td class="inc">Included</td></tr>
      <tr><td class="n">3</td><td><b>SEO, AEO and GEO</b>: set up and tested before handover</td><td class="inc">Included</td></tr>
      <tr class="tot"><td></td><td>Total, one-time</td><td class="amt">₹25,000</td></tr>
      <tr class="ex"><td class="n">4</td><td><b>Domain</b>: registered in Santosh Diagnostics' name, renewed yearly</td><td class="inc">Extra · at actuals</td></tr>
      <tr class="ex"><td class="n">5</td><td><b>Hosting</b>: billed yearly by the hosting provider</td><td class="inc">Extra · at actuals</td></tr>
    </table></div>
    <p class="quiet mt-2">Domain and hosting costs are shared with you for approval before purchase.</p>

    <div class="sec light mt-4"><span class="t"><span class="n">04</span>SEO, AEO &amp; GEO · Done and tested</span><span class="s">Report shared at handover</span></div>
    <div class="tw"><table class="qt">
      <tr><th style="width:30mm">Area</th><th>What we do</th><th>How it is tested</th></tr>
      <tr><td class="p">SEO</td><td>Titles, descriptions and headings for each test and area; sitemap.xml</td><td>All pages indexed in Google Search Console</td></tr>
      <tr><td class="p">AEO</td><td>FAQs on fasting, report times and home collection, with FAQ markup</td><td>Passes Google's Rich Results Test</td></tr>
      <tr><td class="p">GEO</td><td>Clear facts on tests, timings and location; structured data; AI crawlers allowed in robots.txt</td><td>Sample questions checked in ChatGPT, Gemini and Perplexity</td></tr>
      <tr><td class="p">Local details</td><td>Same name, address and phone across the site; map and directions</td><td>Matched against your Google listing</td></tr>
      <tr><td class="p">Speed &amp; mobile</td><td>Mobile-first layout, fast loading, HTTPS</td><td>Google PageSpeed Insights</td></tr>
    </table></div>

    <div class="sec light mt-4"><span class="t"><span class="n">05</span>Scope notes &amp; terms</span></div>
    <ol class="terms mt-3">
      <li>All amounts are in Indian rupees and <b>exclusive of GST</b>.</li>
      <li><b>Domain and hosting are not included</b> in ₹25,000. They are bought in Santosh Diagnostics' name and billed at actuals, with yearly renewals.</li>
      <li>The website covers the five pages listed in 02. Additional pages or features are quoted separately.</li>
      <li>Changes after design approval are quoted separately.</li>
      <li>Santosh Diagnostics provides the test list and prices, logo, photos, timings, address and WhatsApp number, and is responsible for the accuracy of test, price and report-time details.</li>
      <li>Bookings arrive as WhatsApp messages and are confirmed by your staff. Automated replies, reminders and online payments are not included.</li>
      <li>Search rankings and AI citations depend on Google and AI platforms and are not guaranteed. Testing confirms the setup is correct.</li>
      <li>Not included: Google Business Profile management, social media management and advertising.</li>
      <li>Patient details shared through bookings remain with Santosh Diagnostics.</li>
      <li>The website and its access are handed over on full payment.</li>
      <li>Work begins once this scope is confirmed in writing.</li>
    </ol>
  </div>

  <div class="foot"><span><b>NeedHelpBuilding</b> · needhelpbuilding.com · hello@needhelpbuilding.com · +91 92190 61093</span><span class="pg">02 / 02</span></div>
</section>

</body>
</html>
```

---

## 8. Components (copy these into the `docs/` copy)

All page content goes inside `<div class="page-inner first">` (page 1) or `<div class="page-inner next">` (page 2). Vertical gaps use `mt-2`…`mt-6` (2–6 mm). A section is always a bar followed directly by its body. Every table is wrapped in `<div class="tw">`.

### 8.1 Section bars

```html
<!-- Black bar: page-1 sections and the main pricing section -->
<div class="sec mt-4"><span class="t"><span class="n">01</span>Outcomes</span><span class="s">What you get</span></div>
<!-- Light bar: supporting sections on page 2 -->
<div class="sec light mt-4"><span class="t"><span class="n">05</span>Scope notes &amp; terms</span></div>
```

The right-hand `<span class="s">` is optional, max ~35 characters (e.g. "Included in ₹25,000", "Amounts in ₹ · exclusive of GST", "Report shared at handover").

### 8.2 Outcomes (always four)

```html
<div class="outs">
  <div><span class="i">1</span><div><h3>Heading, 2–6 words</h3><p>One sentence, about 15 words.</p></div></div>
  <div><span class="i">2</span><div><h3>…</h3><p>…</p></div></div>
  <div><span class="i">3</span><div><h3>…</h3><p>…</p></div></div>
  <div><span class="i">4</span><div><h3>…</h3><p>…</p></div></div>
</div>
```

### 8.3 Deliverables table

```html
<div class="tw"><table class="qt">
  <tr><th>S. No.</th><th style="width:48mm">Deliverable</th><th>Details</th></tr>
  <tr><td class="n">1</td><td class="p">Deliverable name</td><td>What exactly is delivered</td></tr>
</table></div>
```

### 8.4 Single-price quotation table

Row classes: none = included line; `tot` = yellow total row; `ex` = ivory row for extras; `sub` = ivory bold sub-heading row. Amount cells: `class="amt"` for numbers, `class="inc"` for words ("Included", "Extra · at actuals", "Per month").

```html
<div class="sec"><span class="t"><span class="n">03</span>Quotation</span><span class="s">Amounts in ₹ · exclusive of GST</span></div>
<div class="tw"><table class="qt">
  <tr><th>S. No.</th><th>Item</th><th class="amt">Amount</th></tr>
  <tr><td class="n">1</td><td><b>Item</b>: short description</td><td class="amt">10,000</td></tr>
  <tr><td class="n">2</td><td><b>Item</b>: short description</td><td class="inc">Included</td></tr>
  <tr class="tot"><td></td><td>Total, one-time</td><td class="amt">₹25,000</td></tr>
  <tr class="ex"><td class="n">3</td><td><b>Monthly plan</b>: ₹1,000 fixed + ₹2 per message</td><td class="inc">Per month</td></tr>
  <tr class="ex"><td class="n">4</td><td><b>Domain</b>: registered in the client's name</td><td class="inc">Extra · at actuals</td></tr>
</table></div>
<p class="quiet mt-2">One plain sentence of context, if needed.</p>
```

### 8.5 Two pricing options (A standard, B recommended)

Use instead of 8.4 when there is a standard scope and a recommended bigger bundle. Keep both cards' totals at the same height: give both cards the same number of short lines; Option A's note is just "The scope we discussed."

```html
<div class="sec"><span class="t"><span class="n">03</span>Pricing · Two options</span><span class="s">Amounts in ₹ · exclusive of GST</span></div>
<div class="opts mt-3">
  <div class="opt">
    <div class="oh"><span class="ok">Option A · Standard</span></div>
    <table class="ol">
      <tr><td>WhatsApp setup and onboarding (SocialGenie)</td><td class="a">10,000</td></tr>
      <tr><td>Clinic dashboard: wireframes, sitemap, build and API integration</td><td class="a">20,000</td></tr>
    </table>
    <div class="otot"><span>One-time</span><b>₹30,000</b></div>
    <div class="omon">Monthly: ₹1,000 + ₹2 per message</div>
    <div class="onote">The scope we discussed.</div>
  </div>
  <div class="opt b">
    <div class="oh"><span class="ok">Option B · Complete</span><span class="tag">Recommended</span></div>
    <table class="ol">
      <tr><td>Option A: WhatsApp setup and clinic dashboard</td><td class="a">30,000</td></tr>
      <tr><td>Website and Google work, bundled rate</td><td class="a"><s class="was">50,000</s>25,000</td></tr>
    </table>
    <ul class="ob">
      <li>Website, Google profile and consistent branding</li>
      <li>SEO, GEO, AEO and Search Console (see 04)</li>
      <li>Unlimited revisions for the first year</li>
    </ul>
    <div class="otot"><span>One-time</span><span class="pr"><s class="was">₹80,000</s><b>₹55,000</b></span></div>
    <div class="omon">Monthly: ₹1,000 + ₹2 per message</div>
    <div class="onote">Bundled rate applies when taken together with Option A.</div>
  </div>
</div>
<p class="quiet mt-3">Both options share the same monthly plan (e.g. 500 messages = ₹2,000 a month).</p>
```

### 8.6 Three-column detail block ("What Option B adds")

Each `dd` must fit on one line (it is cut with "…" otherwise): keep it under ~38 characters.

```html
<div class="sec light mt-5"><span class="t"><span class="n">04</span>What Option B adds</span><span class="s">Website · Google · Brand</span></div>
<div class="recx">
  <div><div class="ch">A · Search visibility</div><dl>
    <dt>SEO</dt><dd>Rank for "clinic near me" searches.</dd>
    <dt>GEO</dt><dd>Cited in ChatGPT and Gemini answers.</dd>
    <dt>AEO</dt><dd>Answers shown directly in search.</dd>
    <dt>Robots &amp; crawlers</dt><dd>Open to Google and AI crawlers.</dd>
  </dl></div>
  <div><div class="ch">B · Google presence</div><dl>
    <dt>Google Business Profile</dt><dd>Services, timings, photos optimised.</dd>
    <dt>Search Console</dt><dd>Indexing and search performance.</dd>
    <dt>Structured data</dt><dd>Doctors and services marked up.</dd>
    <dt>Consistent details</dt><dd>Same name, address, phone.</dd>
  </dl></div>
  <div><div class="ch">C · Brand &amp; funnel</div><dl>
    <dt>Consistent branding</dt><dd>One theme on every platform.</dd>
    <dt>Funnel to dashboard</dt><dd>Web and Google enquiries tracked.</dd>
    <dt>Unlimited revisions</dt><dd>First year, on everything delivered.</dd>
  </dl></div>
</div>
```

### 8.7 Struck-through standalone price

Put the higher standalone price first in `<s class="was">`, then the offered price. Works in table cells and in option totals:

```html
<td class="a"><s class="was">50,000</s>25,000</td>
<span class="pr"><s class="was">₹80,000</s><b>₹55,000</b></span>
```

The struck total = sum of the standalone prices of everything in the bundle.

### 8.8 Terms

```html
<div class="sec light mt-4"><span class="t"><span class="n">05</span>Scope notes &amp; terms</span></div>
<ol class="terms mt-3">
  <li>All amounts are in Indian rupees and <b>exclusive of GST</b>.</li>
  <li>…</li>
</ol>
```

### 8.9 Letterheads and footer

Page 1 uses the full letterhead (`<div class="lh">`, logo + "NeedHelpBuilding" + "Proposal & Quotation / Date: …") and `page-inner first`. Page 2 uses `<div class="lh slim">` (logo + "Proposal & Quotation · <Client or document title>") and `page-inner next`. Both pages end with the `.foot` line; update `01 / 02`, `02 / 02`. Copy these blocks from the template unchanged except the date and the page-2 label.

---

## 9. Fitting content and fixing problems

Usable height: page 1 ≈ 237 mm, page 2 ≈ 245 mm. Rough heights: section bar 7.5 mm; outcomes grid 32–38 mm; one-line table row 6.5 mm, two-line row 10.5 mm; table header 7 mm; option cards 60–70 mm; terms ≈ 4.2 mm per line in each column.

**"content too tall by N px"** (3.78 px = 1 mm). Fix in this order, rebuilding after each:
1. Shorten wording that wraps to an extra line (table details, outcome sentences, terms). Merge two related terms.
2. Reduce gaps: `mt-5` → `mt-4` → `mt-3` between sections.
3. Drop a non-essential row or section (e.g. a process strip), never a scope term that protects us.
4. Last resort: lower `ol.terms` font-size to 8pt or `table.qt` to 9pt. Do not shrink below these.

**"crosses the page edge" / "too wide"**: a long unbreakable string or `white-space: nowrap` cell; shorten it or allow wrapping.

**"FONT PROBLEM"**: run `npm install` in the project root; make sure the HTML file is in `docs/` or `templates/` (one level down) so `../node_modules/geist/...` resolves.

**`Executable doesn't exist` / browser not found**: run `npx playwright install chromium`, or set `CHROMIUM_PATH` to an installed Chrome/Chromium.

**Visual issues the checker cannot see** (check the PNGs): option totals not aligned (equalise line counts in the two cards); a heading breaking into a single orphan word (reword); large empty area at the bottom of page 2 (add a relevant term or detail row); yellow on yellow (never put yellow bullets inside a yellow element).
