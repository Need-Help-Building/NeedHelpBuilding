from gen import boxes, tree, hub, table, checklist

def sitemap_page(id_, no, title, define, root, children, why, cap, purposes=()):
    return f'''<div class="concept-head" id="{id_}"><div class="tag"><span class="num-chip">{no}</span><span class="eyebrow">Sitemaps</span></div><h2>{title}</h2><p class="def">{define}</p></div>
<div class="figure"><div class="fig-body" style="padding:4mm">{tree(root, children, W=600)}</div><div class="fig-cap"><span class="n">Fig {{FIG}}</span>{cap}</div></div>
{table(["Main page", "What it does for the visitor"], [list(r) for r in purposes], ["26%", None], cls="mt-4")}
<div class="spacer"></div>
<div class="card soft mt-3"><div class="eyebrow mb-2">Why this structure works</div><ul class="list small">{"".join(f"<li>{w}</li>" for w in why)}</ul></div>'''

REST = sitemap_page("c2-3", "2.3", "Sitemap: a restaurant", "A restaurant's visitors want three things fast: the menu, the location and a way to book or order.",
    "Home · spiceroutekitchen.com", [
        ("Menu", ["Starters", "Main course", "Desserts", "Drinks"]),
        ("About", ["Our story", "The chef"]),
        ("Gallery", ["Food", "Interior"]),
        ("Book a table", ["Reservations", "Private events"]),
        ("Order online", ["Delivery", "Takeaway"]),
        ("Contact", ["Map", "Timings", "Phone"]),
    ], ["The <strong>menu</strong> comes first — it is the most visited page.", "<strong>Book</strong> and <strong>Order</strong> are top-level pages, one tap away.", "<strong>Contact</strong> holds the map and timings people ask about most."],
    "A visual sitemap for a restaurant website.",
    [("Menu", "Shows dishes and prices"), ("About", "Tells the restaurant's story"), ("Gallery", "Shows the food and the place"), ("Book a table", "Takes reservations"), ("Order online", "Takes delivery and takeaway orders"), ("Contact", "Map, timings and phone")])

HOSP = sitemap_page("c2-4", "2.4", "Sitemap: a hospital", "A hospital website must help patients find the right doctor, book quickly and get help in an emergency.",
    "Home · citycare.in", [
        ("About", ["Our story", "Facilities", "Leadership"]),
        ("Departments", ["Cardiology", "Orthopaedics", "Paediatrics", "Gynaecology"]),
        ("Doctors", ["Find a doctor", "Doctor profiles"]),
        ("Patients", ["Book appointment", "Lab reports", "Insurance", "Health packages"]),
        ("Emergency", ["24/7 helpline", "Ambulance"]),
        ("Contact", ["Directions", "Careers"]),
    ], ["Each <strong>department</strong> has its own page, so it can be found on Google.", "<strong>Patients</strong> groups everything a patient needs to do.", "<strong>Emergency</strong> is never more than one click away."],
    "A visual sitemap for a hospital website.",
    [("About", "Builds trust in the hospital"), ("Departments", "Explains each speciality"), ("Doctors", "Helps patients choose a doctor"), ("Patients", "Booking, reports and insurance"), ("Emergency", "Gets urgent help fast"), ("Contact", "Directions and jobs")])

CORP = sitemap_page("c2-5", "2.5", "Sitemap: a corporate business", "A company website must explain what it does, prove it can be trusted, and make it easy to get in touch.",
    "Home · company.com", [
        ("About", ["Company", "Leadership", "Values"]),
        ("Services", ["Service A", "Service B", "Service C"]),
        ("Industries", ["Retail", "Healthcare", "Education"]),
        ("Case studies", ["Client stories", "Results"]),
        ("Blog", ["Articles", "News"]),
        ("Contact", ["Enquiry form", "Careers", "Offices"]),
    ], ["Each <strong>service</strong> gets a page, explaining it clearly.", "<strong>Case studies</strong> prove the company has done the work before.", "A <strong>blog</strong> brings visitors from Google over time."],
    "A visual sitemap for a corporate website.",
    [("About", "Who the company is"), ("Services", "What it offers"), ("Industries", "Who it works with"), ("Case studies", "Proof of past work"), ("Blog", "Useful articles and news"), ("Contact", "Enquiries, jobs and offices")])

HEADER_SVG = '''<svg viewBox="0 0 680 120" style="max-height:28mm; margin:0 auto">
<rect x="2" y="30" width="676" height="56" fill="#fff" stroke="#171717" stroke-width="1.6"/>
<rect x="20" y="46" width="70" height="24" fill="#171717"/><text x="55" y="63" text-anchor="middle" style="font-size:11px; fill:#ffd000; font-weight:700">LOGO</text>
<text x="230" y="63" style="font-size:13px">Home   Menu   About   Gallery   Contact</text>
<rect x="560" y="44" width="104" height="28" fill="#ffd000" stroke="#171717"/><text x="612" y="63" text-anchor="middle" style="font-size:12px; font-weight:600">Book a table</text>
<g class="arc"><rect x="44" y="2" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="55" y="18" text-anchor="middle">1</text>
<rect x="320" y="2" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="331" y="18" text-anchor="middle">2</text>
<rect x="601" y="2" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="612" y="18" text-anchor="middle">3</text></g>
<g stroke="#171717"><line x1="55" y1="24" x2="55" y2="46"/><line x1="331" y1="24" x2="331" y2="50"/><line x1="612" y1="24" x2="612" y2="44"/></g>
<text x="55" y="110" text-anchor="middle" class="lbl">Logo</text><text x="331" y="110" text-anchor="middle" class="lbl">Menu (navigation)</text><text x="612" y="110" text-anchor="middle" class="lbl">Main button</text>
</svg>'''

FOOTER_SVG = '''<svg viewBox="0 0 680 140" style="max-height:32mm; margin:0 auto">
<rect x="2" y="2" width="676" height="136" fill="#171717"/>
<g style="font-size:12px; fill:#f5f3ed"><text x="24" y="30" style="font-weight:700; fill:#ffd000">Spice Route</text><text x="24" y="52">12 Market Road</text><text x="24" y="70">+91 00000 00000</text><text x="24" y="88">Open daily 11–11</text>
<text x="210" y="30" style="font-weight:700; fill:#ffd000">Pages</text><text x="210" y="52">Menu</text><text x="210" y="70">About</text><text x="210" y="88">Gallery</text>
<text x="370" y="30" style="font-weight:700; fill:#ffd000">Help</text><text x="370" y="52">FAQ</text><text x="370" y="70">Privacy policy</text><text x="370" y="88">Terms</text>
<text x="530" y="30" style="font-weight:700; fill:#ffd000">Follow us</text><text x="530" y="52">Instagram</text><text x="530" y="70">WhatsApp</text></g>
<line x1="24" y1="108" x2="656" y2="108" stroke="#3a3936"/><text x="24" y="128" style="font-size:11px; fill:#8c887f">© 2026 Spice Route Kitchen</text>
</svg>'''

FORM_SVG = '''<svg viewBox="0 0 680 220" style="max-height:46mm; margin:0 auto">
<rect x="170" y="2" width="340" height="216" fill="#fff" stroke="#171717" stroke-width="1.6"/>
<text x="190" y="30" style="font-size:15px; font-weight:700">Book an appointment</text>
<g style="font-size:11px; fill:#5f5c55"><text x="190" y="54">Name</text><text x="190" y="96">Phone</text><text x="190" y="138">Department</text></g>
<g fill="#fbfaf6" stroke="#cdc9bd"><rect x="190" y="60" width="300" height="24"/><rect x="190" y="102" width="300" height="24"/><rect x="190" y="144" width="300" height="24"/></g>
<text x="470" y="161" style="font-size:11px">▾</text>
<rect x="190" y="180" width="140" height="28" fill="#ffd000" stroke="#171717"/><text x="260" y="199" text-anchor="middle" style="font-size:12px; font-weight:600">Request a call</text>
</svg>'''

CTA_SVG = '''<svg viewBox="0 0 680 110" style="max-height:26mm; margin:0 auto">
<text x="160" y="20" text-anchor="middle" class="mono">Weak</text><text x="510" y="20" text-anchor="middle" class="mono" style="fill:#171717">Strong</text>
<rect x="90" y="34" width="140" height="34" fill="#fff" stroke="#cdc9bd"/><text x="160" y="56" text-anchor="middle" style="font-size:13px; fill:#8c887f">Submit</text>
<rect x="420" y="30" width="180" height="42" fill="#ffd000" stroke="#171717" stroke-width="1.6"/><text x="510" y="56" text-anchor="middle" style="font-size:14px; font-weight:700">Book my free trial</text>
<text x="160" y="96" text-anchor="middle" class="sub">vague, easy to miss</text><text x="510" y="96" text-anchor="middle" class="sub">clear action, stands out</text>
</svg>'''

WIRE_SVG = '''<svg viewBox="0 0 680 230" style="max-height:50mm; margin:0 auto">
<rect x="20" y="4" width="290" height="200" fill="#fff" stroke="#171717" stroke-width="1.5"/>
<g fill="#e3e0d7"><rect x="34" y="16" width="50" height="14"/><rect x="200" y="18" width="96" height="10"/><rect x="34" y="44" width="262" height="60"/><rect x="34" y="114" width="80" height="50"/><rect x="125" y="114" width="80" height="50"/><rect x="216" y="114" width="80" height="50"/><rect x="34" y="174" width="262" height="20"/></g>
<g stroke="#b8b8b8"><line x1="34" y1="44" x2="296" y2="104"/><line x1="296" y1="44" x2="34" y2="104"/></g>
<rect x="370" y="4" width="290" height="200" fill="#fff" stroke="#171717" stroke-width="1.5"/>
<rect x="384" y="16" width="50" height="14" fill="#171717"/><text x="550" y="27" style="font-size:9px">Home  Menu  Contact</text>
<rect x="384" y="44" width="262" height="60" fill="#fff3b8"/><text x="396" y="70" style="font-size:14px; font-weight:700">Home-style food,</text><text x="396" y="88" style="font-size:14px; font-weight:700">made fresh daily.</text>
<g fill="#fbfaf6" stroke="#cdc9bd"><rect x="384" y="114" width="80" height="50"/><rect x="475" y="114" width="80" height="50"/><rect x="566" y="114" width="80" height="50"/></g>
<text x="390" y="134" style="font-size:9px">Menu</text><text x="481" y="134" style="font-size:9px">Hours</text><text x="572" y="134" style="font-size:9px">Find us</text>
<rect x="384" y="174" width="262" height="20" fill="#171717"/>
<text x="165" y="224" text-anchor="middle" class="lbl">Wireframe — layout only</text><text x="515" y="224" text-anchor="middle" class="lbl">Final design</text>
</svg>'''

RESP_SVG = '''<svg viewBox="0 0 680 170" style="max-height:38mm; margin:0 auto">
<rect x="10" y="10" width="300" height="140" fill="#fff" stroke="#171717" stroke-width="1.5"/><g fill="#e3e0d7"><rect x="24" y="22" width="272" height="40"/><rect x="24" y="72" width="84" height="60"/><rect x="118" y="72" width="84" height="60"/><rect x="212" y="72" width="84" height="60"/></g>
<rect x="360" y="20" width="130" height="130" rx="8" fill="#fff" stroke="#171717" stroke-width="1.5"/><g fill="#e3e0d7"><rect x="372" y="32" width="106" height="30"/><rect x="372" y="70" width="50" height="34"/><rect x="428" y="70" width="50" height="34"/><rect x="372" y="110" width="106" height="30"/></g>
<rect x="560" y="10" width="80" height="140" rx="10" fill="#fff" stroke="#171717" stroke-width="1.5"/><g fill="#e3e0d7"><rect x="570" y="24" width="60" height="22"/><rect x="570" y="52" width="60" height="22"/><rect x="570" y="80" width="60" height="22"/><rect x="570" y="108" width="60" height="22"/></g>
<text x="160" y="166" text-anchor="middle" class="lbl">Computer · 3 columns</text><text x="425" y="166" text-anchor="middle" class="lbl">Tablet · 2</text><text x="600" y="166" text-anchor="middle" class="lbl">Phone · 1</text>
</svg>'''

XML = '<pre style="font-family:var(--mono); font-size:9pt; line-height:1.5; background:var(--ink); color:#e9e6de; padding:4mm 5mm; white-space:pre-wrap;">&lt;url&gt;\n  &lt;loc&gt;https://citycare.in/doctors&lt;/loc&gt;\n  &lt;lastmod&gt;2026-11-01&lt;/lastmod&gt;\n&lt;/url&gt;</pre>'

M = dict(
    id="06",
    kicker="Planning",
    cover_title='Website Planning<br>and <span class="pixel-mark">Structure</span>',
    cover_size=46,
    cover_sub="Sitemaps, menus, landing pages and wireframes — how a website is planned before it is built.",
    welcome_title='Plan first, <span class="pixel-mark">build</span> second.',
    welcome_lede="A house needs a plan before building starts. A website is the same. Good planning saves time, money and confusion.",
    welcome_body=[
        "You will learn how websites are planned: sitemaps, page parts, landing pages, forms and wireframes.",
        "You will also see real sitemaps for a restaurant, a hospital and a corporate business.",
    ],
    objectives=[
        "Explain how website planning works", "Explain sitemaps — visual and XML",
        "Read sitemaps for three kinds of business", "Explain headers, footers and navigation",
        "Explain landing pages, calls to action and forms", "Explain wireframes and responsive design",
    ],
    chapters=[
        dict(no="01", title="How planning works", title_short="Planning", sprite="dino", topics=[
            dict(id="c1-1", no="1.1", toc="How website planning works", title="How website planning works",
                 define="Website planning means deciding a website's goals, pages, content and layout before it is built.",
                 q1="It is the blueprint for the website — like an architect's plan for a house.",
                 q2="Changing a finished website is slow and costly. Changing a plan is quick and cheap.",
                 q3="Planning usually follows these steps:",
                 notes=[("new", "Blueprint", "A detailed plan made before building.")],
                 figure=(boxes([("1", "Goals", "who and why", "ys"), ("2", "Sitemap", "and content", "p"), ("3", "Wireframe", "page layouts", "p"), ("4", "Design", "and build", "m"), ("5", "Test", "and launch", "l")], flow=True), "The five steps of planning and building a website."),
                 q4="The website is finished faster, costs less and actually meets the business's goals.",
                 example=("Clinic", "A clinic agrees its pages and booking flow first, so the build has no surprises."),
                 nhb="Planning, UI/UX design and building — from first goals to launch."),
            dict(id="c1-2", no="1.2", toc="Website content", title="What is website content?",
                 define="Website content is everything on the website: text, photos, videos, prices and documents.",
                 q1="Headlines, service descriptions, menus, team photos, reviews and FAQs are all content.",
                 q2="Design gets attention, but content answers the visitor's questions.",
                 q3="Plan what each page must say, gather photos and facts, and write in simple words:",
                 notes=[("tip", "Content is often late", "Ask clients early for photos and text — it often delays projects.")],
                 extra=table(["Type", "Examples"], [["Text", "Headlines, service details, FAQs"], ["Images", "Products, team, place, before/after"], ["Video", "Tour, how-to, testimonials"], ["Documents", "Brochures, menus, price lists (PDF)"]], ["24%", None]),
                 q4="Clear, useful content builds trust and helps the website appear on Google.",
                 example=("School", "A school adds real photos of classrooms and clear fee details. Parents call with fewer doubts."),
                 nhb="Planning content structure, and building websites with editable content."),
        ]),
        dict(no="02", title="Sitemaps", title_short="Sitemaps", sprite="saguaro", topics=[
            dict(id="c2-1", no="2.1", toc="What is a sitemap?", title="What is a sitemap?",
                 define="A sitemap is a map of all the pages in a website and how they connect.",
                 q1="It looks like a family tree: the homepage at the top, main pages below, and smaller pages under them.",
                 q2="It shows everyone what pages are needed, before any design or building starts.",
                 q3="List all the pages, group similar ones, and draw how they link:",
                 notes=[("new", "Page hierarchy", "The order of pages, from main to detailed.")],
                 figure=(tree("Home", [("About", ["Team"]), ("Services", ["Service A", "Service B"]), ("Contact", ["Form"])], max_h=50), "A simple sitemap. The next pages show real examples."),
                 q4="Everyone agrees on the pages early, and visitors find things easily.",
                 example=("Small business", "A bakery's sitemap has just five pages: Home, Cakes, Order, About, Contact."),
                 nhb="Sitemap planning as the first step of every website project."),
            dict(id="c2-2", no="2.2", toc="Why websites need sitemaps", title="Why do websites need sitemaps?",
                 define="Sitemaps help two groups: the people planning the website, and search engines reading it.",
                 q1="A visual sitemap helps the team plan. An XML sitemap helps Google find every page.",
                 q2="Without a plan, websites end up with missing, repeated or hard-to-find pages.",
                 q3="The team uses the sitemap to plan content, design and links. Search engines use it to find pages:",
                 notes=[("rem", "Two kinds", "Visual sitemaps are for people. XML sitemaps are for search engines. See 2.6.")],
                 extra='<div class="card soft"><div class="eyebrow mb-2">A sitemap helps to…</div>' + checklist(["Agree the pages with the client", "Estimate the work and cost", "Plan the menu (navigation)", "Make sure nothing is missing", "Avoid repeated pages", "Help Google find every page"]) + "</div>",
                 q4="Fewer surprises, a clear menu, and better visibility on Google.",
                 example=("Hospital", "The sitemap shows that \"Insurance\" was missing. It is added before design starts."),
                 nhb="Visual sitemaps during planning, and XML sitemaps on the websites NHB builds."),
            dict(page=REST, id="c2-3", no="2.3", toc="Sitemap: restaurant"),
            dict(page=HOSP, id="c2-4", no="2.4", toc="Sitemap: hospital"),
            dict(page=CORP, id="c2-5", no="2.5", toc="Sitemap: corporate business"),
            dict(id="c2-6", no="2.6", toc="Visual vs XML sitemap", title="Visual sitemap vs XML sitemap",
                 define="A visual sitemap is a drawing for people. An XML sitemap is a file for search engines.",
                 q1="They share a name but do different jobs, at different times.",
                 q2="People need a picture to plan. Search engines need a list of web addresses to read.",
                 q3="An XML sitemap is a simple list of page addresses, written in a computer format called XML:",
                 notes=[("new", "XML", "A text format computers can read easily.")],
                 extra=XML + table(["", "Visual sitemap", "XML sitemap"], [["For", "People planning the site", "Search engines like Google"], ["Looks like", "A tree diagram", "A list of web addresses in code"], ["When", "Before building", "After the website is live"]], ["18%", "38%", None], cls="mt-4"),
                 q4="Good planning and better search visibility.",
                 example=("Online store", "A store with 2,000 product pages uses an XML sitemap so Google finds them all."),
                 nhb="Both: visual sitemaps in planning, XML sitemaps as part of SEO setup."),
        ]),
        dict(no="03", title="Parts of a page", title_short="Page parts", sprite="dinoRun", topics=[
            dict(id="c3-1", no="3.1", toc="Header", title="What is a header?",
                 define="The header is the strip at the very top of every page.",
                 q1="It usually holds the logo, the main menu and one important button.",
                 q2="Visitors look at the top first. The header tells them where they are and where they can go.",
                 q3="It stays the same on every page, so visitors always know how to move around:",
                 notes=[("tip", "Sticky header", "Some headers stay visible while you scroll.")],
                 figure=(HEADER_SVG, "1 logo · 2 menu · 3 main button."),
                 q4="Visitors find pages easily, and the main action is always visible.",
                 example=("Restaurant", "The \"Book a table\" button in the header is on every page."),
                 nhb="Header and navigation design as part of UI/UX."),
            dict(id="c3-2", no="3.2", toc="Navigation", title="What is website navigation?",
                 define="Navigation is the menu and links that help visitors move around a website.",
                 q1="The main menu in the header, links in the footer, buttons and the ☰ menu on phones.",
                 q2="If visitors can't find something in a few seconds, they leave.",
                 q3="Navigation follows the sitemap. Main pages go in the menu, with short clear names:",
                 notes=[("tip", "Keep it short", "Aim for 5–7 menu items. Use the customer's words.")],
                 extra=table(["Good menu names", "Confusing menu names"], [["Menu", "Our Culinary Offerings"], ["Book a table", "Engage With Us"], ["Doctors", "Our Medical Professionals"], ["Contact", "Get In Touch Today"]], ["50%", None]),
                 q4="Visitors find what they need quickly — and are more likely to call, book or buy.",
                 example=("Hospital", "Changing \"Specialities\" to \"Departments\" helps patients find the right page."),
                 nhb="Navigation planned from the sitemap, tested on phones and computers."),
            dict(id="c3-3", no="3.3", toc="Footer", title="What is a footer?",
                 define="The footer is the section at the very bottom of every page.",
                 q1="It holds contact details, extra links, social media and legal pages like the privacy policy.",
                 q2="Visitors who scroll to the end often look there for contact details.",
                 q3="Like the header, it is the same on every page:",
                 notes=[("new", "Privacy policy", "A page explaining how a website uses people's data.")],
                 figure=(FOOTER_SVG, "A restaurant footer: details, pages, help links and social media."),
                 q4="Contact details are always easy to find, and the website looks complete.",
                 example=("Corporate", "A company lists all its office addresses in the footer."),
                 nhb="Footers designed as part of every website."),
        ]),
        dict(no="04", title="Pages that get results", title_short="Results", sprite="cactusPair", topics=[
            dict(id="c4-1", no="4.1", toc="Landing page", title="What is a landing page?",
                 define="A landing page is a single page made for one goal — usually for people arriving from an ad or campaign.",
                 q1="It has one message and one action, like \"Book a free trial\". There are few other links.",
                 q2="People clicking an ad want what the ad promised. A focused page gives them exactly that.",
                 q3="The ad links to the landing page. The page explains the offer and asks for one action:",
                 notes=[("new", "Campaign", "A planned set of marketing activities for one goal.")],
                 figure=(boxes([("1", "Ad", "\"Free gym trial\"", "p"), ("2", "Landing page", "one offer, one button", "ys"), ("3", "Form", "name and phone", "m"), ("4", "Lead", "gym calls back", "y")], flow=True), "How a landing page turns ad clicks into leads."),
                 q4="More enquiries from the same ad spend.",
                 example=("Coaching institute", "A landing page for \"Summer crash course\" with one form doubles sign-ups."),
                 nhb="Landing page design and development."),
            dict(id="c4-2", no="4.2", toc="Call to action", title="What is a Call to Action?",
                 define="A Call to Action (CTA) is a button or link that asks visitors to do something.",
                 q1="\"Book now\", \"Call us\", \"Order on WhatsApp\" and \"Download the app\" are CTAs.",
                 q2="Visitors need to be told clearly what to do next. Otherwise, they just leave.",
                 q3="A good CTA is clear, stands out and uses action words:",
                 notes=[("tip", "One main CTA", "Each page should have one main action.")],
                 figure=(CTA_SVG, "A weak and a strong call to action."),
                 q4="Clear CTAs turn more visitors into leads and customers.",
                 example=("Clothing shop", "Changing \"Submit\" to \"Order on WhatsApp\" brings more orders."),
                 nhb="UI/UX design that places clear calls to action."),
            dict(id="c4-3", no="4.3", toc="Contact form", title="What is a contact form?",
                 define="A contact form lets visitors send a message or request from the website.",
                 q1="Boxes for name, phone, email and message, with a button to send.",
                 q2="Not everyone wants to call. A form lets them reach out any time.",
                 q3="The visitor fills it in. The details are emailed to the business, or saved in a CRM:",
                 notes=[("tip", "Fewer boxes", "Ask only what you need. Long forms put people off.")],
                 figure=(FORM_SVG, "A short appointment form."),
                 q4="Captures leads 24/7 and keeps enquiries organised.",
                 example=("Hospital", "A short form lets patients request a call-back for appointments."),
                 nhb="Forms connected to email, CRM or WhatsApp through automation."),
        ]),
        dict(no="05", title="Design before building", title_short="Design", sprite="sun", topics=[
            dict(id="c5-1", no="5.1", toc="Wireframe", title="What is a wireframe?",
                 define="A wireframe is a simple sketch of a page's layout, made before the real design.",
                 q1="Grey boxes show where the logo, text, images and buttons will go. No colours or photos yet.",
                 q2="It is quick to change boxes. It is slow to change a finished design.",
                 q3="Designers sketch each important page, agree it with the client, then design it:",
                 notes=[("new", "Layout", "Where things are placed on a page.")],
                 figure=(WIRE_SVG, "A wireframe and the final design it turned into."),
                 q4="Saves time, avoids arguments about colours too early, and gets the layout right.",
                 example=("Startup", "A startup agrees its homepage wireframe in one meeting, then design starts."),
                 nhb="Wireframes and prototypes as part of UI/UX design."),
            dict(id="c5-2", no="5.2", toc="Responsive design", title="What is responsive design?",
                 define="Responsive design means a website's layout adjusts to fit any screen: computer, tablet or phone.",
                 q1="It is one website that rearranges itself — not separate websites for each device.",
                 q2="Visitors use many screen sizes. Most visits now come from phones.",
                 q3="The layout follows rules for each screen width. Columns stack on small screens:",
                 notes=[("rem", "Plan for phones", "Plan and check the phone layout first.")],
                 figure=(RESP_SVG, "One website on three screens."),
                 q4="Every visitor has a good experience, and Google prefers phone-friendly websites.",
                 example=("Restaurant", "The menu shows in three columns on a laptop and one column on a phone."),
                 nhb="Every NHB website is responsive and tested on different devices."),
        ]),
    ],
    keywords=[
        ("Blueprint", "A detailed plan made before building."), ("Call to action", "A button asking visitors to act."), ("Campaign", "Planned marketing for one goal."),
        ("Contact form", "Boxes to send a message from a website."), ("Content", "Text, images and videos on a site."), ("Footer", "The bottom section of every page."),
        ("Header", "The top strip of every page."), ("Landing page", "A one-goal page, often for ads."), ("Layout", "Where things sit on a page."),
        ("Navigation", "Menus and links to move around."), ("Page hierarchy", "Order of pages, main to detailed."), ("Privacy policy", "How a site uses people's data."),
        ("Responsive design", "Layout that fits any screen."), ("Sitemap", "A map of a website's pages."), ("Sticky header", "A header that stays on screen."),
        ("Visual sitemap", "A sitemap drawing for people."), ("Wireframe", "A simple layout sketch."), ("XML sitemap", "A page list for search engines."),
    ],
    revision=[
        "Plan first: <strong>goals → sitemap → wireframe → design → test</strong>.",
        "<strong>Visual sitemap</strong> is for people. <strong>XML sitemap</strong> is for search engines.",
        "<strong>Header</strong> on top, <strong>footer</strong> at the bottom, <strong>navigation</strong> to move around.",
        "<strong>Landing page</strong> = one goal. <strong>CTA</strong> = the action button.",
        "<strong>Contact forms</strong> should be short.",
        "<strong>Wireframe</strong> = layout sketch. <strong>Responsive</strong> = fits every screen.",
    ],
    faqs=[
        ("Who makes the sitemap?", "Usually the design team, together with the client, at the start of a project."),
        ("Does a small business need a sitemap?", "Yes, even a five-page site benefits from a simple plan."),
        ("Is a landing page the same as a homepage?", "No. A homepage serves everyone. A landing page has one goal, often for an ad."),
        ("Can we skip wireframes?", "For tiny sites, sometimes. For bigger sites, wireframes save time later."),
    ],
    quiz=[
        dict(q="A map of all the pages in a website is a…", opts=["Sitemap", "Footer", "Domain", "Logo"], a="A", why="Sitemaps show all pages and links."),
        dict(q="An XML sitemap is mainly for…", opts=["Customers", "Search engines", "Printers"], cols=3, a="B", why="It helps search engines find pages."),
        dict(q="\"Book my free trial\" is an example of a…", opts=["Footer", "Call to action", "Wireframe", "Domain"], a="B", why="It asks the visitor to act."),
        dict(q="A simple sketch of a page layout is a…", opts=["Wireframe", "Brochure", "Database"], cols=3, a="A", why="Wireframes show layout before design."),
        dict(q="The section at the bottom of every page is the…", opts=["Header", "Footer", "Hero", "Sitemap"], a="B", why="Footers hold contact details and links."),
        dict(q="True or false: a landing page should have many different goals.", tf=True, a="F", why="Landing pages focus on one goal."),
        dict(q="True or false: contact forms should ask only what is needed.", tf=True, a="T", why="Short forms get more replies."),
        dict(q="A hospital website has no clear way to book. What would you suggest?", a="—", why="Add a \"Book appointment\" CTA in the header and a short booking form."),
        dict(q="A gym runs Instagram ads that link to its homepage. What would improve results?", a="—", why="A landing page for the ad offer, with one clear form or button."),
    ],
    summary_lede="You can now explain how a website is planned, read a sitemap, and name the parts that make a page work.",
    summary_points=["How website planning works", "Visual and XML sitemaps, with three examples", "Headers, footers and navigation", "Landing pages, CTAs and contact forms", "Wireframes and responsive design"],
    next=("Understanding Website Infrastructure", "Servers, cloud, databases, security, SSL, APIs and maintenance — explained simply."),
)
