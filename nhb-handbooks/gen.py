"""Generate handbook HTML partials from a module content file (content/mXX.py).

Usage: python gen.py 02     -> writes src/02/*.html, then run `python build.py 02`.
Uses exactly the same components and classes as the hand-built Module 01.
"""
import importlib.util, pathlib, sys, textwrap

ROOT = pathlib.Path(__file__).parent
C = {"y": "#ffd000", "ys": "#fff3b8", "m": "#dce8f2", "l": "#ead9e4", "p": "#fbfaf6", "k": "#171717"}
SPRITES = ["dino", "saguaro", "dinoRun", "cactusPair", "sun", "cactus"]

# ------------------------------------------------------------------ svg helpers
def _lines(text, width_px, px_per_char):
    n = max(6, int(width_px / px_per_char))
    return textwrap.wrap(text, n, break_long_words=False) or [""]

def _t(x, y, s, cls="", anchor="start", style=""):
    a = f' text-anchor="{anchor}"' if anchor != "start" else ""
    st = f' style="{style}"' if style else ""
    c = f' class="{cls}"' if cls else ""
    return f'<text x="{x:.0f}" y="{y:.0f}"{a}{c}{st}>{s}</text>'

ARROW = '<defs><marker id="{id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#171717"/></marker></defs>'
_aid = [0]
def _arrow_id():
    _aid[0] += 1
    return f"a{_aid[0]}"

def boxes(items, flow=False, max_h=None):
    """items: (eyebrow, title, sub, colour-key). Horizontal row of boxes, optional arrows between."""
    n = len(items)
    gap = 34 if flow else 16
    w = (680 - gap * (n - 1)) / n
    tl = [_lines(it[1], w - 26, 8.6) for it in items]
    sl = [_lines(it[2], w - 26, 7.3) if it[2] else [] for it in items]
    h = 34 + max(len(a) for a in tl) * 20 + 8 + max(len(b) for b in sl) * 18 + 10
    out = []
    aid = _arrow_id()
    if flow:
        out.append(ARROW.format(id=aid))
    for i, it in enumerate(items):
        x = i * (w + gap)
        fill = C.get(it[3] if len(it) > 3 else "p", "#fbfaf6")
        out.append(f'<rect x="{x+1:.0f}" y="2" width="{w-2:.0f}" height="{h:.0f}" fill="{fill}" stroke="#171717" stroke-width="1.5"/>')
        out.append(_t(x + 13, 26, it[0], "arc" if flow else "mono", style="fill:#171717"))
        y = 52
        for ln in tl[i]:
            out.append(_t(x + 13, y, ln, "lbl")); y += 20
        y += 6
        for ln in sl[i]:
            out.append(_t(x + 13, y, ln, "sub", style="fill:#2c2b29")); y += 18
        if flow and i < n - 1:
            out.append(f'<line x1="{x+w+3:.0f}" y1="{h/2+2:.0f}" x2="{x+w+gap-5:.0f}" y2="{h/2+2:.0f}" stroke="#171717" stroke-width="1.6" marker-end="url(#{aid})"/>')
    st = f' style="max-height:{max_h}mm; margin:0 auto"' if max_h else ""
    return f'<svg viewBox="0 0 680 {h+4:.0f}"{st}>{"".join(out)}</svg>'

def tree(root, children, max_h=None, W=680):
    """Sitemap: root box on top, one column per child, child's sub-pages stacked below it."""
    n = len(children)
    gap = 10
    w = (W - gap * (n - 1)) / n
    out = []
    rw = min(240, W * 0.5)
    cx = W / 2
    out.append(f'<rect x="{cx-rw/2:.0f}" y="4" width="{rw:.0f}" height="44" fill="#ffd000" stroke="#171717" stroke-width="1.6"/>')
    out.append(_t(cx, 32, root, "lbl", "middle"))
    out.append('<g stroke="#171717" stroke-width="1.4" fill="none">')
    out.append(f'<line x1="{cx:.0f}" y1="48" x2="{cx:.0f}" y2="66"/>')
    xs = [i * (w + gap) + w / 2 for i in range(n)]
    out.append(f'<line x1="{xs[0]:.0f}" y1="66" x2="{xs[-1]:.0f}" y2="66"/>')
    for x in xs:
        out.append(f'<line x1="{x:.0f}" y1="66" x2="{x:.0f}" y2="80"/>')
    out.append('</g>')
    maxy = 0
    for i, (name, subs) in enumerate(children):
        x = i * (w + gap)
        nl = _lines(name, w - 10, 7.3)
        bh = 14 + 18 * len(nl)
        out.append(f'<rect x="{x:.0f}" y="80" width="{w:.0f}" height="{bh}" fill="#171717"/>')
        y = 98
        for ln in nl:
            out.append(_t(x + w / 2, y, ln, "", "middle", "font-size:12.5px; font-weight:600; fill:#f5f3ed")); y += 18
        y = 80 + bh + 10
        for s in subs:
            sl = _lines(s, w - 18, 6.2)
            sh = 10 + 16 * len(sl)
            out.append(f'<line x1="{x+5:.0f}" y1="{y-10}" x2="{x+5:.0f}" y2="{y+sh/2:.0f}" stroke="#cdc9bd" stroke-width="1.2"/>')
            out.append(f'<rect x="{x+10:.0f}" y="{y}" width="{w-10:.0f}" height="{sh}" fill="#fbfaf6" stroke="#171717" stroke-width="1"/>')
            yy = y + 16
            for ln in sl:
                out.append(_t(x + 15, yy, ln, "", "start", "font-size:11.5px")); yy += 15
            y += sh + 7
        maxy = max(maxy, y)
    st = f' style="max-height:{max_h}mm; margin:0 auto"' if max_h else ""
    return f'<svg viewBox="0 0 {W} {maxy+2:.0f}"{st}>{"".join(out)}</svg>'

def hub(center, sub, spokes, max_h=46):
    """Centre box with 4 or 6 spoke boxes."""
    pos4 = [(110, 30), (570, 30), (110, 180), (570, 180)]
    pos6 = [(110, 30), (570, 30), (90, 105), (590, 105), (110, 180), (570, 180)]
    pos = pos4 if len(spokes) <= 4 else pos6
    out = ['<g stroke="#171717" stroke-width="1.4">'] + [f'<line x1="340" y1="105" x2="{x}" y2="{y}"/>' for x, y in pos[: len(spokes)]] + ["</g>"]
    out.append('<rect x="250" y="72" width="180" height="66" fill="#ffd000" stroke="#171717" stroke-width="2"/>')
    out.append(_t(340, 102, center, "", "middle", "font-size:17px; font-weight:700"))
    out.append(_t(340, 123, sub, "sub", "middle", "fill:#2c2b29"))
    for (x, y), s in zip(pos, spokes):
        out.append(f'<rect x="{x-90}" y="{y-22}" width="180" height="44" fill="#fbfaf6" stroke="#171717" stroke-width="1.4"/>')
        out.append(_t(x, y + 5, s, "lbl", "middle"))
    return f'<svg viewBox="0 0 680 210" style="max-height:{max_h}mm; margin:0 auto">{"".join(out)}</svg>'

def table(headers, rows, widths=None, cls="mt-3"):
    ws = widths or [None] * len(headers)
    th = "".join(f'<th{f" style=\"width:{w}\"" if w else ""}>{h}</th>' for h, w in zip(headers, ws))
    tr = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="tbl {cls}"><tr>{th}</tr>{tr}</table>'

def checklist(items, cols=2):
    lis = "".join(f'<li style="margin:0">{i}</li>' for i in items)
    return f'<ul class="list small" style="display:grid; grid-template-columns:repeat({cols},1fr); gap:1.8mm 6mm;">{lis}</ul>'

# ------------------------------------------------------------------ page pieces
def q(n, label, body, first=False, extra_cls=""):
    if isinstance(body, list):
        body = '<ul class="list">' + "".join(f"<li>{b}</li>" for b in body) + "</ul>"
    elif body and not body.startswith("<"):
        body = f"<p>{body}</p>"
    st = ' style="margin-top:0"' if first else ""
    return f'<div class="q {extra_cls}"{st}><div class="qn">{n:02d}</div><div><div class="ql">{label}</div>{body}</div></div>'

def note(kind, term, text):
    k = {"new": ("", "New word"), "tip": (" tip", "Tip"), "rem": (" remember", "Remember")}[kind]
    return f'<div class="note{k[0]}"><span class="k">{k[1]}</span><b>{term}</b>{text}</div>'

def figure(svg, num, caption, mt="mt-4"):
    return f'<div class="figure {mt}"><div class="fig-body" style="padding:4mm">{svg}</div><div class="fig-cap"><span class="n">Fig {num}</span>{caption}</div></div>'

def cards(example, nhb):
    lab, txt = example
    return ('<div class="cols-2 mt-4" style="align-items:stretch;">'
            f'<div class="card example"><span class="card-label">05 · Example · {lab}</span><p class="small">{txt}</p></div>'
            f'<div class="nhb-card"><div class="head"><span class="t">06 · What NHB offers</span><img src="logo-light.png" alt="NHB"></div><p class="small">{nhb}</p></div>'
            "</div>")

def band(no, title, sprite):
    colors = "" if sprite == "sun" else ' data-colors=\'{"#":"#f5f3ed","w":"#171717"}\''
    return f'<div class="ch-band"><div><div class="k">Chapter {no}</div><div class="t">{title}</div></div><span data-sprite="{sprite}" data-scale=".8"{colors}></span></div>'

def section(chapter, inner, cls="page"):
    return f'<section class="{cls}" data-chapter="{chapter}">\n  <div class="page-inner">\n{inner}\n  </div>\n</section>\n'

# ------------------------------------------------------------------ module render
def render(M):
    mid = M["id"]
    pages = []
    labels = M.get("labels", ["What is it?", "Why does it exist?", "How does it work?", "How does it help a business?"])

    # cover
    size = M.get("cover_size", 50)
    pages.append(f'''<section class="page bare grid-paper cover" data-chapter="Cover">
  <style>
    .cover .top {{ position: absolute; top: 16mm; left: 20mm; right: 20mm; display: flex; justify-content: space-between; align-items: center; }}
    .cover .top img {{ height: 9mm; }}
    .cover .mod {{ position: absolute; top: 58mm; left: 20mm; right: 20mm; }}
    .cover h1 {{ font-family: var(--pixel-font); font-weight: 700; font-size: {size}pt; line-height: 1.12; letter-spacing: -.015em; margin-top: 10mm; }}
    .cover .sub {{ font-size: 16pt; line-height: 1.45; color: var(--ink-3); margin-top: 8mm; max-width: 140mm; }}
    .cover .scene {{ position: absolute; left: 0; right: 0; bottom: 34mm; height: 70mm; }}
    .cover .meta {{ position: absolute; left: 20mm; right: 20mm; bottom: 12mm; display: grid; grid-template-columns: repeat(3, 1fr); gap: 6mm; border-top: 1.5px solid var(--ink); padding-top: 3.5mm; }}
    .cover .meta div {{ font-size: 10.5pt; line-height: 1.4; }}
    .cover .meta .eyebrow {{ margin-bottom: 1mm; }}
  </style>
  <div class="top"><img src="logo-ink.png" alt="NeedHelpBuilding"><span class="eyebrow" style="color:var(--ink)">Digital Awareness Handbook Series</span></div>
  <div class="mod">
    <div class="eyebrow" style="color:var(--ink); display:flex; gap:3mm; align-items:center;"><span class="num-chip">Module {mid} / 10</span> <span>{M["kicker"]}</span></div>
    <h1>{M["cover_title"]}</h1>
    <p class="sub">{M["cover_sub"]}</p>
  </div>
  <div class="scene">{M.get("cover_scene", DEFAULT_SCENE)}
    <div style="position:absolute; left:0; right:0; bottom:0; height:.6mm; background:var(--ink);"></div>
  </div>
  <div class="meta">
    <div><div class="eyebrow">Written for</div>NHB Management Interns</div>
    <div><div class="eyebrow">Level</div>Beginner — no technical knowledge needed</div>
    <div><div class="eyebrow">Edition</div>1.0 · 2026 · Internal training</div>
  </div>
</section>
''')

    # welcome
    qgrid = "".join(
        f'<div class="q" style="margin-top:0"><div class="qn">{i+1:02d}</div><div><div class="ql"{"" if len(l) > 24 else " style=\"margin-top:2mm\""}>{l}</div></div></div>'
        for i, l in enumerate(labels + M.get("labels56", ["Real-world example", "What does NHB offer?"])))
    body = "".join(f"<p>{p}</p>" for p in M["welcome_body"])
    pages.append(section("Welcome", f'''    <div class="eyebrow">Module introduction</div>
    <h1 class="h-chapter mt-3">{M["welcome_title"]}</h1>
    <p class="lede mt-5">{M["welcome_lede"]}</p>
    <div class="row mt-6">
      <div class="stack">{body}</div>
      <div class="aside">
        <div class="note"><span class="k">Who this is for</span>NHB Management Interns.</div>
        <div class="note tip"><span class="k">Time to read</span>{M.get("read_time", "About 40 minutes.")}</div>
      </div>
    </div>
    <div class="rule mt-8"></div>
    <h2 class="h-sub mt-6">How each topic is explained</h2>
    <p class="small muted mt-2">{M.get("pattern_note", "Every topic answers the same six questions, in the same order.")}</p>
    <div class="cols-3 mt-4" style="gap:4mm 5mm;">{qgrid}</div>
    <div class="spacer"></div>
    <div class="cols-3 mt-6" style="align-items:stretch;">
      <div class="note"><span class="k">New word</span>New words are explained in the margin, next to the text.</div>
      <div class="card example" style="padding:4mm"><span class="card-label">Example</span><p class="small">Shows the idea in a real business.</p></div>
      <div class="nhb-card" style="padding:4mm"><div class="head"><span class="t">What NHB offers</span></div><p class="small">How NHB can help. Final work depends on each project.</p></div>
    </div>'''))

    # objectives + contents
    rows = []
    for ch in M["chapters"]:
        first = next(t for t in ch["topics"] if "id" in t)
        rows.append(f'<li class="ch"><span class="no">{ch["no"]}</span><span class="t">{ch["title_short"]}</span><span class="pg" data-ref="{first["id"]}"></span></li>')
        for t in ch["topics"]:
            if t.get("toc"):
                rows.append(f'<li class="sub"><span class="no">{t["no"]}</span><span class="t">{t["toc"]}</span><span class="pg" data-ref="{t["id"]}"></span></li>')
    rows += ['<li class="ch"><span class="no">R</span><span class="t">Review</span><span class="pg" data-ref="terms"></span></li>',
             '<li class="sub"><span class="no">R1</span><span class="t">Key words</span><span class="pg" data-ref="terms"></span></li>',
             '<li class="sub"><span class="no">R2</span><span class="t">Quick revision and FAQs</span><span class="pg" data-ref="revision"></span></li>',
             '<li class="sub"><span class="no">R3</span><span class="t">Quiz and answers</span><span class="pg" data-ref="quiz"></span></li>',
             '<li class="sub"><span class="no">R4</span><span class="t">Summary</span><span class="pg" data-ref="summary"></span></li>']
    half = M.get("toc_split", (len(rows) + 1) // 2)
    obj = "".join(f'<li style="margin:0">{o}</li>' for o in M["objectives"])
    pages.append(section("Objectives and contents", f'''    <div class="eyebrow">Learning objectives</div>
    <h1 class="h-section mt-2">After this module, you can…</h1>
    <ul class="list mt-4" style="display:grid; grid-template-columns:1fr 1fr; gap:2.4mm 8mm;">{obj}</ul>
    <div class="rule mt-8"></div>
    <div class="eyebrow mt-6">Table of contents</div>
    <h1 class="h-section mt-2">Contents</h1>
    <div class="toc2 mt-2"><ul class="toc">{"".join(rows[:half])}</ul><ul class="toc">{"".join(rows[half:])}</ul></div>'''))

    # chapters
    for ci, ch in enumerate(M["chapters"]):
        chap = f'Ch {int(ch["no"])} · {ch["title_short"]}'
        fig_n = 0
        for ti, t in enumerate(ch["topics"]):
            first = ti == 0
            bnd = band(ch["no"], ch["title"], ch.get("sprite", SPRITES[ci % len(SPRITES)])) if first else ""
            if "page" in t:  # custom page
                html = t["page"]
                if "{FIG}" in html or "{FIG2}" in html:
                    fig_n += 1; html = html.replace("{FIG}", f"{int(ch['no'])}.{fig_n}")
                    if "{FIG2}" in html:
                        fig_n += 1; html = html.replace("{FIG2}", f"{int(ch['no'])}.{fig_n}")
                anchor = f'<div id="{t["id"]}"></div>' if "id" in t and f'id="{t["id"]}"' not in html else ""
                pages.append(section(chap, bnd + anchor + html))
                continue
            head = f'''<div class="concept-head" id="{t["id"]}"><div class="tag"><span class="num-chip">{t["no"]}</span><span class="eyebrow">{ch["title_short"]}</span></div><h2>{t["title"]}</h2><p class="def">{t["define"]}</p></div>'''
            notes = "".join(note(*n) for n in t.get("notes", []))
            qs = q(1, labels[0], t["q1"]) + q(2, labels[1], t["q2"]) + q(3, labels[2], t["q3"])
            mid_html = ""
            if "figure" in t:
                fig_n += 1
                svg, cap = t["figure"]
                mid_html += figure(svg, f"{int(ch['no'])}.{fig_n}", cap)
            if "extra" in t:
                mid_html += f'<div class="mt-4">{t["extra"]}</div>'
            q4 = q(4, labels[3], t["q4"], extra_cls="mt-4")
            inner = f'''{bnd}{head}
    <div class="row"><div>{qs}</div><div class="aside">{notes}</div></div>
    {mid_html}
    {q4}
    <div class="spacer"></div>
    {cards(t["example"], t["nhb"])}'''
            pages.append(section(chap, inner))

    # review: key words
    kw = sorted(M["keywords"], key=lambda k: k[0].lower())
    h = (len(kw) + 1) // 2
    col = lambda ks: "".join(f'<div class="gloss"><dt>{a}</dt><dd>{b}</dd></div>' for a, b in ks)
    pages.append(section("Review · Key words", f'''<style>.gloss2 {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 8mm; }} .gloss2 .gloss {{ grid-template-columns: 30mm 1fr; column-gap: 4mm; font-size: 10.5pt; padding: 2.2mm 0; }}</style>
    <div id="terms" class="eyebrow">Review · R1</div>
    <h1 class="h-section mt-2">Key words</h1>
    <p class="mt-2 muted">All the new words from this module, A to Z.</p>
    <dl class="gloss2 mt-4"><div>{col(kw[:h])}</div><div>{col(kw[h:])}</div></dl>'''))

    # revision + faq
    rev = "".join(f"<li>{r}</li>" for r in M["revision"])
    faq = "".join(f'<div class="faq"><h3>{a}</h3><p>{b}</p></div>' for a, b in M["faqs"])
    pages.append(section("Review · Revision and FAQs", f'''    <div id="revision" class="eyebrow">Review · R2</div>
    <h1 class="h-section mt-2">Quick revision</h1>
    <ul class="list mt-4">{rev}</ul>
    <div class="rule mt-6"></div>
    <h2 class="h-sub mt-5">Frequently asked questions</h2>
    {faq}'''))

    # quiz + answers
    qz, ans = [], []
    for i, item in enumerate(M["quiz"], 1):
        if item.get("tf"):
            opts = '<div class="opts" style="grid-template-columns:auto auto 1fr"><span data-k="T">True</span><span data-k="F">False</span></div>'
        elif "opts" in item:
            k = "ABCD"
            ncol = item.get("cols", 2)
            opts = f'<div class="opts" style="grid-template-columns:repeat({ncol},1fr)">' + "".join(f'<span data-k="{k[j]}">{o}</span>' for j, o in enumerate(item["opts"])) + "</div>"
        else:
            opts = '<div class="write-line"></div>'
        qz.append(f'<div class="quiz-q"><div class="stem"><span class="n">{i:02d}</span>{item["q"]}</div>{opts}</div>')
        ans.append(f'<div class="answer"><span class="n">{i:02d}</span><span class="a">{item.get("a", "—")}</span><span>{item["why"]}</span></div>')
    n = len(M["quiz"])
    pages.append(section("Review · Quiz", f'''    <div id="quiz" class="eyebrow">Review · R3</div>
    <h1 class="h-section mt-2">Quiz</h1>
    <p class="mt-1 muted">Choose the best answer, or write a short answer. Answers are on the next page.</p>
    {"".join(qz)}'''))
    pages.append(section("Review · Answers", f'''    <div class="eyebrow">Review · R3</div>
    <h1 class="h-section mt-2 mb-4">Answers</h1>
    {"".join(ans)}
    <div class="spacer"></div>
    <div class="card soft mt-5" style="display:flex; gap:6mm; align-items:center;"><span data-sprite="dino" data-scale="1"></span>
      <p class="small"><strong>How did you do?</strong> {n-2}–{n} right: you're ready for the next module. Fewer: read the Quick revision page and the key words again.</p></div>'''))

    # summary
    pts = "".join(f'<div class="obj"><span class="n">✓</span><p>{p}</p></div>' for p in M["summary_points"])
    nt, nd = M["next"]
    pages.append(section("Review · Summary", f'''    <div id="summary" class="eyebrow">Review · R4</div>
    <h1 class="h-chapter mt-3">What you <span class="pixel-mark">learnt</span></h1>
    <p class="lede mt-6">{M["summary_lede"]}</p>
    <div class="mt-8">{pts}</div>
    <div class="spacer"></div>
    <div class="nhb-card mt-6" style="display:grid; grid-template-columns: 1fr auto; gap:6mm; align-items:center;">
      <div><div class="eyebrow" style="color:var(--sun)">{M.get("next_label", "Up next")}</div><div class="h-sub mt-2" style="color:var(--ivory)">{nt}</div><p class="small mt-2">{nd}</p></div>
      <span data-sprite="dinoRun" data-scale="1.1" data-colors='{{"#":"#f5f3ed","w":"#171717"}}'></span>
    </div>''', cls="page grid-paper"))

    pages.append(BACK.replace("{MID}", mid))
    return pages

DEFAULT_SCENE = '''
    <span data-sprite="sun" data-scale="2.6" style="position:absolute; right:26mm; top:-6mm;"></span>
    <span data-sprite="cloud" data-scale="1.6" style="position:absolute; right:58mm; top:18mm;"></span>
    <span data-sprite="cloudSmall" data-scale="1.5" style="position:absolute; left:92mm; top:4mm;"></span>
    <span data-sprite="ptero" data-scale="1.1" style="position:absolute; left:70mm; top:26mm;"></span>
    <span data-sprite="dino" data-scale="1.6" style="position:absolute; left:26mm; bottom:.5mm;"></span>
    <span data-sprite="saguaro" data-scale="1.6" style="position:absolute; left:120mm; bottom:.5mm;"></span>
    <span data-sprite="cactus" data-scale="1.4" style="position:absolute; left:134mm; bottom:.5mm;"></span>'''

BACK = '''<section class="page bare dark grid-paper" data-chapter="Back cover">
  <div style="position:absolute; inset:0; display:flex; flex-direction:column; padding:20mm;">
    <img src="logo-light.png" alt="NeedHelpBuilding" style="height:12mm; width:auto; align-self:flex-start;">
    <p class="mt-8" style="font-family:var(--pixel-font); font-weight:700; font-size:30pt; line-height:1.15; color:var(--ivory); max-width:150mm;">We don't just build technology. We help businesses make <span class="pixel-mark">better decisions</span>.</p>
    <div class="spacer"></div>
    <div style="position:relative; height:30mm;">
      <span data-sprite="sun" data-scale="1.6" style="position:absolute; right:10mm; top:-4mm;"></span>
      <span data-sprite="cloud" data-scale="1.1" style="position:absolute; left:50mm; top:0;"></span>
      <span data-sprite="dino" data-scale="1.1" data-colors='{"#":"#f5f3ed","w":"#171717"}' style="position:absolute; left:4mm; bottom:.4mm;"></span>
      <span data-sprite="cactus" data-scale="1.1" data-colors='{"#":"#f5f3ed"}' style="position:absolute; left:110mm; bottom:.4mm;"></span>
      <div style="position:absolute; left:0; right:0; bottom:0; height:.5mm; background:var(--ivory);"></div>
    </div>
    <div class="cols-3 mt-6" style="color:#d9d6ce; font-size:10.5pt; line-height:1.5;">
      <div><div class="eyebrow" style="color:var(--sun)">Website</div>needhelpbuilding.com</div>
      <div><div class="eyebrow" style="color:var(--sun)">Email</div>hello@needhelpbuilding.com</div>
      <div><div class="eyebrow" style="color:var(--sun)">Phone / WhatsApp</div>+91 92190 61093</div>
    </div>
    <p class="mt-6" style="font-family:var(--mono); font-size:8pt; letter-spacing:.08em; text-transform:uppercase; color:#8c887f;">Digital Awareness Handbook Series · Module {MID} of 10 · Internal training for NHB Management Interns · Edition 1.0 · 2026</p>
  </div>
</section>
'''

def main(mid):
    spec = importlib.util.spec_from_file_location(f"m{mid}", ROOT / "content" / f"m{mid}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["gen"] = sys.modules[__name__]
    spec.loader.exec_module(mod)
    out = ROOT / "src" / mid
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.html"):
        f.unlink()
    pages = render(mod.M)
    (out / "00-all.html").write_text("\n".join(pages), encoding="utf-8")
    print(f"src/{mid}: {len(pages)} pages generated")

if __name__ == "__main__":
    for m in sys.argv[1:]:
        main(m)
