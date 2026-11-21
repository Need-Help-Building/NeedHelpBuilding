from gen import boxes, tree, hub, table, checklist

ARCH = '''<svg viewBox="0 0 680 360">
<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#171717"/></marker></defs>
<!-- browser -->
<rect x="4" y="40" width="130" height="150" fill="#fff3b8" stroke="#171717" stroke-width="1.6"/>
<rect x="34" y="62" width="70" height="100" rx="8" fill="#fbfaf6" stroke="#171717" stroke-width="1.4"/><rect x="42" y="74" width="54" height="70" fill="#ffd000"/>
<text x="69" y="214" text-anchor="middle" class="lbl">Browser</text><text x="69" y="232" text-anchor="middle" class="sub">customer's phone</text>
<!-- internet -->
<rect x="190" y="70" width="110" height="90" fill="#fbfaf6" stroke="#171717" stroke-width="1.6"/>
<text x="245" y="108" text-anchor="middle" class="lbl">Internet</text><text x="245" y="128" text-anchor="middle" class="sub">+ DNS finds</text><text x="245" y="144" text-anchor="middle" class="sub">the server</text>
<!-- server -->
<rect x="356" y="40" width="140" height="150" fill="#171717"/>
<g fill="#ffd000"><rect x="372" y="60" width="10" height="10"/><rect x="372" y="96" width="10" height="10"/><rect x="372" y="132" width="10" height="10"/></g>
<g stroke="#3a3936"><line x1="356" y1="86" x2="496" y2="86"/><line x1="356" y1="122" x2="496" y2="122"/></g>
<text x="426" y="214" text-anchor="middle" class="lbl">Server</text><text x="426" y="232" text-anchor="middle" class="sub">runs the website's code</text>
<!-- database -->
<ellipse cx="610" cy="56" rx="56" ry="14" fill="#dce8f2" stroke="#171717" stroke-width="1.6"/>
<path d="M554 56 V160 A56 14 0 0 0 666 160 V56" fill="#dce8f2" stroke="#171717" stroke-width="1.6"/>
<path d="M554 92 A56 14 0 0 0 666 92 M554 126 A56 14 0 0 0 666 126" fill="none" stroke="#171717" stroke-width="1.2"/>
<text x="610" y="198" text-anchor="middle" class="lbl">Database</text><text x="610" y="216" text-anchor="middle" class="sub">stores the information</text>
<!-- arrows top (request) -->
<g stroke="#171717" stroke-width="1.6" marker-end="url(#ah)">
<line x1="138" y1="90" x2="184" y2="90"/><line x1="304" y1="90" x2="350" y2="90"/><line x1="500" y1="80" x2="548" y2="80"/>
<line x1="548" y1="140" x2="500" y2="140"/><line x1="350" y1="150" x2="304" y2="150"/><line x1="184" y1="150" x2="138" y2="150"/>
</g>
<g class="arc">
<rect x="150" y="62" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="161" y="78" text-anchor="middle">1</text>
<rect x="316" y="62" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="327" y="78" text-anchor="middle">2</text>
<rect x="513" y="52" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="524" y="68" text-anchor="middle">3</text>
<rect x="513" y="146" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="524" y="162" text-anchor="middle">4</text>
<rect x="316" y="156" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="327" y="172" text-anchor="middle">5</text>
<rect x="150" y="156" width="22" height="22" fill="#ffd000" stroke="#171717"/><text x="161" y="172" text-anchor="middle">6</text>
</g>
<!-- extras -->
<g stroke="#171717" stroke-width="1.3" stroke-dasharray="5 4" fill="none"><line x1="426" y1="240" x2="426" y2="282"/><line x1="610" y1="222" x2="610" y2="282"/></g>
<rect x="340" y="282" width="172" height="58" fill="#ead9e4" stroke="#171717" stroke-width="1.4"/><text x="426" y="306" text-anchor="middle" class="lbl">Other services</text><text x="426" y="326" text-anchor="middle" class="sub">payments, maps, SMS</text>
<rect x="540" y="282" width="136" height="58" fill="#fbfaf6" stroke="#171717" stroke-width="1.4"/><text x="608" y="306" text-anchor="middle" class="lbl">Backup copy</text><text x="608" y="326" text-anchor="middle" class="sub">saved every day</text>
<text x="436" y="266" class="mono" style="fill:#171717">via API</text>
<rect x="4" y="282" width="296" height="58" fill="#fbfaf6" stroke="#171717" stroke-width="1.4"/>
<g fill="#171717"><rect x="20" y="300" width="10" height="13"/></g><rect x="21" y="294" width="8" height="8" fill="none" stroke="#171717" stroke-width="1.6"/>
<text x="42" y="306" class="lbl">HTTPS protects every step</text><text x="42" y="326" class="sub">the padlock: SSL encryption</text>
</svg>'''

STEPS = table(["Step", "What happens"], [
    ["1", "The customer opens the website. The browser sends a request."],
    ["2", "DNS finds the right server, and the request reaches it."],
    ["3", "The server's code asks the database for information — say, today's menu."],
    ["4", "The database sends the information back."],
    ["5", "The server builds the page and sends it back over the internet."],
    ["6", "The browser shows the page. All of this takes about a second."],
], ["12%", None])

ARCH_PAGE = f'''<div class="concept-head" id="c1-4"><div class="tag"><span class="num-chip">1.4</span><span class="eyebrow">Big picture</span></div><h2>How a website works, end to end</h2><p class="def">Here is what happens in the second after a customer opens a website.</p></div>
<div class="figure"><div class="fig-body" style="padding:4mm">{ARCH}</div><div class="fig-cap"><span class="n">Fig {{FIG}}</span>From the browser to the server and database — and back.</div></div>
{STEPS.replace('class="tbl mt-3"', 'class="tbl mt-5"')}
<div class="spacer"></div>
<div class="nhb-card mt-5"><div class="head"><span class="t">Where NHB fits</span><img src="logo-light.png" alt="NHB"></div><p class="small">NHB can design and build each part of this picture: the website code on the server, the database, the cloud setup, APIs, HTTPS and backups.</p></div>'''

M = dict(
    id="07",
    kicker="Infrastructure",
    cover_title='Understanding Website<br><span class="pixel-mark">Infrastructure</span>',
    cover_size=42,
    cover_sub="Servers, cloud, security, backups and maintenance — what keeps a website running, explained without code.",
    welcome_title='What keeps a website <span class="pixel-mark">running</span>.',
    welcome_lede="Behind every website is infrastructure: the computers, connections and care that keep it fast, safe and online.",
    welcome_body=[
        "You will learn what servers, the cloud, databases, backups, security and APIs are — and why they matter to a business.",
        "Everything is explained as ideas. There is no programming in this module.",
    ],
    objectives=[
        "Explain servers, cloud computing and databases", "Describe how a website works end to end",
        "Explain website security, SSL and HTTPS", "Explain backups and why they matter",
        "Explain deployment and APIs", "Explain maintenance and reliable infrastructure",
    ],
    chapters=[
        dict(no="01", title="Where websites live", title_short="Where sites live", sprite="dino", topics=[
            dict(id="c1-1", no="1.1", toc="Server", title="What is a server?",
                 define="A server is a powerful computer that is always on and connected, so it can send websites and apps to people.",
                 q1="It \"serves\" information. When you open a website, a server somewhere sends it to you.",
                 q2="Websites must be available all day, every day. Normal computers switch off; servers don't.",
                 q3="Servers sit in data centres with backup power and fast internet. They answer thousands of requests:",
                 notes=[("new", "Request", "A message asking a server for something, like a page.")],
                 figure=(boxes([("Ask", "Many visitors", "send requests", "p"), ("Serve", "Server", "sends pages back", "k" if False else "ys"), ("Store", "Data centre", "power, cooling, internet", "m")], flow=True), "A server answering many visitors at once."),
                 q4="A good server keeps the website fast and online, even when many people visit.",
                 example=("Online store", "During a sale, the server handles thousands of shoppers at once."),
                 nhb="Setting up and managing servers as part of cloud infrastructure work."),
            dict(id="c1-2", no="1.2", toc="Cloud computing", title="What is cloud computing?",
                 define="Cloud computing means renting computing power and storage over the internet, instead of owning servers.",
                 q1="Companies like Amazon (AWS), Google and Microsoft own huge data centres and rent them out.",
                 q2="Buying and looking after your own servers is costly. The cloud lets you pay for what you use.",
                 q3="The business rents space and power. It can add more when busy and use less when quiet:",
                 notes=[("new", "Scaling", "Adding or removing computing power as needed.")],
                 extra=table(["", "Own servers", "Cloud"], [["Upfront cost", "High — buy machines", "Low — rent as needed"], ["Busy days", "May slow down", "Can add power quickly"], ["Upkeep", "Your own team", "Provider handles hardware"]], ["22%", "38%", None]),
                 q4="Lower cost, easy growth and strong reliability.",
                 example=("Startup", "A new app starts small on the cloud and grows as users join."),
                 nhb="Cloud infrastructure: setting up, moving to the cloud (migration) and scaling."),
            dict(id="c1-3", no="1.3", toc="Database", title="What is a database?",
                 define="A database is where a website or app stores its information in an organised way.",
                 q1="Customer details, orders, products, appointments and passwords (stored safely) live here.",
                 q2="Websites and apps must remember things — and find them quickly.",
                 q3="Information is kept in tables. The server's code saves and reads it when needed:",
                 notes=[("rem", "Precious", "The database is often the most valuable part. Protect it and back it up.")],
                 extra=table(["Order no.", "Customer", "Item", "Status"], [["1041", "Priya", "Blue kurta", "Delivered"], ["1042", "Arjun", "Sneakers", "Packed"], ["1043", "Meena", "Saree", "Paid"]]),
                 q4="Information is safe, organised and available in seconds.",
                 example=("Hospital", "A doctor sees a patient's full history in one search."),
                 nhb="Database design and backend engineering."),
            dict(page=ARCH_PAGE, id="c1-4", no="1.4", toc="How a website works"),
        ]),
        dict(no="02", title="Keeping it safe", title_short="Security", sprite="saguaro", topics=[
            dict(id="c2-1", no="2.1", toc="Website security", title="What is website security?",
                 define="Website security means protecting a website and its data from hackers, viruses and misuse.",
                 q1="It includes strong passwords, updates, safe code, firewalls and backups.",
                 q2="Hackers attack websites of every size to steal data, show spam or demand money.",
                 q3="Security works in layers — if one fails, others still protect the site:",
                 notes=[("new", "Hacker", "Someone who breaks into systems without permission."), ("new", "Firewall", "A filter that blocks harmful traffic.")],
                 figure=(boxes([("Lock", "HTTPS", "encrypts data", "ys"), ("Guard", "Firewall", "blocks attacks", "p"), ("Update", "Updates", "fix weak spots", "m"), ("Save", "Backups", "restore if hit", "l")]), "Layers of website security."),
                 q4="Protects customer data, the business's reputation and its income.",
                 example=("Clinic", "A clinic keeps software updated and uses strong passwords, so patient data stays private."),
                 nhb="Security built into projects, plus security testing and penetration testing."),
            dict(id="c2-2", no="2.2", toc="SSL", title="What is SSL?",
                 define="SSL is a security certificate that encrypts information travelling between a browser and a website.",
                 q1="It is like a sealed envelope for data. Today's version is called TLS, but most people still say SSL.",
                 q2="Without it, passwords and card numbers could be read by others on the network.",
                 q3="The website gets a certificate. The browser checks it, then both use a secret code to scramble data:",
                 notes=[("new", "Encrypt", "Scramble data so only the right receiver can read it.")],
                 figure=(boxes([("1", "Browser", "\"Are you real?\"", "p"), ("2", "Website", "shows its certificate", "m"), ("3", "Locked", "data is scrambled", "y")], flow=True), "How SSL sets up a secure connection."),
                 q4="Customers trust the site, and browsers don't show a \"Not secure\" warning.",
                 example=("Online store", "A shop adds SSL. The \"Not secure\" warning disappears and fewer people leave at checkout."),
                 nhb="SSL set up on websites NHB builds and deploys."),
            dict(id="c2-3", no="2.3", toc="HTTPS", title="What is HTTPS?",
                 define="HTTPS is the secure way a browser and website talk, using SSL. You see it as a padlock in the address bar.",
                 q1="The \"S\" means secure. https://needhelpbuilding.com is secure; plain http:// is not.",
                 q2="People enter private details online. HTTPS keeps them safe on the way.",
                 q3="When SSL is set up, the website loads over HTTPS and the browser shows a padlock:",
                 notes=[("tip", "Quick check", "Look for the padlock before entering any details.")],
                 extra=table(["", "HTTP", "HTTPS"], [["Data", "Sent as plain text", "Encrypted"], ["Browser shows", "\"Not secure\"", "A padlock"], ["Google", "Treated as less trustworthy", "Preferred"]], ["22%", "38%", None]),
                 q4="Safer customers, more trust, and better standing with Google.",
                 example=("School", "Parents pay fees online over HTTPS, so card details stay private."),
                 nhb="HTTPS on every website NHB deploys."),
            dict(id="c2-4", no="2.4", toc="Backup", title="What is a backup?",
                 define="A backup is a saved copy of a website and its data, kept somewhere safe.",
                 q1="If something goes wrong, the website can be restored from the copy.",
                 q2="Mistakes, hacks and failures happen. Without a backup, data can be lost for good.",
                 q3="Copies are made automatically — often daily — and stored in a different place:",
                 notes=[("new", "Restore", "Put a backup copy back to fix a problem.")],
                 figure=(boxes([("1", "Copy", "made every day", "p"), ("2", "Store", "in a separate place", "m"), ("3", "Restore", "if something breaks", "y")], flow=True), "How backups protect a business."),
                 q4="The business can recover quickly instead of losing orders, records or the whole website.",
                 example=("Hospital", "A server fails at night. The hospital system is restored from the morning's backup."),
                 nhb="Backups set up as part of hosting and maintenance."),
        ]),
        dict(no="03", title="Going live and connecting", title_short="Going live", sprite="dinoRun", topics=[
            dict(id="c3-1", no="3.1", toc="Deployment", title="What is deployment?",
                 define="Deployment means putting a website or app live on a server, so people can use it.",
                 q1="It moves the finished work from the developer's computer to the real server.",
                 q2="Work is built and tested privately first. Deployment makes it public.",
                 q3="Changes are tested on a preview copy first, then pushed live — often automatically:",
                 notes=[("new", "Preview / staging", "A private copy of the website for testing."), ("new", "CI/CD", "Tools that test and deploy changes automatically.")],
                 figure=(boxes([("1", "Build", "on a computer", "p"), ("2", "Test", "on a preview copy", "m"), ("3", "Deploy", "to the live server", "y")], flow=True), "From building to going live."),
                 q4="Updates go live safely and quickly, without breaking the website.",
                 example=("Restaurant", "A new menu page is checked on a preview link, then deployed in minutes."),
                 nhb="Deployment, CI/CD with preview builds, and DevOps."),
            dict(id="c3-2", no="3.2", toc="API", title="What is an API?",
                 define="An API is a way for two pieces of software to talk and share information.",
                 q1="Like a waiter: you order, the waiter tells the kitchen, and brings back your food.",
                 q2="Businesses use many services — payments, maps, SMS. APIs let them work together.",
                 q3="One app sends a request to another app's API and gets an answer back:",
                 notes=[("new", "Integration", "Connecting software through APIs.")],
                 figure=(boxes([("Ask", "Website", "\"Take ₹500 payment\"", "p"), ("API", "Payment service", "processes it", "m"), ("Reply", "Answer", "\"Payment successful\"", "y")], flow=True), "A website using a payment API."),
                 q4="Businesses can add payments, maps, messages and more without building them from scratch.",
                 example=("Food delivery", "The app shows live rider location using a maps API."),
                 nhb="API development and integrations between systems."),
        ]),
        dict(no="04", title="Keeping it running", title_short="Running", sprite="sun", topics=[
            dict(id="c4-1", no="4.1", toc="Website maintenance", title="What is website maintenance?",
                 define="Website maintenance is the ongoing care that keeps a website updated, safe and working.",
                 q1="Updating content, fixing bugs, installing security updates and checking backups.",
                 q2="Websites are not \"done\" at launch. Software ages, prices change and new threats appear.",
                 q3="A team checks the website regularly and fixes problems before customers notice:",
                 notes=[("new", "Bug", "A mistake in software that makes it behave wrongly.")],
                 extra='<div class="card soft"><div class="eyebrow mb-2">A typical maintenance checklist</div>' + checklist(["Install security updates", "Check backups work", "Fix broken links and bugs", "Update prices and content", "Check speed and uptime", "Renew domain and SSL"]) + "</div>",
                 q4="Fewer breakdowns, better security, and a website that keeps helping the business.",
                 example=("Coaching institute", "Monthly checks catch an expired form link before admission season."),
                 nhb="Maintenance and technical support for websites and apps NHB builds."),
            dict(id="c4-2", no="4.2", toc="Reliable infrastructure", title="Why businesses need reliable infrastructure",
                 define="Reliable infrastructure keeps a website fast, safe and online — every day.",
                 q1="It is the combination of good hosting, security, backups, monitoring and maintenance.",
                 q2="Every minute a website is down or slow, customers leave and money is lost.",
                 q3="Each part plays a role:",
                 notes=[("new", "Uptime", "The share of time a website is working."), ("new", "Monitoring", "Tools that alert the team if something breaks.")],
                 extra=table(["Part", "Protects against"], [["Good hosting / cloud", "Slow pages and crashes"], ["Security and HTTPS", "Hackers and data theft"], ["Backups", "Losing data for good"], ["Monitoring", "Problems going unnoticed"], ["Maintenance", "Old software and bugs"]], ["32%", None]),
                 q4="Customers trust the business, sales continue, and problems are fixed fast.",
                 example=("Hospital", "A hospital's booking system stays online 24/7 because it is monitored and backed up."),
                 nhb="Cloud infrastructure, deployment, security testing and ongoing support — together."),
        ]),
    ],
    keywords=[
        ("API", "A way for software to talk."), ("Backup", "A saved copy of data."), ("Bug", "A mistake in software."),
        ("CI/CD", "Automatic testing and deploying."), ("Cloud computing", "Renting computing power online."), ("Data centre", "A building full of servers."),
        ("Database", "Organised stored information."), ("Deployment", "Putting a website live."), ("Encrypt", "Scramble data so only the receiver can read it."),
        ("Firewall", "A filter that blocks attacks."), ("Hacker", "Someone who breaks in without permission."), ("HTTPS", "Secure website connection — the padlock."),
        ("Maintenance", "Ongoing care of a website."), ("Monitoring", "Alerts when something breaks."), ("Request", "Asking a server for something."),
        ("Restore", "Use a backup to fix a problem."), ("Scaling", "Adding or removing power as needed."), ("Server", "An always-on computer that serves websites."),
        ("SSL", "Certificate that encrypts data."), ("Staging", "A private copy for testing."), ("Uptime", "Time a website is working."),
    ],
    revision=[
        "<strong>Server</strong> = always-on computer. <strong>Cloud</strong> = renting servers online.",
        "<strong>Database</strong> stores information. The server reads and writes it.",
        "Browser → server → database → server → browser, in about a second.",
        "<strong>SSL</strong> encrypts data. <strong>HTTPS</strong> + padlock means the connection is secure.",
        "<strong>Backups</strong> let you restore. <strong>Deployment</strong> puts work live. <strong>APIs</strong> connect software.",
        "<strong>Maintenance</strong> and <strong>monitoring</strong> keep it all reliable.",
    ],
    faqs=[
        ("Is the cloud safe?", "Big cloud providers are very secure, but the website itself must still be set up and maintained safely."),
        ("Does a small website need backups?", "Yes. Losing even a small website or its enquiries can hurt a business."),
        ("Is SSL expensive?", "Basic SSL certificates are often free or low-cost, and are standard today."),
        ("Why pay for maintenance after launch?", "Software needs updates and fixes. Maintenance prevents bigger, costlier problems later."),
    ],
    quiz=[
        dict(q="An always-on computer that sends websites to people is a…", opts=["Server", "Browser", "Logo", "Brochure"], a="A", why="Servers serve websites."),
        dict(q="The padlock in the address bar means…", opts=["The site is secure (HTTPS)", "The site is closed", "The site is free"], cols=1, a="A", why="It shows an encrypted HTTPS connection."),
        dict(q="A saved copy of a website's data is a…", opts=["Backup", "Bug", "Domain"], cols=3, a="A", why="Backups let you restore."),
        dict(q="Putting a finished website live is called…", opts=["Deployment", "Branding", "Ranking", "Printing"], a="A", why="Deployment makes it public."),
        dict(q="Software talking to other software uses an…", opts=["API", "SSL", "SEO"], cols=3, a="A", why="APIs let systems share information."),
        dict(q="True or false: a website is finished forever once it launches.", tf=True, a="F", why="It needs ongoing maintenance."),
        dict(q="True or false: cloud computing lets a business add power when it gets busy.", tf=True, a="T", why="That is called scaling."),
        dict(q="A shop's website shows \"Not secure\". What is missing, and why does it matter?", a="—", why="SSL/HTTPS. Without it, data isn't encrypted and customers may leave."),
        dict(q="A website was hacked and all data was lost. What should have been in place?", a="—", why="Regular backups, security updates and monitoring."),
    ],
    summary_lede="You can now explain what keeps a website running — and why reliable infrastructure protects a business.",
    summary_points=["Servers, cloud computing and databases", "How a website works end to end", "Website security, SSL, HTTPS and backups", "Deployment and APIs", "Maintenance and reliable infrastructure"],
    next=("Testing and Quality Assurance", "Bugs, testing, QA and a practical checklist for checking a website before delivery."),
)
