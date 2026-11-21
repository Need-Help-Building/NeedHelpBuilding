from gen import boxes, tree, hub, table, checklist

def group(title, items):
    return f'<div class="chk-group"><h3>{title}</h3><ul class="chk">' + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>"

CHECK1 = f'''<div class="concept-head" id="c4-2"><div class="tag"><span class="num-chip">4.2</span><span class="eyebrow">Checklist</span></div><h2>Pre-delivery website checklist</h2><p class="def">Use this before a website is handed to a client. Tick each box. If any box can't be ticked, it isn't ready.</p></div>
<div class="cols-2" style="gap:6mm 6mm; align-items:start;">
{group("1 · Content", ["No spelling or grammar mistakes", "Business name, phone, email and address are correct", "Prices, timings and menus are up to date", "All images load and look sharp", "No placeholder text (like \"Lorem ipsum\") left"])}
{group("2 · Links and menus", ["Every menu link opens the right page", "No broken links (pages that say \"not found\")", "Logo goes back to the homepage", "Phone numbers start a call on mobile", "WhatsApp and social links open correctly"])}
{group("3 · Forms", ["Every form can be sent", "The business receives the message", "Required boxes show a clear error if empty", "A \"thank you\" message appears after sending", "Spam protection is working"])}
{group("4 · Phones and browsers", ["Looks right on Android and iPhone", "Looks right on a tablet and a laptop", "Works in Chrome, Safari, Edge and Firefox", "Text is readable without zooming", "Buttons are easy to tap"])}
</div>'''

CHECK2 = f'''<div class="eyebrow" id="c4-3">Pre-delivery website checklist · continued</div>
<div class="cols-2 mt-4" style="gap:6mm 6mm; align-items:start;">
{group("5 · Speed", ["Homepage loads quickly on mobile data", "Images are compressed (not huge files)", "No slow pages or long waits", "Speed test score checked and recorded"])}
{group("6 · Security", ["HTTPS padlock shows on every page", "Admin passwords are strong and private", "Software and plugins are up to date", "Backups are set up and tested"])}
{group("7 · Search basics (SEO)", ["Every page has a clear title", "Every page has a short description", "XML sitemap is created", "Website is connected to Google tools", "Google Business Profile links to the site"])}
{group("8 · Final checks", ["Privacy policy page is live", "Small site icon (favicon) shows in the tab", "Analytics is tracking visits", "Domain and SSL renewal dates are noted", "Client has logins and a short handover guide"])}
</div>
<div class="spacer"></div>
<div class="card soft mt-5" style="display:flex; gap:6mm; align-items:center;"><span data-sprite="dino" data-scale="1"></span><p class="small"><strong>Tip:</strong> test like a customer, not like the person who built it. Ask someone new to try to book, buy or enquire — and watch where they get stuck.</p></div>'''

M = dict(
    id="08",
    kicker="Testing",
    cover_title='Testing and<br>Quality <span class="pixel-mark">Assurance</span>',
    cover_size=48,
    cover_sub="Bugs, testing and quality checks — and a practical checklist to use before any website is delivered.",
    welcome_title='Check it <span class="pixel-mark">before</span> customers do.',
    welcome_lede="Every website and app has mistakes at first. Testing finds them before customers do.",
    welcome_body=[
        "You will learn what bugs are, what quality assurance means, and the main types of testing.",
        "At the end is a practical, tick-box checklist for checking a website before it is delivered to a client.",
    ],
    objectives=[
        "Explain software testing and bugs", "Explain quality assurance (QA)",
        "Explain compatibility, performance and beta testing", "Explain security and penetration testing",
        "Explain why testing matters before delivery", "Use a pre-delivery website checklist",
    ],
    chapters=[
        dict(no="01", title="Testing basics", title_short="Basics", sprite="dino", topics=[
            dict(id="c1-1", no="1.1", toc="Software testing", title="What is software testing?",
                 define="Software testing means checking that a website or app works the way it should.",
                 q1="Testers click, type, book and pay — like real customers — to see what breaks.",
                 q2="People make mistakes when building software. Testing catches them early.",
                 q3="Testers follow a list of checks, write down problems, and check again after fixes:",
                 notes=[("new", "Tester", "A person who checks software for problems.")],
                 figure=(boxes([("1", "Test", "try every feature", "p"), ("2", "Report", "write down problems", "m"), ("3", "Fix", "developers repair", "p"), ("4", "Re-test", "check the fix works", "y")], flow=True), "The testing loop."),
                 q4="Customers get a smooth experience, and the business avoids embarrassing failures.",
                 example=("Online store", "Testing finds that the discount code adds money instead of taking it off."),
                 nhb="QA and testing as a standard part of every project."),
            dict(id="c1-2", no="1.2", toc="Bug", title="What is a bug?",
                 define="A bug is a mistake in software that makes it behave wrongly.",
                 q1="A button that does nothing, a wrong total, a page that won't load — all bugs.",
                 q2="Software is complex. Small mistakes in code or design are normal and expected.",
                 q3="Bugs are found, written down with clear steps, ranked by how serious they are, and fixed:",
                 notes=[("tip", "Good bug report", "Say what you did, what happened, and what should have happened.")],
                 extra=table(["Seriousness", "Example"], [["Critical", "Customers can't pay or book at all"], ["High", "A main page is broken on iPhones"], ["Medium", "A form shows the wrong error message"], ["Low", "A small spelling mistake"]], ["26%", None]),
                 q4="Fixing serious bugs first protects sales and the business's reputation.",
                 example=("Hospital", "A bug books two patients into the same slot. It is fixed before launch."),
                 nhb="Bug fixing, code rescue and error fixing — including for software built by others."),
            dict(id="c1-3", no="1.3", toc="Quality assurance", title="What is quality assurance?",
                 define="Quality assurance (QA) is the whole process of making sure software is good — not just testing at the end.",
                 q1="Testing finds problems. QA also works to <strong>prevent</strong> them, with clear plans and checks at every stage.",
                 q2="It is cheaper to prevent a problem than to fix it after launch.",
                 q3="QA adds checks throughout the project, not just at the end:",
                 notes=[("new", "Test automation", "Software that runs tests automatically, again and again.")],
                 figure=(boxes([("Plan", "Clear goals", "what \"good\" means", "p"), ("Build", "Reviews", "code is checked", "p"), ("Test", "Testing", "manual and automatic", "m"), ("Launch", "Final checks", "before delivery", "y")]), "QA happens at every stage."),
                 q4="Fewer problems, faster delivery, and higher customer trust.",
                 example=("Startup", "Automated tests run on every update, so old features don't break."),
                 nhb="QA and test automation, built into the way NHB works."),
        ]),
        dict(no="02", title="Types of testing", title_short="Types", sprite="saguaro", topics=[
            dict(id="c2-1", no="2.1", toc="Compatibility testing", title="What is compatibility testing?",
                 define="Compatibility testing checks that a website or app works on different devices, browsers and screen sizes.",
                 q1="Testing on Android and iPhone, on Chrome, Safari, Edge and Firefox, on phones, tablets and laptops.",
                 q2="Customers use many devices. Something that works on one can break on another.",
                 q3="Testers check the same features on a list of common devices and browsers:",
                 notes=[("new", "Device", "Any phone, tablet or computer.")],
                 extra=table(["Check on", "Examples"], [["Phones", "Android, iPhone — small and large"], ["Browsers", "Chrome, Safari, Edge, Firefox"], ["Screens", "Phone, tablet, laptop, large monitor"]], ["26%", None]),
                 q4="Every customer gets a working experience, whatever device they use.",
                 example=("Clothing shop", "The size chart works on Android but is cut off on iPhones. It's fixed before launch."),
                 nhb="Compatibility testing across browsers and devices."),
            dict(id="c2-2", no="2.2", toc="Performance testing", title="What is performance testing?",
                 define="Performance testing checks how fast a website is, and how it behaves when many people use it at once.",
                 q1="It measures speed, and checks the site doesn't crash under heavy traffic.",
                 q2="Slow websites lose customers. Crashes during a sale lose money.",
                 q3="Tools measure loading speed and simulate many visitors at once:",
                 notes=[("new", "Load testing", "Pretending thousands of people visit at once, to see what happens.")],
                 figure=(boxes([("Speed", "How fast?", "page load time", "ys"), ("Load", "How many?", "visitors at once", "m"), ("Limit", "When does it break?", "and why", "l")]), "Three questions performance testing answers."),
                 q4="Fast pages keep visitors, and the site survives busy days.",
                 example=("Online store", "Load testing before Diwali shows the checkout slows down. It's fixed in time."),
                 nhb="Performance and load testing."),
            dict(id="c2-3", no="2.3", toc="Beta testing", title="What is beta testing?",
                 define="Beta testing means letting a small group of real users try the product before the full launch.",
                 q1="A \"beta\" is an almost-finished version. Real users try it and share feedback.",
                 q2="The team knows the product too well. Real users find problems the team missed.",
                 q3="Invite a small group, let them use it normally, collect feedback, then fix and improve:",
                 notes=[("new", "Feedback", "Opinions and problems reported by users.")],
                 figure=(boxes([("1", "Invite", "a small group", "p"), ("2", "Use", "in real life", "m"), ("3", "Feedback", "what was hard?", "p"), ("4", "Improve", "then launch", "y")], flow=True), "How beta testing works."),
                 q4="A better product at launch, with fewer surprises.",
                 example=("Restaurant", "A café tests its new ordering app with 30 regular customers for two weeks."),
                 nhb="Preview builds that clients and test users can try before launch."),
        ]),
        dict(no="03", title="Security testing", title_short="Security", sprite="dinoRun", topics=[
            dict(id="c3-1", no="3.1", toc="Security testing", title="What is security testing?",
                 define="Security testing checks that a website or app protects its data and can't easily be misused.",
                 q1="It looks for weak spots: weak passwords, unsafe forms, missing updates, exposed data.",
                 q2="Hackers look for these weak spots. It's better to find them first.",
                 q3="Testers check settings, logins, forms and data handling against a list of common risks:",
                 notes=[("new", "Vulnerability", "A weak spot an attacker could use.")],
                 extra='<div class="card soft"><div class="eyebrow mb-2">Common things checked</div>' + checklist(["Strong logins and passwords", "Safe forms", "HTTPS everywhere", "Software up to date", "Private data hidden", "Admin area protected"]) + "</div>",
                 q4="Protects customer data and the business's reputation.",
                 example=("Clinic", "Security testing finds that old patient files can be opened by anyone with the link. It's fixed."),
                 nhb="Security reviews as part of every build."),
            dict(id="c3-2", no="3.2", toc="Penetration testing", title="What is penetration testing?",
                 define="Penetration testing (pen testing) is a planned, permitted attempt to break into a system, to find weaknesses before real attackers do.",
                 q1="Experts act like hackers — but with the owner's written permission.",
                 q2="Some weaknesses only show up when someone really tries to break in.",
                 q3="The scope is agreed, testers try to break in, then report what they found and how to fix it:",
                 notes=[("rem", "Permission first", "Pen testing is only done with the owner's written permission.")],
                 figure=(boxes([("1", "Agree", "what to test", "p"), ("2", "Attack", "safely, as a hacker would", "l"), ("3", "Report", "weak spots found", "m"), ("4", "Fix", "and test again", "y")], flow=True), "The steps of a penetration test."),
                 q4="Serious risks are found and fixed before they cost the business money or trust.",
                 example=("Fintech startup", "Before launch, a payments app is pen tested to protect customer money."),
                 nhb="Penetration testing and security assessment."),
        ]),
        dict(no="04", title="Before delivery", title_short="Delivery", sprite="sun", topics=[
            dict(id="c4-1", no="4.1", toc="Why testing matters", title="Why testing matters before delivery",
                 define="Testing before delivery protects the client, their customers, and NHB's reputation.",
                 q1="Delivering untested work is like serving food without tasting it.",
                 q2="The first impression of a new website or app is hard to change.",
                 q3="Problems get more expensive to fix the later they are found:",
                 notes=[("rem", "Test early", "The earlier a bug is found, the cheaper it is to fix.")],
                 extra=table(["When the bug is found", "What it costs"], [["During planning", "A quick change to the plan"], ["During building", "Some time to fix"], ["Just before launch", "Delays and stress"], ["After launch", "Lost customers, money and trust"]], ["40%", None]),
                 q4="Happy clients, smooth launches and fewer emergency fixes.",
                 example=("School", "Admission forms are tested before results day, when thousands of parents visit."),
                 nhb="Functional, security and load testing before launch — as part of NHB's process."),
            dict(page=CHECK1, id="c4-2", no="4.2", toc="Pre-delivery checklist"),
            dict(page=CHECK2, id="c4-3", no="4.3", toc=None),
        ]),
    ],
    keywords=[
        ("Beta testing", "Real users try a product before launch."), ("Bug", "A mistake that makes software behave wrongly."), ("Bug report", "A clear note describing a bug."),
        ("Compatibility testing", "Checking devices and browsers."), ("Feedback", "Opinions and problems from users."), ("Load testing", "Testing with many users at once."),
        ("Penetration testing", "Permitted attempt to break in."), ("Performance testing", "Checking speed and heavy use."), ("QA", "Quality assurance: making software good."),
        ("Re-test", "Checking a fix works."), ("Security testing", "Checking for weak spots."), ("Test automation", "Software that runs tests by itself."),
        ("Tester", "A person who checks software."), ("Vulnerability", "A weak spot attackers could use."), ("Device", "A phone, tablet or computer."),
        ("Software testing", "Checking software works properly."),
    ],
    revision=[
        "<strong>Testing</strong> finds problems. <strong>QA</strong> also prevents them.",
        "A <strong>bug</strong> is a mistake. Fix serious bugs first.",
        "<strong>Compatibility</strong> = devices and browsers. <strong>Performance</strong> = speed and heavy use.",
        "<strong>Beta testing</strong> = real users try it first.",
        "<strong>Security testing</strong> finds weak spots. <strong>Pen testing</strong> tries to break in — with permission.",
        "The earlier a bug is found, the cheaper it is. Use the checklist before every delivery.",
    ],
    faqs=[
        ("Can testing find every bug?", "No, but good testing finds the important ones before customers do."),
        ("Who should test?", "Testers, developers and also real users — each finds different problems."),
        ("Is pen testing legal?", "Yes, when the owner gives written permission and the scope is agreed."),
        ("How long should testing take?", "It depends on the project. It should be planned in from the start, not squeezed in at the end."),
    ],
    quiz=[
        dict(q="A mistake that makes software behave wrongly is a…", opts=["Bug", "Logo", "Domain", "Lead"], a="A", why="That's the definition of a bug."),
        dict(q="Checking a website on iPhone, Android and different browsers is…", opts=["Compatibility testing", "Branding", "SEO"], cols=1, a="A", why="It checks devices and browsers."),
        dict(q="Pretending thousands of users visit at once is…", opts=["Load testing", "Beta testing", "Pen testing"], cols=3, a="A", why="Load testing is part of performance testing."),
        dict(q="Letting a small group of real users try a product first is…", opts=["Beta testing", "Hosting", "Deployment", "Analytics"], a="A", why="Beta users give feedback before launch."),
        dict(q="Penetration testing must always have…", opts=["The owner's permission", "A new logo", "A big budget"], cols=1, a="A", why="Without permission, it is illegal hacking."),
        dict(q="True or false: QA only happens after the software is finished.", tf=True, a="F", why="QA happens at every stage."),
        dict(q="True or false: bugs found later usually cost more to fix.", tf=True, a="T", why="Late fixes cause delays and lost customers."),
        dict(q="A client's contact form looks fine but they receive no messages. Which checklist section covers this?", a="—", why="Section 3, Forms: check the business actually receives the message."),
        dict(q="An online store expects a huge sale next week. What testing would you suggest?", a="—", why="Performance and load testing of the checkout."),
    ],
    summary_lede="You can now explain how software is tested, the main types of testing, and how to check a website before delivery.",
    summary_points=["Software testing, bugs and QA", "Compatibility, performance and beta testing", "Security and penetration testing", "Why testing matters before delivery", "A pre-delivery website checklist"],
    next=("Understanding NHB and Its Services", "Every NHB service explained: what it is, who needs it, and what the client receives."),
)
