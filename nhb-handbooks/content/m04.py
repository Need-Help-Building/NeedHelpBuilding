from gen import boxes, tree, hub, table, checklist

CRM_SVG = '''<svg viewBox="0 0 680 250" style="max-height:48mm; margin:0 auto">
<rect x="2" y="2" width="676" height="246" fill="#fff" stroke="#171717" stroke-width="1.6"/>
<rect x="2" y="2" width="120" height="246" fill="#171717"/>
<text x="18" y="30" style="font-size:13px; font-weight:700; fill:#ffd000">CRM</text>
<g style="font-size:12px; fill:#f5f3ed"><text x="18" y="64">Dashboard</text><text x="18" y="88">Leads</text><text x="18" y="112">Customers</text><text x="18" y="136">Follow-ups</text><text x="18" y="160">Reports</text></g>
<rect x="10" y="50" width="104" height="20" fill="none" stroke="#ffd000"/>
<g stroke="#cdc9bd" fill="#fbfaf6"><rect x="138" y="16" width="160" height="62"/><rect x="310" y="16" width="160" height="62"/><rect x="482" y="16" width="182" height="62"/></g>
<text x="150" y="38" class="sub">New leads this week</text><text x="150" y="66" style="font-size:24px; font-weight:700">42</text>
<text x="322" y="38" class="sub">Follow-ups due today</text><text x="322" y="66" style="font-size:24px; font-weight:700">9</text>
<text x="494" y="38" class="sub">Won this month</text><text x="494" y="66" style="font-size:24px; font-weight:700">₹3.2L</text>
<text x="138" y="104" style="font-size:12px; font-weight:600">Sales pipeline</text>
<g font-size="11"><rect x="138" y="114" width="120" height="22" fill="#dce8f2"/><text x="146" y="129">New · 18</text>
<rect x="266" y="114" width="120" height="22" fill="#ead9e4"/><text x="274" y="129">Contacted · 12</text>
<rect x="394" y="114" width="120" height="22" fill="#fff3b8"/><text x="402" y="129">Quote sent · 7</text>
<rect x="522" y="114" width="142" height="22" fill="#ffd000"/><text x="530" y="129">Won · 5</text></g>
<text x="138" y="162" style="font-size:12px; font-weight:600">Recent leads</text>
<g font-size="11"><line x1="138" y1="170" x2="664" y2="170" stroke="#e3e0d7"/>
<text x="138" y="188">Priya Sharma</text><text x="300" y="188" fill="#5f5c55">Website form</text><text x="460" y="188" fill="#5f5c55">Call today</text>
<line x1="138" y1="196" x2="664" y2="196" stroke="#e3e0d7"/>
<text x="138" y="214">Rahul Verma</text><text x="300" y="214" fill="#5f5c55">WhatsApp</text><text x="460" y="214" fill="#5f5c55">Quote sent</text>
<line x1="138" y1="222" x2="664" y2="222" stroke="#e3e0d7"/>
<text x="138" y="240">Neha Gupta</text><text x="300" y="240" fill="#5f5c55">Instagram</text><text x="460" y="240" fill="#5f5c55">New</text></g>
</svg>'''

DASH_SVG = '''<svg viewBox="0 0 680 190" style="max-height:42mm; margin:0 auto">
<rect x="2" y="2" width="676" height="186" fill="#fff" stroke="#171717" stroke-width="1.6"/>
<text x="20" y="30" style="font-size:14px; font-weight:700">Restaurant — today</text>
<g stroke="#cdc9bd" fill="#fbfaf6"><rect x="20" y="44" width="150" height="56"/><rect x="182" y="44" width="150" height="56"/><rect x="344" y="44" width="150" height="56"/></g>
<text x="32" y="64" class="sub">Orders</text><text x="32" y="90" style="font-size:20px; font-weight:700">128</text>
<text x="194" y="64" class="sub">Sales</text><text x="194" y="90" style="font-size:20px; font-weight:700">₹46,500</text>
<text x="356" y="64" class="sub">Top dish</text><text x="356" y="90" style="font-size:16px; font-weight:700">Paneer tikka</text>
<g fill="#ffd000" stroke="#171717"><rect x="530" y="120" width="18" height="50"/><rect x="556" y="100" width="18" height="70"/><rect x="582" y="80" width="18" height="90"/><rect x="608" y="110" width="18" height="60"/><rect x="634" y="60" width="18" height="110"/></g>
<text x="520" y="64" class="sub">Orders by hour</text>
<text x="20" y="130" class="sub">Low stock: tomatoes, paneer</text><text x="20" y="152" class="sub">Tables free: 6 of 20</text>
</svg>'''

THREE = table(["", "Hospital", "Restaurant", "Retail shop"], [
    ["Website", "Doctors, departments, timings", "Menu, photos, location", "Products, offers, store map"],
    ["Web app", "Appointments, lab reports", "Table booking, online orders", "Online store and orders"],
    ["Mobile app", "Reminders, video consults", "Ordering and loyalty points", "Shopping and offers"],
    ["Dashboard", "Beds, patients, billing", "Sales, orders, stock", "Sales by product and store"],
    ["CRM", "Patient follow-ups", "Regular customers, offers", "Customer history, loyalty"],
    ["ERP", "Pharmacy, staff, accounts", "Kitchen stock, purchases", "Stock, suppliers, accounts"],
], ["18%", "27%", "27%", None])

THREE_PAGE = f'''<div class="concept-head" id="c5-2"><div class="tag"><span class="num-chip">5.2</span><span class="eyebrow">Examples</span></div><h2>Software in three businesses</h2><p class="def">The same types of software look different in a hospital, a restaurant and a shop. Here they are side by side.</p></div>
{THREE}
<div class="cols-3 mt-6" style="align-items:stretch;">
  <div class="card example"><span class="card-label">Hospital</span><p class="small">Patients book online, doctors see their day on a dashboard, and bills are made automatically.</p></div>
  <div class="card example"><span class="card-label">Restaurant</span><p class="small">Orders from tables, delivery apps and the counter all go to one screen in the kitchen.</p></div>
  <div class="card example"><span class="card-label">Retail shop</span><p class="small">When a shirt sells in the shop or online, stock updates everywhere at once.</p></div>
</div>
<div class="spacer"></div>
<div class="nhb-card mt-5"><div class="head"><span class="t">From NHB's own work</span><img src="logo-light.png" alt="NHB"></div><p class="small">NHB offers <strong>Hospital &amp; Clinic Software</strong> built around how each hospital already works, and is developing <strong>Table &amp; Thyme</strong>, a table-side digital menu for restaurants (currently a prototype).</p></div>'''

M = dict(
    id="04",
    kicker="Software",
    cover_title='Software and<br><span class="pixel-mark">Applications</span>',
    cover_size=50,
    cover_sub="Apps, dashboards, databases, CRM, ERP and online stores — and how they help a business run.",
    welcome_title='Software that <span class="pixel-mark">runs</span> a business.',
    welcome_lede="Behind every modern business is software: for billing, bookings, stock, customers and staff.",
    welcome_body=[
        "This module explains the main types of software a business uses, in simple words.",
        "We use three businesses throughout — a hospital, a restaurant and a retail shop — so you can see each idea in real life.",
    ],
    objectives=[
        "Explain software and applications", "Tell web apps and mobile apps apart",
        "Explain databases, dashboards and admin panels", "Explain CRM, ERP and e-commerce",
        "Compare SaaS and custom software", "Show how software helps a business",
    ],
    chapters=[
        dict(no="01", title="Software basics", title_short="Basics", sprite="dino", topics=[
            dict(id="c1-1", no="1.1", toc="Software", title="What is software?",
                 define="Software is a set of instructions that tells a computer or phone what to do.",
                 q1="You can't touch software. WhatsApp, Excel, a billing program and a website are all software.",
                 q2="Hardware alone can't do anything useful. Software gives it a job.",
                 q3="Developers write instructions in code. The device follows them when you tap or click:",
                 notes=[("new", "Code", "Instructions written in a language computers understand.")],
                 figure=(boxes([("1", "You act", "tap \"Print bill\"", "p"), ("2", "Software follows code", "adds items and tax", "m"), ("3", "Result", "bill is printed", "y")], flow=True), "Software turns your action into a result."),
                 q4="It does repeated work quickly and correctly, so people can focus on customers.",
                 example=("Retail shop", "Billing software adds prices and tax in a second — no calculator needed."),
                 nhb="Custom software development, built around how the business works."),
            dict(id="c1-2", no="1.2", toc="Application", title="What is an application?",
                 define="An application (app) is software made for one clear job — like chatting, billing or booking.",
                 q1="\"App\" is short for application. Calculator, Google Maps and Swiggy are apps.",
                 q2="People want simple tools for specific tasks, not one huge program for everything.",
                 q3="Apps run on phones, computers or in a browser. They come in three main types:",
                 notes=[("new", "App", "Short for application.")],
                 figure=(boxes([("Desktop app", "On a computer", "installed, like Excel", "p"), ("Web app", "In a browser", "nothing to install", "m"), ("Mobile app", "On a phone", "from an app store", "ys")]), "Three main types of applications."),
                 q4="The right app makes a task faster and easier for staff and customers.",
                 example=("Restaurant", "A restaurant uses one app for orders, one for staff shifts and one for accounts."),
                 nhb="Web apps, mobile apps and cross-platform apps."),
            dict(id="c1-3", no="1.3", toc="Web application", title="What is a web application?",
                 define="A web application is an app you use in a browser, usually after logging in.",
                 q1="Gmail, online banking and a hospital's patient portal are web apps.",
                 q2="Nothing to install. It works on any device with a browser, and updates reach everyone at once.",
                 q3="The browser shows the screens. A server does the work and stores data in a database.",
                 notes=[("new", "Login", "Signing in so the system knows who you are.")],
                 extra=table(["", "Website", "Web application"], [["Main job", "Share information", "Let users do tasks"], ["Login", "Usually no", "Usually yes"], ["Data", "Same for everyone", "Different for each user"]], ["24%", "38%", None]),
                 q4="Staff and customers can work from anywhere, on any device.",
                 example=("Hospital", "Patients log in to book appointments and download lab reports."),
                 nhb="Web application development: portals, booking systems and internal tools."),
            dict(id="c1-4", no="1.4", toc="Mobile application", title="What is a mobile application?",
                 define="A mobile application is an app you download and install on a phone.",
                 q1="It comes from the Google Play Store (Android) or Apple App Store (iPhone).",
                 q2="Some things are used every day, need alerts, or use the camera or location. Apps do this best.",
                 q3="The app lives on the phone and talks to a server over the internet:",
                 notes=[("new", "Cross-platform", "One app built to work on both Android and iPhone.")],
                 figure=(boxes([("Phone", "The app", "screens and buttons", "ys"), ("Internet", "Sends requests", "and gets answers", "p"), ("Server", "Does the work", "and stores data", "m")], flow=True), "A mobile app talks to a server."),
                 q4="Keeps customers close: one tap to order, plus reminders and offers.",
                 example=("Restaurant", "A café's app lets regulars order ahead and collect loyalty points."),
                 nhb="Mobile and cross-platform app development."),
        ]),
        dict(no="02", title="Inside an app", title_short="Inside an app", sprite="saguaro", topics=[
            dict(id="c2-1", no="2.1", toc="Database", title="What is a database?",
                 define="A database is an organised store of information that apps can save and find quickly.",
                 q1="Think of a very powerful, very fast spreadsheet that never gets lost.",
                 q2="Apps must remember things: customers, orders, stock, appointments.",
                 q3="Information is stored in tables, with rows and columns. The app reads and writes it:",
                 notes=[("new", "Record", "One row of information, like one customer.")],
                 extra=table(["Patient ID", "Name", "Doctor", "Next visit"], [["P-1021", "Asha Singh", "Dr. Mehta", "12 Dec"], ["P-1022", "Ravi Kumar", "Dr. Iyer", "14 Dec"], ["P-1023", "Meera Das", "Dr. Mehta", "15 Dec"]]),
                 q4="Information is safe, in one place, and found in seconds.",
                 example=("Hospital", "A doctor types a patient's ID and sees all past visits and reports instantly."),
                 nhb="Database design and backend engineering."),
            dict(id="c2-2", no="2.2", toc="Dashboard", title="What is a dashboard?",
                 define="A dashboard is a screen that shows the most important numbers at a glance.",
                 q1="Like a car's dashboard shows speed and fuel, a business dashboard shows sales, orders and stock.",
                 q2="Owners are busy. They need the key facts quickly, not long reports.",
                 q3="It reads data from the database and shows it as numbers and charts:",
                 notes=[("new", "Chart", "A picture of numbers, like bars or lines.")],
                 figure=(DASH_SVG, "A simple restaurant dashboard."),
                 q4="Faster, better decisions — like ordering stock before it runs out.",
                 example=("Retail shop", "The owner sees which products sell most each week and orders more."),
                 nhb="Business dashboard development."),
            dict(id="c2-3", no="2.3", toc="Admin panel", title="What is an admin panel?",
                 define="An admin panel is the private, behind-the-scenes area where a business manages its website or app.",
                 q1="Customers never see it. Staff log in to add products, change prices or see orders.",
                 q2="Businesses must update their website or app without calling a developer every time.",
                 q3="Staff log in, make changes in simple forms, and the website updates:",
                 notes=[("new", "Admin", "Short for administrator — the person who manages the system.")],
                 figure=(boxes([("1", "Staff log in", "to the admin panel", "p"), ("2", "Make a change", "e.g. new price", "m"), ("3", "Website updates", "customers see it", "y")], flow=True), "How an admin panel updates a website."),
                 q4="Saves time and money. Staff stay in control of their own content.",
                 example=("Restaurant", "The manager marks \"Biryani — sold out\" in the admin panel. The online menu updates."),
                 nhb="Admin panels built into the websites and apps NHB makes."),
        ]),
        dict(no="03", title="Business systems", title_short="Systems", sprite="dinoRun", topics=[
            dict(id="c3-1", no="3.1", toc="CRM", title="What is CRM?",
                 define="CRM (customer relationship management) is software that keeps track of customers and leads.",
                 q1="It stores every customer's details, past orders, calls and messages in one place.",
                 q2="Without it, leads are lost in notebooks and phones, and follow-ups are forgotten.",
                 q3="Leads come in, sales staff update their status, and the CRM reminds them what to do next:",
                 notes=[("new", "Pipeline", "The stages a lead moves through until they buy.")],
                 figure=(CRM_SVG, "A simple CRM dashboard: leads, follow-ups and the sales pipeline."),
                 q4="More sales, because no lead or follow-up is forgotten.",
                 example=("Retail shop", "A furniture shop sees who asked for a sofa quote last week and calls them back."),
                 nhb="Custom CRM development and CRM automation."),
            dict(id="c3-2", no="3.2", toc="ERP", title="What is ERP?",
                 define="ERP (enterprise resource planning) is software that connects a business's main departments in one system.",
                 q1="It joins stock, purchases, sales, accounts and staff — so everyone sees the same numbers.",
                 q2="When each team uses its own spreadsheet, numbers don't match and work is repeated.",
                 q3="Each department works in its own part, but all share one database:",
                 notes=[("new", "Department", "A team in a business, like accounts or sales.")],
                 figure=(hub("ERP", "one shared system", ["Stock", "Purchases", "Sales", "Accounts", "Staff", "Reports"], max_h=40), "An ERP connects the main parts of a business."),
                 q4="Less double work, fewer mistakes, and a clear view of the whole business.",
                 example=("Restaurant chain", "When a branch uses paneer, stock drops and a purchase order is suggested."),
                 nhb="ERP development and implementation."),
            dict(id="c3-3", no="3.3", toc="E-commerce", title="What is e-commerce?",
                 define="E-commerce means buying and selling online.",
                 q1="An online store where customers browse products, add to cart and pay.",
                 q2="Customers want to shop any time, from anywhere. Shops want to sell beyond their street.",
                 q3="The store shows products, takes payment through a payment gateway, and sends orders to the business:",
                 notes=[("new", "Payment gateway", "A safe service that takes card or UPI payments online.")],
                 figure=(boxes([("1", "Browse", "products", "p"), ("2", "Cart", "choose items", "p"), ("3", "Pay", "card or UPI", "m"), ("4", "Order", "packed", "p"), ("5", "Deliver", "to the door", "y")], flow=True), "The steps of an online order."),
                 q4="More sales, beyond opening hours and beyond the local area.",
                 example=("Clothing shop", "Threads &amp; Co. opens an online store and gets orders from other cities."),
                 nhb="E-commerce development, including payments and order management."),
        ]),
        dict(no="04", title="Ways to get software", title_short="Buy or build", sprite="cactusPair", topics=[
            dict(id="c4-1", no="4.1", toc="SaaS", title="What is SaaS?",
                 define="SaaS (software as a service) is ready-made software you rent online, usually monthly.",
                 q1="Nothing to install. You log in and pay a subscription. Zoom, Canva and many billing tools are SaaS.",
                 q2="Small businesses can use good software without building it themselves.",
                 q3="The company that makes it runs it on its servers. Customers pay to use it.",
                 notes=[("new", "Subscription", "A regular payment, monthly or yearly, to keep using something.")],
                 extra=table(["Good things", "Things to watch"], [["Quick to start", "Monthly cost never ends"], ["Low upfront cost", "May not fit the business exactly"], ["Updates included", "The business doesn't control it"]], ["50%", None]),
                 q4="A fast, cheap way to start using software.",
                 example=("Startup", "A new startup uses ready-made tools for email, accounts and design."),
                 nhb="SaaS product development for businesses that want to build their own."),
            dict(id="c4-2", no="4.2", toc="Custom software", title="What is custom software?",
                 define="Custom software is built specially for one business and the way it works.",
                 q1="Like a tailor-made suit instead of one off the shelf.",
                 q2="Ready-made software doesn't fit every business. Some need their own process, rules or features.",
                 q3="A team studies how the business works, then designs, builds, tests and launches the software:",
                 notes=[("tip", "Not always needed", "Sometimes ready-made software is enough. Ask before suggesting custom.")],
                 extra=table(["", "SaaS (ready-made)", "Custom software"], [["Fit", "General, for many businesses", "Exactly for one business"], ["Start", "Quick", "Takes time to build"], ["Cost", "Small monthly fee", "Larger upfront cost"], ["Control", "Owned by the provider", "Owned by the business (as agreed)"]], ["20%", "38%", None]),
                 q4="It fits the business perfectly and can grow with it.",
                 example=("Hospital", "A hospital needs its own billing and insurance rules, so it chooses custom software."),
                 nhb="Custom software development. NHB recommends custom software only when it is the right choice."),
        ]),
        dict(no="05", title="Why it matters", title_short="Benefits", sprite="sun", topics=[
            dict(id="c5-1", no="5.1", toc="How businesses benefit", title="How businesses benefit from software",
                 define="Good software saves time, reduces mistakes and helps a business grow.",
                 q1="It takes over repeated, boring work: adding, copying, reminding, searching.",
                 q2="Paper and manual work don't scale. Software lets a business serve more customers with the same team.",
                 q3="It works by putting information in one place and doing routine steps automatically:",
                 notes=[("rem", "Start with the problem", "Ask what slows the business down, then find the software that fixes it.")],
                 figure=(boxes([("Save", "Time", "less manual work", "ys"), ("Reduce", "Mistakes", "fewer wrong bills", "p"), ("See", "Clear numbers", "better decisions", "m"), ("Grow", "Scale up", "serve more customers", "l")]), "Four ways software helps a business."),
                 q4="Happier customers, calmer staff and more profit.",
                 example=("Retail shop", "With billing and stock software, a shop stops running out of popular sizes."),
                 nhb="Websites, apps and custom software — chosen to fix the business's real problems."),
            dict(page=THREE_PAGE, id="c5-2", no="5.2", toc="Software in three businesses"),
        ]),
    ],
    keywords=[
        ("Admin panel", "Private area to manage a website or app."), ("App", "Software for one clear job."), ("Chart", "A picture of numbers."),
        ("Code", "Instructions computers understand."), ("CRM", "Software to track customers and leads."), ("Cross-platform", "One app for Android and iPhone."),
        ("Custom software", "Software built for one business."), ("Dashboard", "Key numbers at a glance."), ("Database", "An organised store of information."),
        ("E-commerce", "Buying and selling online."), ("ERP", "One system for all departments."), ("Hardware", "The physical machine."),
        ("Login", "Signing in to a system."), ("Mobile app", "An app installed on a phone."), ("Payment gateway", "A safe way to take online payments."),
        ("Pipeline", "Stages a lead moves through."), ("Record", "One row of data."), ("SaaS", "Ready-made software you rent online."),
        ("Server", "A computer that runs apps and stores data."), ("Software", "Instructions that tell a device what to do."), ("Subscription", "A regular payment to keep using something."),
        ("Web app", "An app used in a browser."),
    ],
    revision=[
        "<strong>Software</strong> = instructions. <strong>App</strong> = software for one job.",
        "<strong>Web app</strong> = in a browser. <strong>Mobile app</strong> = installed on a phone.",
        "<strong>Database</strong> stores data. <strong>Dashboard</strong> shows it. <strong>Admin panel</strong> manages it.",
        "<strong>CRM</strong> tracks customers. <strong>ERP</strong> connects departments. <strong>E-commerce</strong> sells online.",
        "<strong>SaaS</strong> = rent ready-made. <strong>Custom</strong> = built for one business.",
        "Good software saves time, reduces mistakes and helps a business grow.",
    ],
    faqs=[
        ("Is an app the same as software?", "An app is a type of software made for one clear job."),
        ("Do small businesses need a CRM?", "If they get many enquiries and forget follow-ups, yes. Even a simple CRM helps."),
        ("Is custom software always better?", "No. If ready-made software fits well, it is often cheaper and faster."),
        ("Can a website and an app share data?", "Yes. Both can use the same server and database."),
    ],
    quiz=[
        dict(q="Software that tracks customers and leads is a…", opts=["CRM", "ERP", "Browser", "Printer"], a="A", why="CRM = customer relationship management."),
        dict(q="Where is information stored in an app?", opts=["Dashboard", "Database", "Logo"], cols=3, a="B", why="Databases store the app's information."),
        dict(q="Software you rent online with a monthly fee is…", opts=["Custom software", "SaaS", "Hardware", "A brochure"], a="B", why="SaaS = software as a service."),
        dict(q="Buying and selling online is called…", opts=["E-commerce", "ERP", "SEO"], cols=3, a="A", why="E-commerce means online trade."),
        dict(q="Staff change prices using the…", opts=["Admin panel", "Homepage", "App store", "Invoice"], a="A", why="The admin panel is the behind-the-scenes area."),
        dict(q="True or false: a web app needs to be installed from an app store.", tf=True, a="F", why="Web apps run in a browser."),
        dict(q="True or false: ERP connects departments like stock, sales and accounts.", tf=True, a="T", why="That is ERP's main job."),
        dict(q="A furniture shop forgets to call back people who asked for quotes. What would help?", a="—", why="A CRM that stores leads and reminds staff to follow up."),
        dict(q="A restaurant owner wants to see sales and stock every evening. What would you suggest?", a="—", why="A dashboard connected to billing and stock data."),
    ],
    summary_lede="You can now explain the main types of software a business uses, and how each one helps.",
    summary_points=["Software, apps, web apps and mobile apps", "Databases, dashboards and admin panels", "CRM, ERP and e-commerce", "SaaS vs custom software", "How software helps hospitals, restaurants and shops"],
    next=("AI and Business Automation", "AI, chatbots, AI agents, workflows and WhatsApp automation — how businesses save time."),
)
