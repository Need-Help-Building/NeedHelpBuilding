"""Generate the Master Index partial (src/00/00-all.html) from the module content files and built PDFs."""
import importlib.util, pathlib, sys
from pypdf import PdfReader
import gen

ROOT = pathlib.Path(__file__).parent
sys.modules["gen"] = gen

FILES = {"01": "NHB-01-Digital-World.pdf", "02": "NHB-02-Digital-Marketing.pdf", "03": "NHB-03-Branding-Design.pdf",
         "04": "NHB-04-Software-Applications.pdf", "05": "NHB-05-AI-Automation.pdf", "06": "NHB-06-Website-Planning.pdf",
         "07": "NHB-07-Infrastructure.pdf", "08": "NHB-08-Testing-QA.pdf", "09": "NHB-09-NHB-Services.pdf", "10": "NHB-10-Customer-Requirements.pdf"}

MODS = {"01": dict(title="Understanding the Digital World", desc="Technology, the internet, websites, domains, hosting, browsers, search engines, mobile-friendly sites, and website vs web app vs mobile app.",
                   topics=["Technology", "The internet", "Website", "Webpage", "Homepage", "Domain", "Hosting", "Browser", "Search engine", "From search to screen", "Mobile-friendly website", "Website vs web app vs mobile app", "Why businesses need websites", "Benefits of being online", "Talking to business owners"],
                   objectives=["Explain technology and the internet simply", "Tell a website, webpage and homepage apart", "Explain domains, hosting, browsers and search engines", "Explain why websites must work on phones", "Choose between a website, web app and mobile app", "Explain why a business needs a website"])}
DESC = {
    "02": "How businesses get found online: SEO, Google ranking, keywords, traffic, leads, conversion, ads, social media, analytics, Google Business Profile, local SEO and GEO.",
    "03": "Branding, brand identity, logos, colours, typography, brand kits and guidelines, print and social designs, packaging — with a complete example brand kit.",
    "04": "Software, apps, web and mobile apps, databases, dashboards, admin panels, CRM, ERP, e-commerce, SaaS and custom software — using a hospital, restaurant and shop.",
    "05": "AI, generative AI, chatbots, AI agents, automation, workflows, integration, WhatsApp and support automation, and traditional vs AI automation.",
    "06": "Website planning: content, sitemaps (restaurant, hospital, corporate), visual vs XML sitemaps, headers, footers, navigation, landing pages, CTAs, forms, wireframes, responsive design.",
    "07": "Servers, cloud, databases, security, SSL, HTTPS, backups, deployment, APIs and maintenance — with a diagram of how a website works end to end.",
    "08": "Software testing, bugs, QA, compatibility, performance, beta, security and penetration testing — plus a pre-delivery website checklist.",
    "09": "Who NHB is, how NHB works, services vs deliverables, all twelve NHB services, and NHB's own products.",
    "10": "Finding the real problem, requirements, choosing website/software/automation, digital basics, explaining NHB simply — with 23 customer scenarios.",
}
for mid in DESC:
    spec = importlib.util.spec_from_file_location(f"m{mid}", ROOT / "content" / f"m{mid}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    title = m.M["cover_title"].replace("<br>", " ").replace('<span class="pixel-mark">', "").replace("</span>", "")
    tops = [t["toc"] for ch in m.M["chapters"] for t in ch["topics"] if t.get("toc")]
    MODS[mid] = dict(title=title, desc=DESC[mid], objectives=m.M["objectives"], topics=tops)
for mid, f in FILES.items():
    MODS[mid]["pages"] = len(PdfReader(ROOT / f).pages)
    MODS[mid]["file"] = f

def sec(ch, inner, cls="page"):
    return f'<section class="{cls}" data-chapter="{ch}"><div class="page-inner">{inner}</div></section>'

pages = []
pages.append(f'''<section class="page bare grid-paper cover" data-chapter="Cover">
<style>
.cover .top {{ position:absolute; top:16mm; left:20mm; right:20mm; display:flex; justify-content:space-between; align-items:center; }}
.cover .top img {{ height:9mm; }} .cover .mod {{ position:absolute; top:58mm; left:20mm; right:20mm; }}
.cover h1 {{ font-family:var(--pixel-font); font-weight:700; font-size:46pt; line-height:1.12; margin-top:10mm; }}
.cover .sub {{ font-size:16pt; line-height:1.45; color:var(--ink-3); margin-top:8mm; max-width:140mm; }}
.cover .scene {{ position:absolute; left:0; right:0; bottom:34mm; height:70mm; }}
.cover .meta {{ position:absolute; left:20mm; right:20mm; bottom:12mm; display:grid; grid-template-columns:repeat(3,1fr); gap:6mm; border-top:1.5px solid var(--ink); padding-top:3.5mm; }}
.cover .meta div {{ font-size:10.5pt; line-height:1.4; }}
</style>
<div class="top"><img src="logo-ink.png" alt="NeedHelpBuilding"><span class="eyebrow" style="color:var(--ink)">Digital Awareness Handbook Series</span></div>
<div class="mod"><div class="eyebrow" style="color:var(--ink); display:flex; gap:3mm; align-items:center;"><span class="num-chip">Master index</span> <span>10 modules</span></div>
<h1>Digital Awareness<br><span class="pixel-mark">Handbook Series</span></h1>
<p class="sub">Ten simple handbooks that teach NHB Management Interns the digital world — and how NHB helps businesses in it.</p></div>
<div class="scene">{gen.DEFAULT_SCENE}<div style="position:absolute; left:0; right:0; bottom:0; height:.6mm; background:var(--ink);"></div></div>
<div class="meta"><div><div class="eyebrow">Written for</div>NHB Management Interns</div><div><div class="eyebrow">Level</div>Beginner — no technical knowledge needed</div><div><div class="eyebrow">Edition</div>1.0 · 2026 · Internal training</div></div>
</section>''')

total = sum(m["pages"] for m in MODS.values())
pages.append(sec("About the series", f'''<div class="eyebrow">About the series</div>
<h1 class="h-chapter mt-3">Ten modules. <span class="pixel-mark">One</span> foundation.</h1>
<p class="lede mt-5">This series teaches the digital world in simple words — so you can understand business owners, explain technology clearly, and know where NHB can help.</p>
<div class="row mt-6"><div class="stack">
<p>You do <strong>not</strong> need any technical background. Each module is about 20–25 pages, takes around 40 minutes, and ends with a short quiz.</p>
<p>Every topic is explained with the same six questions, so once you've read one module, the others are easy to follow.</p></div>
<div class="aside"><div class="note"><span class="k">In total</span>10 modules · {total} pages</div><div class="note tip"><span class="k">Tip</span>Keep Module 10 open before every client conversation.</div></div></div>
<div class="rule mt-8"></div>
<h2 class="h-sub mt-6">The six questions every topic answers</h2>
<div class="cols-3 mt-4" style="gap:4mm 5mm;">{"".join(f'<div class="q" style="margin-top:0"><div class="qn">{i+1:02d}</div><div><div class="ql" style="margin-top:2mm">{l}</div></div></div>' for i, l in enumerate(["What is it?", "Why does it exist?", "How does it work?", "How does it help?", "Real-world example", "What does NHB offer?"]))}</div>
<div class="spacer"></div>
<div class="cols-3 mt-6" style="align-items:stretch;">
<div class="note"><span class="k">New word</span>New words are explained in the margin.</div>
<div class="card example" style="padding:4mm"><span class="card-label">Example</span><p class="small">The idea in a real business.</p></div>
<div class="nhb-card" style="padding:4mm"><div class="head"><span class="t">What NHB offers</span></div><p class="small">Final work always depends on each project's scope.</p></div></div>'''))

flow = gen.boxes([("01", "Digital World", "start here", "y"), ("02–05", "Marketing, brand, software, AI", "", "p"), ("06–08", "Planning, infra, testing", "", "m"), ("09–10", "NHB and customers", "put it to work", "l")], flow=True)
rows = "".join(f'<tr><td>{mid}</td><td>{m["title"]}</td><td>{m["pages"]}</td><td><span class="pg" data-ref="m{mid}"></span></td></tr>' for mid, m in MODS.items())
pages.append(sec("Reading order", f'''<div class="eyebrow">Recommended reading order</div>
<h1 class="h-section mt-2">Where to start</h1>
<p class="mt-3">Read the modules in number order. Each one builds on the ones before it.</p>
<div class="figure mt-5"><div class="fig-body" style="padding:4mm">{flow}</div><div class="fig-cap"><span class="n">Path</span>Foundations first, then skills, then putting it to work.</div></div>
<div class="cols-2 mt-6" style="align-items:stretch;">
<div class="card"><div class="eyebrow mb-2" style="color:var(--ink)">Full path · all interns</div><p class="small">01 → 02 → 03 → 04 → 05 → 06 → 07 → 08 → 09 → 10</p></div>
<div class="card" style="background:var(--sun-soft)"><div class="eyebrow mb-2" style="color:var(--ink)">Fast track · first week</div><p class="small">If you will meet clients soon, read <strong>01</strong>, then <strong>09</strong> and <strong>10</strong>. Come back for the rest.</p></div></div>
<h3 class="h-sub mt-6">All modules</h3>
<table class="tbl mt-3"><tr><th style="width:12%">No.</th><th>Module</th><th style="width:14%">Pages</th><th style="width:16%">In this index</th></tr>{rows}</table>'''))

ids = list(MODS)
for i in range(0, 10, 2):
    blocks = ""
    for mid in ids[i:i + 2]:
        m = MODS[mid]
        obj = "".join(f'<li style="margin:0">{o}</li>' for o in m["objectives"])
        blocks += f'''<div id="m{mid}" class="card" style="padding:4mm 5mm; margin-bottom:5mm;">
<div style="display:flex; align-items:center; gap:3mm;"><span class="num-chip">Module {mid}</span><span class="eyebrow">{m["pages"]} pages · {m["file"]}</span></div>
<h2 class="h-sub mt-2" style="font-size:17pt">{m["title"]}</h2>
<p class="small mt-2">{m["desc"]}</p>
<div class="eyebrow mt-4 mb-2">Topics</div>
<div>{"".join(f'<span style="display:inline-block; border:.3mm solid var(--ink); background:var(--ivory); padding:.4mm 1.6mm; margin:0 1.2mm 1.2mm 0; font-size:9pt;">{t}</span>' for t in m["topics"])}</div>
<div class="eyebrow mt-2 mb-2">Learning objectives</div>
<ul class="list small" style="display:grid; grid-template-columns:1fr 1fr; gap:1.8mm 6mm;">{obj}</ul></div>'''
    pages.append(sec("Modules", f'<div class="eyebrow mb-2">The modules · {ids[i]}–{ids[i+1]}</div>{blocks}'))

pages.append(gen.BACK.replace("Module {MID} of 10", "Master index"))
out = ROOT / "src" / "00"
out.mkdir(parents=True, exist_ok=True)
(out / "00-all.html").write_text("\n".join(pages), encoding="utf-8")
print(f"index: {len(pages)} pages, {total} module pages total")
