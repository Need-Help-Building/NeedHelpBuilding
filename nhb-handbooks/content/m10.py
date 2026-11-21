from gen import boxes, tree, hub, table, checklist

STYLE = '''<style>
.scn { border: .35mm solid var(--ink); background: var(--paper); box-shadow: 1.2mm 1.2mm 0 var(--ink); padding: 4mm 5mm 4.4mm; }
.scn + .scn { margin-top: 5mm; }
.scn-top { display: flex; align-items: center; gap: 3mm; }
.scn-top .tags { margin-left: auto; font-family: var(--mono); font-size: 7.5pt; letter-spacing: .08em; text-transform: uppercase; background: var(--ink); color: var(--sun); padding: 1mm 2mm; }
.scn .quote { font-size: 13.5pt; line-height: 1.4; font-weight: 500; margin: 2.4mm 0 2.6mm; }
.scn .cols-2 { gap: 5mm; border-top: 1px solid var(--line-strong); padding-top: 2.4mm; }
.scn .ql { font-family: var(--mono); font-size: 8pt; letter-spacing: .09em; text-transform: uppercase; color: var(--muted); margin-bottom: .8mm; }
.scn p.s { font-size: 11pt; line-height: 1.45; }
</style>'''

def scn(n, biz, tags, quote, rec, why):
    return f'''<div class="scn"><div class="scn-top"><span class="num-chip">{n:02d}</span><span class="eyebrow">{biz}</span><span class="tags">{tags}</span></div>
<p class="quote">"{quote}"</p>
<div class="cols-2"><div><div class="ql">Possible recommendation</div><p class="s">{rec}</p></div><div><div class="ql">Why it makes sense</div><p class="s">{why}</p></div></div></div>'''

SC = [
    ("Restaurant", "Website · SEO", "I own a restaurant, but customers keep calling to ask about the menu and location.", "A business website with the menu, photos, map, timings and a WhatsApp or call button.", "It answers the same questions 24/7, so staff take fewer calls and new customers can find the restaurant."),
    ("Clinic", "Automation", "Patients often forget their appointments.", "Automatic WhatsApp reminders a day before, plus online booking.", "Reminders cut missed visits without staff calling each patient."),
    ("Clothing shop", "E-commerce · Automation", "I sell on Instagram, but managing orders in messages is chaos.", "An online store with payments, and automatic WhatsApp order updates.", "Orders and payments are organised in one place, and customers get updates without being chased."),
    ("Coaching institute", "Web app · Automation", "Parents keep calling about fees and attendance.", "A student and parent portal (web app) with fees, attendance and marks, plus fee reminders.", "Parents check details themselves, and reminders go out automatically."),
    ("Hospital", "Website · UI/UX", "Our website is old and doesn't work on phones.", "A responsive redesign with department pages, doctor profiles and online booking.", "Most patients search on phones. A clear, mobile-friendly site builds trust and brings bookings."),
    ("Startup founder", "Consulting · Software", "I have an app idea but don't know where to start.", "Technology consulting to scope an MVP: what to build first, what to buy, and a phased plan.", "It avoids spending the whole budget on features nobody needs yet."),
    ("Plumber", "SEO · Website", "People don't find me on Google.", "A Google Business Profile, local SEO and a simple website with a call button.", "Most plumbing jobs start with a \"near me\" search. Being visible there brings calls."),
    ("Restaurant chain", "Custom software", "Each branch tracks its stock in a different Excel sheet.", "A shared stock system with a dashboard for all branches.", "One source of truth stops waste, shortages and copying between sheets."),
    ("Real estate agent", "CRM · Automation", "We lose track of leads from different property portals.", "A CRM with automatic lead capture from each portal, and follow-up reminders.", "Every lead lands in one place, and nobody forgets to call back."),
    ("Online store", "Cloud · Testing", "Our website crashed during our last big sale.", "Cloud hosting that scales, plus load testing before the next sale.", "The site can handle busy days, and problems are found before customers see them."),
    ("School", "AI · Automation", "We get hundreds of admission questions on WhatsApp.", "A WhatsApp chatbot for common questions, with an enquiry form that saves leads to a CRM.", "Parents get instant answers; staff focus on real conversations."),
    ("New café", "Branding", "We open next month and have no logo or menu design.", "A brand identity: logo, colours, menu design and social media templates. (Confirm scope with the NHB team.)", "A consistent look makes a new café memorable from day one."),
    ("Clinic", "Security · Maintenance", "Someone told me our website shows \"Not secure\".", "Set up HTTPS (SSL), run a security review and add regular maintenance.", "Patients trust a secure site, and updates keep it protected."),
    ("Retail shop", "Dashboard", "I don't know which products actually sell best.", "A sales dashboard connected to the billing system.", "Clear numbers help the owner stock the right products and avoid waste."),
    ("Consulting firm", "SEO · UI/UX", "Our website gets visitors but no enquiries.", "Review the site: clearer service pages, strong calls to action and a short contact form.", "Visitors need a clear reason and an easy way to get in touch."),
    ("Gym", "Landing page · Automation", "We run Instagram ads, but few people sign up.", "A landing page for the ad offer with one form, connected to WhatsApp follow-up.", "A focused page turns more ad clicks into leads, and quick follow-up wins them."),
    ("Hospital", "AI voice agent", "Our reception spends hours answering the same calls.", "An AI voice agent or chatbot for timings, directions and booking — with staff for medical questions.", "Routine calls are handled instantly; receptionists help patients in person."),
    ("Startup", "Code rescue · QA", "Our app keeps crashing and our developer has left.", "Code rescue and error fixing, testing, then ongoing maintenance.", "The app becomes stable, and someone is responsible for keeping it that way."),
    ("Bakery", "E-commerce · Automation", "Customers want to order cakes online.", "Online ordering with payments, delivery dates and WhatsApp confirmations.", "Orders come in any time, already paid, with fewer mistakes."),
    ("Manufacturer", "Automation · Integration", "Our team emails Excel sheets back and forth all day.", "An internal tool or automated workflow that connects the systems they use.", "No more copying and version mix-ups; everyone sees the same data."),
    ("Hotel", "AI · WhatsApp", "Guests keep asking about check-in, Wi-Fi and breakfast.", "A WhatsApp concierge chatbot with the hotel's information.", "Guests get instant answers; the front desk is free for real requests."),
    ("Pharmacy", "Software · Automation", "Customers message us to ask if a medicine is in stock.", "An online catalogue linked to stock, with automatic WhatsApp replies for common questions.", "Customers check availability themselves, and staff stop searching shelves for every message."),
    ("Courier business", "Software · Automation", "Customers keep calling to ask where their parcel is.", "A tracking page and automatic WhatsApp or SMS status updates.", "Customers see updates without calling, and the support team gets its time back."),
]

def scn_page(i, first=False):
    head = f'''<div class="concept-head" id="c4-1"><div class="tag"><span class="num-chip">4.1</span><span class="eyebrow">Practice</span></div><h2>23 customer scenarios</h2><p class="def">Read the customer's words, think of your own answer, then compare. These are <em>possible</em> recommendations — the NHB team confirms the final solution.</p></div>''' if first else '<div class="eyebrow">Customer scenarios · continued</div><div style="height:3mm"></div>'
    items = SC[i:i + (3 if first else 4)]
    start = i + 1
    return STYLE + head + "".join(scn(start + k, *it) for k, it in enumerate(items))

SCN_PAGES = [dict(page=scn_page(0, True), id="c4-1", no="4.1", toc="23 customer scenarios")]
i = 3
while i < len(SC):
    SCN_PAGES.append(dict(page=scn_page(i), no="", toc=None))
    i += 4

NOTES_PAGE = '''<style>.fld { border-bottom: 1px solid var(--line-strong); padding: 2.6mm 0 15mm; } .fld .ql { font-family: var(--mono); font-size: 8pt; letter-spacing: .09em; text-transform: uppercase; color: var(--muted); }</style>
<div class="concept-head" id="c4-2"><div class="tag"><span class="num-chip">4.2</span><span class="eyebrow">Template</span></div><h2>Customer conversation notes</h2><p class="def">Use this page in every first conversation. Write the customer's own words.</p></div>
<div class="cols-2" style="gap:0 8mm;">
<div class="fld"><div class="ql">Business name and type</div></div><div class="fld"><div class="ql">Contact person and phone</div></div>
<div class="fld"><div class="ql">How customers find them today</div></div><div class="fld"><div class="ql">What they use now (website, apps, Excel…)</div></div>
</div>
<div class="fld"><div class="ql">The main problem — in their own words</div><div style="height:8mm"></div></div>
<div class="fld"><div class="ql">What happens because of it (lost calls, wasted time, missed sales…)</div><div style="height:6mm"></div></div>
<div class="cols-2" style="gap:0 8mm;">
<div class="fld"><div class="ql">What they have tried</div></div><div class="fld"><div class="ql">Goal for the next 6 months</div></div>
<div class="fld"><div class="ql">Timeline they mentioned</div></div><div class="fld"><div class="ql">Who decides</div></div>
</div>
<div class="fld"><div class="ql">Possible NHB services (to confirm with the team)</div></div>
<div class="fld"><div class="ql">Agreed next step and date</div></div>'''

M = dict(
    id="10",
    kicker="Requirements",
    cover_title='Understanding Customer<br><span class="pixel-mark">Requirements</span>',
    cover_size=42,
    cover_sub="How to listen, find the real problem and match it to the right solution — with 23 real-life scenarios.",
    welcome_title='Listen first, <span class="pixel-mark">suggest</span> second.',
    welcome_lede="Business owners describe problems, not technology. Your job is to understand the problem — then connect it to the right solution.",
    welcome_body=[
        "This module brings the whole series together. You will learn how to find the real problem, understand requirements and spot opportunities.",
        "Then you will practise with 23 customer scenarios, and get a notes template to use in real conversations.",
    ],
    labels=["What is it?", "Why does it matter?", "How do you do it?", "How does it help the business?"],
    objectives=[
        "Find a customer's real problem", "Understand business requirements",
        "Tell if they need a website, software or automation", "Know the basic digital requirements",
        "Explain NHB's services in simple words", "Spot opportunities to help",
    ],
    chapters=[
        dict(no="01", title="Listening", title_short="Listening", sprite="dino", topics=[
            dict(id="c1-1", no="1.1", toc="Identify the problem", title="How to identify a customer's problem",
                 define="The real problem is what is hurting the business — not the product the customer asks for.",
                 q1="A customer may say \"I want an app\". The real problem may be \"customers can't book easily\".",
                 q2="If you solve the wrong problem, the customer wastes money and stays unhappy.",
                 q3="Ask open questions, listen, and keep asking \"why?\" until you reach the cause:",
                 notes=[("tip", "Talk less", "Listen more than you speak in the first meeting.")],
                 figure=(boxes([("They say", "\"I want an app.\"", "", "p"), ("Ask why", "\"What would it fix?\"", "", "m"), ("Real problem", "\"We miss bookings after 9 pm.\"", "", "y")], flow=True), "Asking \"why?\" leads from the request to the real problem."),
                 q4="The right solution, often simpler and cheaper — and a customer who trusts you.",
                 example=("Salon", "An owner asks for an app. The real problem is missed calls. Online booking fixes it."),
                 nhb="NHB's process starts with Discover: understanding the real problem before suggesting anything."),
            dict(id="c1-2", no="1.2", toc="Business requirements", title="How to understand business requirements",
                 define="Requirements are what the solution must do for the business to succeed.",
                 q1="For example: \"Patients must book online in under a minute\" or \"Staff must see today's orders on one screen\".",
                 q2="Clear requirements mean the NHB team can plan, estimate and build the right thing.",
                 q3="Collect the facts in five areas:",
                 notes=[("new", "Requirement", "Something the solution must do or have.")],
                 extra=table(["Area", "Ask about"], [["Goal", "What should improve? How will we know?"], ["Users", "Who will use it — customers, staff, both?"], ["Tasks", "What must they be able to do?"], ["Current tools", "Website, apps, Excel, WhatsApp, paper?"], ["Limits", "Timeline, budget comfort, who decides"]], ["24%", None]),
                 q4="Fewer surprises, accurate plans and a solution that fits.",
                 example=("Coaching institute", "Requirements: parents see marks; staff upload them once; fees remind automatically."),
                 nhb="Discovery and strategy work that turns needs into a clear plan."),
        ]),
        dict(no="02", title="Choosing the right solution", title_short="Choosing", sprite="saguaro", topics=[
            dict(id="c2-1", no="2.1", toc="Website, software or automation?", title="Website, software or automation?",
                 define="Most needs fall into one of three groups. Spotting which one helps you guide the conversation.",
                 q1="Being found and trusted → <strong>website</strong>. Managing work or data → <strong>software</strong>. Repeated tasks → <strong>automation</strong>.",
                 q2="Each solution costs different amounts and solves different problems.",
                 q3="Listen for clue words:",
                 notes=[("rem", "Often a mix", "Many businesses need two or three together.")],
                 extra=table(["If they say…", "They may need"], [["\"Nobody finds us\", \"We look unprofessional\"", "<strong>Website</strong> (+ SEO)"], ["\"We track it in Excel\", \"Data is everywhere\"", "<strong>Software</strong> (CRM, dashboard, ERP)"], ["\"We do the same thing all day\", \"We forget to follow up\"", "<strong>Automation</strong> (+ AI)"], ["\"Customers want to order or book\"", "<strong>Website + app</strong> or e-commerce"]], ["56%", None]),
                 q4="The customer gets the right solution first, and spends money wisely.",
                 example=("Clinic", "\"No one finds us\" → website. \"Patients forget visits\" → automation. Both together."),
                 nhb="NHB builds all three, and can help decide which comes first."),
            dict(id="c2-2", no="2.2", toc="Basic digital requirements", title="Basic digital requirements",
                 define="Almost every business needs a few digital basics before anything advanced.",
                 q1="A domain and website, a Google Business Profile, a business email and a WhatsApp number.",
                 q2="Without the basics, advanced tools don't help much.",
                 q3="Check which basics the business already has:",
                 notes=[("tip", "Start here", "If basics are missing, suggest fixing them first.")],
                 extra='<div class="card soft"><div class="eyebrow mb-2">Digital basics checklist</div>' + checklist(["Own domain name", "Mobile-friendly website", "Google Business Profile", "Business email address", "WhatsApp Business", "Online payments (UPI, cards)", "Social media profile", "Reviews from customers"]) + "</div>",
                 q4="A strong base that every future project can build on.",
                 example=("Small shop", "A shop has Instagram but no website or Google listing. Fixing those comes first."),
                 nhb="Websites, SEO and setup of the digital basics, where in scope."),
        ]),
        dict(no="03", title="Talking about NHB", title_short="Talking", sprite="dinoRun", topics=[
            dict(id="c3-1", no="3.1", toc="Explaining NHB simply", title="How to explain NHB's services simply",
                 define="Explain each service by what it does for the business — not by technical names.",
                 q1="Say \"We help customers find you on Google\", not \"We do technical SEO\".",
                 q2="Owners decide based on results they understand.",
                 q3="Use one simple sentence per service:",
                 notes=[("rem", "No promises", "Never promise prices, dates or rankings.")],
                 extra=table(["Service", "Say it simply"], [["Website development", "\"A website that brings you enquiries.\""], ["Custom software", "\"A system built around how you work.\""], ["SEO", "\"Help people find you on Google.\""], ["AI and automation", "\"Let software do the repeated work.\""], ["Testing and security", "\"We check it works and is safe.\""], ["Maintenance", "\"We keep it running and updated.\""]], ["38%", None]),
                 q4="Owners understand quickly, trust you, and are more likely to take the next step.",
                 example=("Restaurant", "\"We can make sure people searching for food nearby find you and can book a table.\""),
                 nhb="Module 09 explains each NHB service in full."),
            dict(id="c3-2", no="3.2", toc="Spotting opportunities", title="How to identify potential opportunities",
                 define="An opportunity is a problem NHB could solve that the customer hasn't asked about yet.",
                 q1="While talking about one need, you may notice others — like no Google listing, or manual work.",
                 q2="Helping with the whole picture creates more value for the customer.",
                 q3="Watch for these signs, and note them for the NHB team:",
                 notes=[("tip", "Be helpful, not pushy", "Mention it as an idea, not a sales pitch.")],
                 extra='<div class="card soft"><div class="eyebrow mb-2">Signs of an opportunity</div>' + checklist(["Website doesn't work on phones", "Not on Google Maps", "\"Not secure\" warning", "Staff copy data by hand", "Leads followed up late", "Same questions all day", "Old, unmaintained software", "Inconsistent branding"]) + "</div>",
                 q4="The customer gets more complete help, and NHB builds a long-term relationship.",
                 example=("Hospital", "Asked about a website redesign, you notice reception answers the same calls all day — an automation opportunity."),
                 nhb="A long-term partner across website, software, AI, cloud and support."),
        ]),
        dict(no="04", title="Practice", title_short="Practice", sprite="sun", topics=SCN_PAGES + [dict(page=NOTES_PAGE, id="c4-2", no="4.2", toc="Conversation notes template")]),
    ],
    keywords=[
        ("Discovery", "Learning about a customer's business and problem."), ("Requirement", "Something a solution must do."), ("Real problem", "What actually hurts the business."),
        ("Opportunity", "A problem the customer hasn't asked about yet."), ("Scope", "The agreed list of what will be built."), ("Open question", "A question that can't be answered with yes or no."),
        ("Stakeholder", "Anyone affected by or deciding on a project."), ("Digital basics", "Domain, website, Google listing, email, WhatsApp."), ("Lead", "An interested potential customer."),
        ("Follow-up", "Contacting someone again."), ("Recommendation", "A suggested solution."), ("Goal", "What the business wants to improve."),
        ("Pain point", "A problem that costs the business time or money."), ("Next step", "The agreed action after a meeting."),
    ],
    revision=[
        "Find the <strong>real problem</strong>: keep asking \"why?\".",
        "Collect <strong>requirements</strong>: goal, users, tasks, current tools, limits.",
        "Found and trusted → <strong>website</strong>. Managing work → <strong>software</strong>. Repeated tasks → <strong>automation</strong>.",
        "Check the <strong>digital basics</strong> first.",
        "Explain services by <strong>results</strong>, in simple words.",
        "Spot <strong>opportunities</strong>, note them, and pass everything to the NHB team. Never promise prices or dates.",
    ],
    faqs=[
        ("What if I don't know the answer?", "Say so honestly, write down the question and promise to come back after checking with the team."),
        ("What if the customer insists on an app?", "Ask what it should fix. Share options, and let the NHB team recommend."),
        ("Should I talk about budget?", "You can ask if they have a range in mind, but don't quote prices yourself."),
        ("How many questions should I ask?", "Enough to understand the problem. The notes template is a good guide."),
    ],
    quiz=[
        dict(q="A customer says \"I want an app\". What should you do first?", opts=["Promise an app", "Ask what the app should fix", "Quote a price"], cols=1, a="B", why="Find the real problem first."),
        dict(q="\"We track everything in Excel and lose data.\" They may need…", opts=["Software", "A logo", "A brochure"], cols=3, a="A", why="A system like a CRM, dashboard or ERP."),
        dict(q="\"Nobody finds us on Google.\" Which services fit?", opts=["Website and SEO", "Load testing", "ERP"], cols=3, a="A", why="Visibility needs a good website and SEO."),
        dict(q="Which is a digital basic?", opts=["Google Business Profile", "Multi-agent AI", "Pen testing"], cols=1, a="A", why="It's a free listing every local business should have."),
        dict(q="\"We send the same WhatsApp replies all day.\" They may need…", opts=["Automation", "Branding", "Hosting"], cols=3, a="A", why="A chatbot or automated replies."),
        dict(q="True or false: you should quote prices during the first meeting.", tf=True, a="F", why="The NHB team confirms options and costs."),
        dict(q="True or false: one business can need a website, software and automation.", tf=True, a="T", why="Many need a mix."),
        dict(q="A school owner says: \"Parents call all day asking about fees.\" What would you suggest, and why?", a="—", why="A parent portal or fee details online, plus automatic fee reminders — fewer calls, faster payment."),
        dict(q="While discussing a website, you notice a shop has no Google listing. What do you do?", a="—", why="Mention it as a helpful idea, note it as an opportunity, and pass it to the NHB team."),
    ],
    summary_lede="You can now listen for the real problem, collect requirements, and connect a customer's needs to the right NHB service.",
    summary_points=["Finding the real problem", "Understanding business requirements", "Website, software or automation — and the digital basics", "Explaining NHB simply and spotting opportunities", "23 scenarios and a notes template"],
    next_label="Series complete",
    next=("You've finished the series", "Go back to any module when you need it. The Master Index lists every module and what it covers."),
)
