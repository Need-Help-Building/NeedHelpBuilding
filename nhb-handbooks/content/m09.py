from gen import boxes, tree, hub, table, checklist

def service(id_, no, title, define, what, why, who, example, deliver, receives, note=None):
    who_html = "".join(f'<span style="display:inline-block; border:.3mm solid var(--ink); background:var(--paper); padding:1mm 2.4mm; margin:0 1.6mm 1.6mm 0; font-size:10.5pt;">{w}</span>' for w in who)
    deliver_html = "".join(f"<li>{d}</li>" for d in deliver)
    rec_html = "".join(f"<li>{r}</li>" for r in receives)
    extra = ""
    scope_line = f'<strong>Note:</strong> {note}' if note else "Exact deliverables are agreed in each project's scope."
    return f'''<div class="concept-head" id="{id_}"><div class="tag"><span class="num-chip">{no}</span><span class="eyebrow">NHB service</span></div><h2>{title}</h2><p class="def">{define}</p></div>
<div class="q" style="margin-top:0"><div class="qn">01</div><div><div class="ql">What is it?</div><p>{what}</p></div></div>
<div class="q"><div class="qn">02</div><div><div class="ql">Why do businesses need it?</div><p>{why}</p></div></div>
<div class="q"><div class="qn">03</div><div><div class="ql">Who typically needs it?</div><div class="mt-2">{who_html}</div></div></div>
<div class="q"><div class="qn">04</div><div><div class="ql">Practical example</div><div class="card example mt-2" style="padding:3.6mm 4.5mm"><span class="card-label">{example[0]}</span><p class="small">{example[1]}</p></div></div></div>
<div class="spacer"></div>
<div class="cols-2 mt-5" style="align-items:stretch;">
  <div class="nhb-card"><div class="head"><span class="t">05 · What NHB can deliver</span><img src="logo-light.png" alt="NHB"></div><ul class="list small">{deliver_html}</ul></div>
  <div class="card"><div class="eyebrow mb-2" style="color:var(--ink)">06 · What the client receives</div><ul class="list small">{rec_html}</ul><p class="small muted mt-3" style="font-size:9.5pt">{scope_line}</p></div>
</div>{extra}'''

WHO_PAGE = f'''<div class="concept-head" id="c1-1"><div class="tag"><span class="num-chip">1.1</span><span class="eyebrow">About NHB</span></div><h2>Who is NeedHelpBuilding?</h2><p class="def">NHB is a technology company. It helps businesses make better technology decisions, then designs and builds the systems.</p></div>
<div class="callout"><div class="eyebrow">NHB's own words</div>"We don't just build technology. We help businesses make better technology decisions."</div>
<h3 class="h-sub mt-6">What makes NHB different</h3>
{table(["Principle", "What it means for a client"], [
    ["Business first", "NHB starts from the goal and budget, and suggests the simplest solution — sometimes no custom software at all."],
    ["Engineers lead", "The people who recommend the plan are the people who build it."],
    ["AI where it helps", "AI is used where it removes real work — not just because it's popular."],
    ["One team, end to end", "Strategy, design, building, testing, launch and support from one team."],
    ["Clear communication", "Written decisions, preview builds and plain-language updates."],
    ["Long-term partner", "NHB maintains and improves what it ships."],
], ["30%", None])}
<div class="spacer"></div>
<div class="cols-2 mt-5" style="align-items:stretch;">
  <div class="card"><div class="eyebrow mb-2" style="color:var(--ink)">Founded and led by</div><p class="small">Co-founders <strong>Divy Shukla</strong> and <strong>Suyash Shukla</strong> — engineers who still design systems and review code.</p></div>
  <div class="nhb-card"><div class="head"><span class="t">Live proof</span><img src="logo-light.png" alt="NHB"></div><p class="small">NHB's own products <strong>Caller OS</strong> (AI voice agents) and <strong>YourStoreHere</strong> (commerce platform) are live.</p></div>
</div>'''

PROCESS_PAGE = f'''<div class="concept-head" id="c1-2"><div class="tag"><span class="num-chip">1.2</span><span class="eyebrow">About NHB</span></div><h2>How NHB works</h2><p class="def">Every NHB project follows seven steps. Knowing them helps you explain to a client what will happen next.</p></div>
<div class="figure"><div class="fig-body" style="padding:4mm">{boxes([("1", "Discover", "the real problem", "ys"), ("2", "Strategize", "the right plan", "p"), ("3", "Design", "screens and system", "p"), ("4", "Engineer", "build it", "m")], flow=True)}<div style="height:4mm"></div>{boxes([("5", "Validate", "test everything", "m"), ("6", "Deploy", "go live", "l"), ("7", "Evolve", "maintain and improve", "y")], flow=True)}</div><div class="fig-cap"><span class="n">Fig {{FIG}}</span>NHB's seven-step process, from first conversation to ongoing support.</div></div>
{table(["Step", "What happens", "What the client sees"], [
    ["Discover", "Understand goals, users and current systems", "Questions, interviews, a clear problem statement"],
    ["Strategize", "Choose technology and plan the work", "Options, trade-offs and a phased plan"],
    ["Design", "Design screens and the system together", "Clickable prototypes"],
    ["Engineer", "Build in small, reviewed steps", "Working preview builds"],
    ["Validate", "Test function, security and speed", "Test results"],
    ["Deploy", "Launch and set up infrastructure", "The live product"],
    ["Evolve", "Monitor, maintain and improve", "Updates and an improvement plan"],
], ["18%", "42%", None], cls="mt-5")}'''

SCOPE_PAGE = f'''<div class="concept-head" id="c1-3"><div class="tag"><span class="num-chip">1.3</span><span class="eyebrow">About NHB</span></div><h2>Services vs deliverables</h2><p class="def">A <strong>service</strong> is what NHB can do. A <strong>deliverable</strong> is the exact thing a client gets — and that is always agreed project by project.</p></div>
<div class="analogy"><div><div class="eyebrow">Service</div><p class="small">"NHB builds websites." True for every client.</p></div><div><div class="eyebrow">Deliverable</div><p class="small">"A 6-page website with a booking form, live by March." Different for every client.</p></div></div>
<h3 class="h-sub mt-6">The scope decides the deliverables</h3>
<p class="mt-2">The <strong>scope</strong> is the written agreement of what will be built, by when, and for how much. It is confirmed by the NHB team after understanding the project.</p>
<div class="cols-2 mt-5" style="align-items:stretch;">
  <div class="card"><div class="eyebrow mb-2" style="color:var(--ink)">You can say</div><ul class="list small"><li>"NHB offers website development."</li><li>"Projects like this usually include…"</li><li>"The team will confirm what fits your needs."</li></ul></div>
  <div class="card" style="background:var(--lilac-soft)"><div class="eyebrow mb-2" style="color:var(--ink)">Never promise</div><ul class="list small"><li>Prices or timelines</li><li>Guaranteed results, like "No. 1 on Google"</li><li>Features before the scope is agreed</li><li>Certifications or awards</li></ul></div>
</div>
{table(["Service (what NHB can do)", "Example deliverable (agreed per project)"], [
    ["Website development", "A 6-page website with a booking form"],
    ["SEO and digital visibility", "An audit report and improvements to 10 key pages"],
    ["AI and business automation", "A workflow: website form → CRM → WhatsApp reply"],
    ["Testing and QA", "A test report and fixes before launch"],
], ["44%", None], cls="mt-6")}
<div class="spacer"></div>
<div class="callout mt-5"><div class="eyebrow">Read the next pages like this</div>Each service page shows what NHB <strong>can deliver</strong> (its capabilities) and what a client <strong>typically receives</strong>. The final list always depends on the agreed scope.</div>'''

PRODUCTS_PAGE = f'''<div class="concept-head" id="c5-2"><div class="tag"><span class="num-chip">5.2</span><span class="eyebrow">NHB products</span></div><h2>NHB's own products</h2><p class="def">Besides client projects, NHB builds its own products. They are useful proof when you talk to clients. Always mention their correct status.</p></div>
{table(["Product", "What it does", "Status"], [
    ["Caller OS", "AI voice agents for phone calls, answering from a business's own data", "Live"],
    ["YourStoreHere", "A commerce platform for online stores", "Live"],
    ["SocialGenie", "WhatsApp customer list, shared inbox and broadcasts for local businesses", "Live"],
    ["Hospital &amp; Clinic Software", "Websites and systems for hospitals, built around how each one works", "Custom"],
    ["Sous Chef", "Kitchen operations software for commercial restaurants", "In development"],
    ["Table &amp; Thyme", "Table-side digital menu and ordering for restaurants and cafés", "Prototype"],
    ["Easy PG", "Management software for PG and property operators", "On request"],
    ["ProductFit", "Studio-style product visuals and short videos for brands", "On request"],
], ["26%", None, "18%"])}
<h3 class="h-sub mt-6">Other ways NHB works with businesses</h3>
<div class="cols-2 mt-3" style="align-items:stretch;">
  <div class="card"><div class="eyebrow mb-2" style="color:var(--ink)">Startup partnerships</div><p class="small">For selected startups, NHB acts as the technical co-founding team — as it did for <strong>Ganges</strong> and <strong>Earnbuddy</strong>.</p></div>
  <div class="card"><div class="eyebrow mb-2" style="color:var(--ink)">Referral program</div><p class="small">Past clients who introduce a business: the new client gets 10% off, and the referrer gets 10% back as cash or credit.</p></div>
</div>
<div class="spacer"></div>
<div class="nhb-card mt-5"><div class="head"><span class="t">How clients get in touch</span><img src="logo-light.png" alt="NHB"></div><p class="small">needhelpbuilding.com · hello@needhelpbuilding.com · +91 92190 61093 (phone and WhatsApp)</p></div>'''

S = []
S.append(dict(page=service("c2-1", "S01", "Website development", "Designing and building websites that help businesses get found, explain what they offer and win enquiries.",
    "Business websites, landing pages, online stores and redesigns of old websites — built to work on every screen.",
    "Customers check a business online before they call, visit or buy. A clear website builds trust and brings enquiries.",
    ["Restaurants", "Clinics and hospitals", "Schools", "Shops", "Service providers", "Startups"],
    ("Restaurant", "A restaurant gets a website with its menu, photos, location, timings and table booking — and far fewer repeated calls."),
    ["Business websites and landing pages", "E-commerce and CMS websites", "Responsive design for all screens", "Website redesign and modernisation", "SEO foundations"],
    ["A live, mobile-friendly website", "Admin access to update content", "Hosting and domain set up", "A short handover guide"]), id="c2-1", no="S01", toc="Website development"))
S.append(dict(page=service("c2-2", "S02", "Custom software development", "Building software made for one business's own way of working.",
    "Custom platforms, SaaS products, MVPs, CRMs, ERPs, dashboards and internal tools — plus fixing and rescuing existing code.",
    "Ready-made software doesn't fit every business. Custom software removes manual work and fits the real process.",
    ["Growing businesses", "Hospitals", "Restaurant chains", "Startups building a product", "Teams stuck with spreadsheets"],
    ("Hospital", "A hospital replaces paper registers with a system for appointments, doctor dashboards and billing."),
    ["Custom software and internal tools", "SaaS products and MVPs", "CRM, ERP and dashboards", "Backend, API and database engineering", "Code rescue and error fixing"],
    ["Working software, tested and live", "Admin and user accounts", "Documentation of how it works", "Support options after launch"]), id="c2-2", no="S02", toc="Custom software"))
S.append(dict(page=service("c2-3", "S03", "Application development", "Building web applications and mobile apps that people log in to and use regularly.",
    "Web apps used in a browser, and mobile apps for Android and iPhone — often built once for both (cross-platform).",
    "When customers or staff need to do tasks — book, order, track, manage — a website alone isn't enough.",
    ["Startups", "Delivery and booking businesses", "Coaching institutes", "Clinics", "Field-service teams"],
    ("Coaching institute", "Students log in to see marks, notes and fees on a web app and a mobile app."),
    ["Web application development", "Mobile and cross-platform apps", "Portals for customers or staff", "Integrations with payments and other tools"],
    ["A working app (web, mobile or both)", "App store listing support, where in scope", "Admin panel", "Testing results"]), id="c2-3", no="S03", toc="Application development"))
S.append(dict(page=service("c2-4", "S04", "UI/UX and product design", "Designing how a website or app looks (UI) and how easy it is to use (UX).",
    "Research, user flows, wireframes, clickable prototypes, screen designs and design systems that developers can build.",
    "If people find a product confusing, they leave. Good design turns visitors into customers.",
    ["Startups", "Businesses redesigning a website", "Companies building an app", "Teams with complaints about usability"],
    ("Clinic", "A clinic's booking takes 6 screens. A UX redesign cuts it to 2, and more patients finish booking."),
    ["UI/UX design and prototyping", "User research", "Wireframes and user flows", "Design systems"],
    ["Clickable prototype", "Final screen designs", "A design system or style guide", "Handover files for developers"]), id="c2-4", no="S04", toc="UI/UX and product design"))
S.append(dict(page=service("c3-1", "S05", "Branding and graphic design", "Creating how a business looks and sounds: logo, colours, fonts and designs for print and online.",
    "Logo, brand kit and guidelines, plus cards, brochures, social media posts and packaging.",
    "A consistent, professional look builds trust and makes a business easy to remember.",
    ["New businesses", "Outdated brands", "Startups", "Shops and cafés", "Product brands"],
    ("Café", "A new café gets a logo, colours, menu design, cup branding and Instagram templates — all matching."),
    ["Logo and brand identity", "Brand kit and guidelines", "Print and packaging design", "Social media creatives"],
    ["Logo files", "Colour codes and fonts", "Brand guidelines", "Agreed design files"],
    note="this service comes from NHB's service brief — confirm scope with the NHB team first."), id="c3-1", no="S05", toc="Branding and graphic design"))
S.append(dict(page=service("c3-2", "S06", "SEO and digital visibility", "Helping businesses get found on Google and in AI answers.",
    "Search engine optimisation (SEO), technical SEO audits, and generative engine optimisation (GEO) for AI assistants.",
    "Customers search before they buy. A business that can't be found loses them to competitors.",
    ["Local businesses", "Clinics and hospitals", "Online stores", "Schools", "Service providers"],
    ("Hospital", "Each department gets its own optimised page, and the hospital starts appearing for \"cardiologist near me\"."),
    ["Search engine optimisation", "Technical SEO audits", "Generative engine optimisation (GEO)", "Website improvements for visibility"],
    ["An audit with clear findings", "Improvements made to the website", "XML sitemap and search setup", "Progress reporting, where in scope"],
    note="never promise rankings — search engines decide them."), id="c3-2", no="S06", toc="SEO and digital visibility"))
S.append(dict(page=service("c3-3", "S07", "AI and business automation", "Using AI and automation to take repeated work off a team's plate.",
    "AI agents, chatbots, voice agents and generative AI tools, plus workflow automation, CRM and sales automation, and WhatsApp and support automation.",
    "Staff waste hours on repeated tasks and questions. Automation saves time and stops things being forgotten.",
    ["Businesses with many enquiries", "Clinics", "Sales teams", "Customer support teams", "E-commerce"],
    ("Service provider", "Website enquiries are saved to a CRM, thanked on WhatsApp and assigned to sales automatically."),
    ["AI agents and AI chatbots", "AI voice agents", "Generative AI applications", "Workflow and process automation", "CRM, WhatsApp and support automation"],
    ["Working automations or AI features", "Connections to existing tools", "Limits and checks (guardrails)", "A guide for the team"]), id="c3-3", no="S07", toc="AI and business automation"))
S.append(dict(page=service("c4-1", "S08", "Cloud infrastructure and deployment", "Setting up where websites and apps run, and putting them live safely.",
    "Choosing and setting up cloud hosting, deployment with automatic testing (CI/CD), scaling and moving to the cloud.",
    "Slow or crashing systems lose customers. Good infrastructure keeps everything fast and online.",
    ["Growing apps", "Online stores", "Businesses moving off old servers", "Startups expecting growth"],
    ("Online store", "Before a big sale, the store moves to cloud hosting that adds capacity automatically."),
    ["Scaling and infrastructure", "DevOps and CI/CD", "Cloud migration", "Monitoring and alerts"],
    ["Live, configured infrastructure", "Automated deployment", "Monitoring set up", "Access and documentation"]), id="c4-1", no="S08", toc="Cloud infrastructure"))
S.append(dict(page=service("c4-2", "S09", "Testing and quality assurance", "Checking that websites and apps work properly before — and after — launch.",
    "Manual and automated testing, compatibility testing across devices, and performance and load testing.",
    "Bugs found by customers cost money and trust. Testing finds them first.",
    ["Any business launching software", "Online stores before sales", "Apps with many users", "Teams with frequent bugs"],
    ("Online store", "Load testing shows the checkout slows down at 2,000 users. It's fixed before the sale."),
    ["QA and test automation", "Compatibility testing", "Performance and load testing", "Bug reports with clear steps"],
    ["Test plan and results", "List of issues found and fixed", "Automated tests, where in scope", "Sign-off before launch"]), id="c4-2", no="S09", toc="Testing and QA"))
S.append(dict(page=service("c4-3", "S10", "Security assessment", "Finding weak spots in a website or app before attackers do.",
    "Security reviews and penetration testing — a permitted, planned attempt to break in — followed by clear fixes.",
    "Data leaks and hacks damage customer trust and can stop a business working.",
    ["Businesses handling payments", "Hospitals and clinics", "Apps with personal data", "Startups before launch"],
    ("Fintech startup", "A payments app is penetration tested before launch, and two weak spots are fixed."),
    ["Penetration testing", "Security review of code and setup", "Advice on fixing weak spots"],
    ["A report of findings, ranked by risk", "Recommended fixes", "Re-test after fixes, where in scope"],
    note="only done with the owner's written permission and an agreed scope."), id="c4-3", no="S10", toc="Security assessment"))
S.append(dict(page=service("c4-4", "S11", "Maintenance and technical support", "Keeping websites and apps updated, safe and improving after launch.",
    "Updates, bug fixes, security patches, backups, monitoring and small improvements over time.",
    "Software ages, threats change and businesses grow. Without care, systems slow down or break.",
    ["Every business with a website or app", "Businesses with old, unmaintained sites", "Teams without in-house developers"],
    ("School", "Monthly checks keep the admissions site fast and secure, and new notices are added quickly."),
    ["Maintenance and upgrades", "Usage and error monitoring", "Bug fixing and code rescue", "An improvement roadmap"],
    ["Regular updates and fixes", "Backups and monitoring", "A way to request help", "Improvement suggestions"]), id="c4-4", no="S11", toc="Maintenance and support"))
CONSULT = dict(page=service("c5-1", "S12", "Technology consulting", "Independent advice before a business spends money on technology.",
    "Architecture reviews, technology choices, AI readiness checks, MVP scoping, technical due diligence and fractional CTO support.",
    "Wrong technology choices are expensive. Good advice saves money and time before building starts.",
    ["Startups planning a product", "Businesses unsure where to start", "Companies with failing projects", "Investors checking a startup"],
    ("Startup", "Before building, a startup gets an MVP plan: what to build first, what to buy, and a phased budget."),
    ["Technology and AI strategy", "Architecture and stack reviews", "MVP scoping and feasibility", "Fractional CTO"],
    ["Written recommendations", "Options with trade-offs", "A phased roadmap", "Estimates for next steps"]), id="c5-1", no="S12", toc="Technology consulting")

M = dict(
    id="09",
    kicker="NHB services",
    cover_title='Understanding NHB<br>and Its <span class="pixel-mark">Services</span>',
    cover_size=46,
    cover_sub="Who NHB is, how it works, and every service it offers — explained so you can talk about it confidently.",
    welcome_title='Know what we <span class="pixel-mark">offer</span>.',
    welcome_lede="This module is about NHB itself: who we are, how we work, and what we can do for a business.",
    welcome_body=[
        "Each service has one page: what it is, why businesses need it, who needs it, an example, what NHB can deliver, and what the client receives.",
        "Read the page on <strong>services vs deliverables</strong> carefully. It explains what you can — and cannot — promise.",
    ],
    labels=["What is it?", "Why do businesses need it?", "Who typically needs it?", "Practical example"],
    labels56=["What NHB can deliver", "What the client receives"],
    pattern_note="Every service page answers the same six questions.",
    objectives=[
        "Explain who NHB is and what makes it different", "Describe NHB's seven-step process",
        "Tell services apart from deliverables", "Explain all twelve NHB services",
        "Match a business problem to an NHB service", "Mention NHB's products correctly",
    ],
    toc_split=13,
    chapters=[
        dict(no="01", title="About NHB", title_short="About NHB", sprite="dino", topics=[
            dict(page=WHO_PAGE, id="c1-1", no="1.1", toc="Who NHB is"),
            dict(page=PROCESS_PAGE, id="c1-2", no="1.2", toc="How NHB works"),
            dict(page=SCOPE_PAGE, id="c1-3", no="1.3", toc="Services vs deliverables"),
        ]),
        dict(no="02", title="Build", title_short="Build", sprite="saguaro", topics=S[0:4]),
        dict(no="03", title="Grow", title_short="Grow", sprite="dinoRun", topics=S[4:7]),
        dict(no="04", title="Run and protect", title_short="Run and protect", sprite="cactusPair", topics=S[7:11]),
        dict(no="05", title="Advise and partner", title_short="Advise", sprite="sun", topics=[CONSULT, dict(page=PRODUCTS_PAGE, id="c5-2", no="5.2", toc="NHB's own products")]),
    ],
    keywords=[
        ("CI/CD", "Automatic testing and deploying of updates."), ("Cross-platform", "One app for Android and iPhone."), ("Deliverable", "The exact thing a client receives."),
        ("Design system", "Reusable design rules and parts."), ("Fractional CTO", "A part-time technology leader."), ("GEO", "Showing up in AI answers."),
        ("Guardrails", "Limits on what AI can do."), ("Handover", "Giving the client access and guides."), ("Load testing", "Testing with many users at once."),
        ("Migration", "Moving systems to a new place, like the cloud."), ("MVP", "Minimum viable product: the simplest first version."), ("Penetration testing", "Permitted attempt to break in."),
        ("Preview build", "A test version clients can try."), ("Prototype", "A clickable early version of a design."), ("Scope", "Written agreement of what will be built."),
        ("Service", "What NHB can do."), ("Technical due diligence", "Checking a product's technology before investing."), ("UI", "How a product looks."),
        ("UX", "How easy a product is to use."), ("Audit", "A careful check with findings."),
    ],
    revision=[
        "NHB helps businesses <strong>decide</strong> on technology, then <strong>designs and builds</strong> it.",
        "Process: <strong>Discover → Strategize → Design → Engineer → Validate → Deploy → Evolve</strong>.",
        "<strong>Service</strong> = what NHB can do. <strong>Deliverable</strong> = what the client gets, agreed in the <strong>scope</strong>.",
        "Build: websites, software, apps, UI/UX. Grow: branding, SEO and GEO, AI and automation.",
        "Run and protect: cloud, testing, security, maintenance. Advise: technology consulting.",
        "Never promise prices, timelines, rankings or features before the scope is agreed.",
    ],
    faqs=[
        ("Can I quote a price to a client?", "No. Note their needs and pass them to the NHB team, who will confirm options and costs."),
        ("A client wants just a logo. Is that something NHB does?", "Branding is in NHB's service brief. Check scope with the NHB team before confirming."),
        ("Can NHB work on software another company built?", "Yes — code rescue, error fixing and maintenance cover this. The team will assess it first."),
        ("Which NHB products are live?", "Caller OS, YourStoreHere and SocialGenie are live. Always state the correct status."),
    ],
    quiz=[
        dict(q="NHB's process starts with…", opts=["Discover", "Deploy", "Design", "Evolve"], a="A", why="Discover comes first: understanding the real problem."),
        dict(q="The exact thing a client receives is a…", opts=["Service", "Deliverable", "Keyword"], cols=3, a="B", why="Deliverables are agreed in the scope."),
        dict(q="A clinic wants patients to find it on Google. Which service?", opts=["SEO and digital visibility", "Security assessment", "Cloud migration", "Packaging design"], a="A", why="SEO helps people find the business."),
        dict(q="A startup isn't sure what to build first. Which service?", opts=["Technology consulting", "Load testing", "Brochure design"], cols=1, a="A", why="Consulting helps plan before spending."),
        dict(q="Which NHB product is live?", opts=["Caller OS", "Table &amp; Thyme", "Sous Chef"], cols=3, a="A", why="Table &amp; Thyme is a prototype; Sous Chef is in development."),
        dict(q="True or false: you may promise a client a No. 1 Google ranking.", tf=True, a="F", why="Rankings can never be guaranteed."),
        dict(q="True or false: deliverables are always agreed per project.", tf=True, a="T", why="They depend on each project's scope."),
        dict(q="A shop's staff copy WhatsApp orders into Excel every night. Which NHB service fits, and why?", a="—", why="AI and business automation — orders can flow into a sheet or system automatically."),
        dict(q="A hospital's old website was hacked last year. Which two services would you mention?", a="—", why="Security assessment, and maintenance and technical support (often with a redesign)."),
    ],
    summary_lede="You can now explain who NHB is, how it works, and what each service offers — without over-promising.",
    summary_points=["Who NHB is and what makes it different", "NHB's seven-step process", "Services vs deliverables and scope", "All twelve NHB services", "NHB's products and partnerships"],
    next=("Understanding Customer Requirements", "How to listen, find the real problem and match it to the right solution — with 20+ scenarios."),
)
