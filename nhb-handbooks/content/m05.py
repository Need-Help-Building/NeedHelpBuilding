from gen import boxes, tree, hub, table, checklist

CHAT_SVG = '''<svg viewBox="0 0 680 210" style="max-height:44mm; margin:0 auto">
<rect x="180" y="2" width="320" height="206" rx="16" fill="#fbfaf6" stroke="#171717" stroke-width="1.6"/>
<rect x="180" y="2" width="320" height="34" rx="16" fill="#171717"/><text x="200" y="25" style="font-size:13px; font-weight:600; fill:#f5f3ed">CityCare Hospital · Assistant</text>
<rect x="320" y="48" width="166" height="30" rx="8" fill="#dce8f2"/><text x="332" y="68" style="font-size:12px">Is Dr. Mehta free today?</text>
<rect x="194" y="88" width="230" height="46" rx="8" fill="#fff" stroke="#cdc9bd"/><text x="206" y="107" style="font-size:12px">Yes — 4:30 pm and 6 pm are free.</text><text x="206" y="124" style="font-size:12px">Shall I book one for you?</text>
<rect x="390" y="144" width="96" height="30" rx="8" fill="#dce8f2"/><text x="402" y="164" style="font-size:12px">4:30 please</text>
<rect x="194" y="182" width="200" height="20" rx="6" fill="#ffd000"/><text x="204" y="196" style="font-size:11px; font-weight:600">Booked ✓ Confirmation sent</text>
</svg>'''

WORKFLOW = boxes([("Trigger", "Form filled", "on the website", "ys"), ("Step 1", "Save lead", "in the CRM", "p"), ("Step 2", "Send WhatsApp", "\"Thanks, we'll call you\"", "m"), ("Step 3", "Alert sales", "new lead to call", "l")], flow=True)

TRAD_VS_AI = table(["", "Traditional automation", "AI automation"], [
    ["Works with", "Clear rules", "Everyday language"],
    ["Example", "Send a receipt after payment", "Read a customer's message and write a reply"],
    ["Strength", "Very reliable and predictable", "Handles new situations"],
    ["Watch out", "Breaks on surprises", "Can make mistakes"],
], ["20%", "40%", None])

START_PAGE = f'''<div class="concept-head" id="c5-2"><div class="tag"><span class="num-chip">5.2</span><span class="eyebrow">In practice</span></div><h2>Spotting automation opportunities</h2><p class="def">When you talk to a business owner, listen for tasks that are repeated, boring and done the same way every time.</p></div>
<h3 class="h-sub">Signs a task can be automated</h3>
<div class="card soft mt-3">{checklist(["It happens many times a day or week", "The steps are the same each time", "Information is copied from one place to another", "Customers ask the same questions again and again", "Someone has to remember to send reminders", "Mistakes happen because people are rushed"])}</div>
<h3 class="h-sub mt-6">Questions to ask the owner</h3>
<ol class="list mt-2">
  <li>Which tasks take the most time every day?</li>
  <li>What do customers ask you again and again?</li>
  <li>Where do you copy information by hand?</li>
  <li>What gets forgotten — follow-ups, reminders, payments?</li>
</ol>
<div class="spacer"></div>
<table class="tbl mt-5"><tr><th style="width:44%">Owner says…</th><th>Possible automation</th></tr>
<tr><td>"We forget to call leads back."</td><td>Leads saved to a CRM, with automatic reminders</td></tr>
<tr><td>"Patients miss appointments."</td><td>WhatsApp reminders a day before</td></tr>
<tr><td>"We type orders into Excel every night."</td><td>Orders sent straight into a sheet or system</td></tr>
<tr><td>"Same questions all day on WhatsApp."</td><td>A chatbot for common questions, with a human for the rest</td></tr></table>'''

M = dict(
    id="05",
    kicker="AI and automation",
    cover_title='AI and Business<br><span class="pixel-mark">Automation</span>',
    cover_size=48,
    cover_sub="How AI and automation take repeated work off a team's plate — explained simply.",
    welcome_title='Let the <span class="pixel-mark">machines</span> do the boring bits.',
    welcome_lede="Many business tasks are repeated every day. Automation and AI can do much of that work, so people can focus on customers.",
    welcome_body=[
        "You will learn what AI really is, what chatbots and AI agents do, and how simple automations save hours every week.",
        "No coding needed. The goal is to spot where a business is wasting time — and explain how NHB can help.",
    ],
    objectives=[
        "Explain AI and generative AI simply", "Explain chatbots and AI agents",
        "Explain automation, workflows and integration", "Explain WhatsApp and support automation",
        "Show how automation saves time", "Compare traditional and AI automation",
    ],
    chapters=[
        dict(no="01", title="AI basics", title_short="AI basics", sprite="dino", topics=[
            dict(id="c1-1", no="1.1", toc="Artificial intelligence", title="What is artificial intelligence?",
                 define="Artificial intelligence (AI) is technology that lets computers do tasks that normally need human thinking.",
                 q1="Understanding language, recognising pictures, making suggestions and answering questions.",
                 q2="Some tasks are too many, too fast or too boring for people. AI can help with them.",
                 q3="AI learns patterns from huge amounts of examples. Then it uses those patterns on new information:",
                 notes=[("new", "Pattern", "Something that repeats in a way you can predict.")],
                 figure=(boxes([("1", "Learn", "from many examples", "p"), ("2", "Find patterns", "what usually goes with what", "m"), ("3", "Use them", "answer, suggest, sort", "y")], flow=True), "How AI works, in three steps."),
                 q4="AI can answer questions, sort documents and give suggestions — fast and at any hour.",
                 example=("Retail shop", "An online shop suggests \"customers also bought\" items using AI."),
                 nhb="AI development: practical AI features built into a business's systems."),
            dict(id="c1-2", no="1.2", toc="Generative AI", title="What is generative AI?",
                 define="Generative AI is AI that creates new content — text, images, audio or video — from a simple instruction.",
                 q1="ChatGPT writing an email, or a tool making an image from a description, are generative AI.",
                 q2="Writing and designing take time. Generative AI gives a fast first draft.",
                 q3="You type a request, called a <strong>prompt</strong>. The AI creates a reply based on what it learnt:",
                 notes=[("new", "Prompt", "The instruction you give an AI tool."), ("rem", "Always check", "AI can be wrong. A person should check important work.")],
                 figure=(boxes([("Prompt", "\"Write a Diwali offer message\"", "", "p"), ("AI", "Generates", "a draft message", "m"), ("Person", "Checks and edits", "then sends", "y")], flow=True), "Using generative AI safely: a person checks the result."),
                 q4="Faster drafts for posts, emails, product descriptions and replies.",
                 example=("Clothing shop", "A shop uses AI to write first drafts of product descriptions, then edits them."),
                 nhb="Generative AI applications built for a business's own tasks and data."),
        ]),
        dict(no="02", title="AI helpers", title_short="AI helpers", sprite="saguaro", topics=[
            dict(id="c2-1", no="2.1", toc="AI chatbot", title="What is an AI chatbot?",
                 define="An AI chatbot is a program that chats with people in plain language, on a website or WhatsApp.",
                 q1="It answers questions like \"What are your timings?\" or \"Is this in stock?\" at any hour.",
                 q2="Businesses get the same questions again and again. A chatbot answers them instantly.",
                 q3="It reads the customer's message, finds the answer in the business's information, and replies:",
                 notes=[("tip", "Hand over", "A good chatbot passes hard questions to a real person.")],
                 figure=(CHAT_SVG, "A hospital chatbot answering and booking an appointment."),
                 q4="Instant replies, 24/7, and fewer repeated calls for staff.",
                 example=("Hospital", "The chatbot answers timings and books slots. Staff handle medical questions."),
                 nhb="AI chatbots for websites and WhatsApp, trained on the business's own information."),
            dict(id="c2-2", no="2.2", toc="AI agent", title="What is an AI agent?",
                 define="An AI agent is AI that can take actions — not just chat — like booking, updating records or sending messages.",
                 q1="A chatbot answers. An agent can also <strong>do</strong> things, using the business's tools.",
                 q2="Many tasks need several steps across different systems. Agents can complete them.",
                 q3="The agent understands the goal, plans the steps and uses connected tools — with limits set by the business:",
                 notes=[("new", "Guardrails", "Rules that limit what an AI is allowed to do.")],
                 figure=(boxes([("1", "Goal", "\"Reschedule my visit\"", "p"), ("2", "Check", "calendar for free slots", "m"), ("3", "Act", "move the booking", "m"), ("4", "Confirm", "send a message", "y")], flow=True), "An AI agent completing a task in steps."),
                 q4="Whole tasks get done automatically, while people handle the exceptions.",
                 example=("Service provider", "An AI voice agent answers calls, books service visits and logs them."),
                 nhb="AI agents, and AI voice agents through NHB's live product Caller OS."),
        ]),
        dict(no="03", title="Automation basics", title_short="Automation", sprite="dinoRun", topics=[
            dict(id="c3-1", no="3.1", toc="Automation", title="What is automation?",
                 define="Automation means using software to do repeated tasks without a person doing them each time.",
                 q1="Sending a receipt after payment, or a reminder before an appointment, can happen by itself.",
                 q2="Repeated manual work wastes time and causes mistakes.",
                 q3="You set a rule once: \"When this happens, do that.\" The software follows it every time.",
                 notes=[("new", "Trigger", "The event that starts an automation.")],
                 extra=table(["When this happens… (trigger)", "…do this (action)"], [["A payment is received", "Email the receipt"], ["An appointment is tomorrow", "Send a WhatsApp reminder"], ["A form is filled", "Save the lead and alert sales"], ["Stock falls below 10", "Tell the owner"]], ["50%", None]),
                 q4="Saves hours every week and makes sure nothing is forgotten.",
                 example=("Clinic", "Patients get automatic reminders, so fewer miss appointments."),
                 nhb="Business process and workflow automation."),
            dict(id="c3-2", no="3.2", toc="Workflow", title="What is a workflow?",
                 define="A workflow is the series of steps a task goes through, from start to finish.",
                 q1="For example: enquiry received → saved → reply sent → sales team told.",
                 q2="Writing the steps down shows where time is lost — and what can be automated.",
                 q3="An automated workflow starts with a trigger, then runs each step by itself:",
                 notes=[("new", "Step", "One action in a workflow.")],
                 figure=(WORKFLOW, "An automated lead workflow: one form, three automatic steps."),
                 q4="Every enquiry is handled the same, fast way — even at night.",
                 example=("Interior designer", "Every website enquiry is saved, thanked and sent to sales in seconds."),
                 nhb="Workflow automation using tools like n8n, Make and Zapier, or custom code."),
            dict(id="c3-3", no="3.3", toc="Integration", title="What is integration?",
                 define="Integration means connecting different software so they share information automatically.",
                 q1="Your website, CRM, WhatsApp and accounts can \"talk\" to each other.",
                 q2="Without it, staff copy the same information from one app to another by hand.",
                 q3="Apps connect through <strong>APIs</strong> — ways for software to send and receive information:",
                 notes=[("new", "API", "A doorway that lets two apps exchange information.")],
                 figure=(hub("Integration", "shared information", ["Website", "CRM", "WhatsApp", "Accounts"], max_h=36), "Integration connects the tools a business already uses."),
                 q4="No double typing, fewer mistakes, and everyone sees the same information.",
                 example=("Online store", "When an order comes in, stock, accounts and delivery are all updated."),
                 nhb="Integrations between the tools a business already pays for."),
        ]),
        dict(no="04", title="Automation in action", title_short="In action", sprite="cactusPair", topics=[
            dict(id="c4-1", no="4.1", toc="WhatsApp automation", title="What is WhatsApp automation?",
                 define="WhatsApp automation means sending and answering WhatsApp messages automatically.",
                 q1="Order updates, reminders, offers and instant replies to common questions.",
                 q2="Customers already use WhatsApp every day. It is the easiest place to reach them.",
                 q3="It uses the official WhatsApp Business platform. Customers must agree first:",
                 notes=[("new", "Opt-in", "A customer agreeing to receive messages.")],
                 figure=(boxes([("Reminders", "Appointments", "\"See you tomorrow at 4\"", "p"), ("Updates", "Orders", "\"Your order is on the way\"", "m"), ("Replies", "Questions", "timings, prices, location", "ys")]), "Common uses of WhatsApp automation."),
                 q4="Faster replies, fewer missed appointments, more repeat customers.",
                 example=("Restaurant", "Customers get \"Your order is ready\" on WhatsApp automatically."),
                 nhb="WhatsApp automation, and SocialGenie — NHB's live tool for a WhatsApp inbox and broadcasts."),
            dict(id="c4-2", no="4.2", toc="Support automation", title="What is customer support automation?",
                 define="Customer support automation uses chatbots, auto-replies and smart sorting to help customers faster.",
                 q1="Common questions are answered automatically. Harder ones go to the right person.",
                 q2="Support teams get the same questions all day, and customers hate waiting.",
                 q3="Messages are read, sorted by topic, answered if simple, or passed to a person:",
                 notes=[("new", "Ticket", "One customer request being tracked until solved.")],
                 figure=(boxes([("1", "Message in", "email, chat, WhatsApp", "p"), ("2", "Sort", "billing? delivery?", "m"), ("3", "Answer", "if simple", "ys"), ("4", "Hand over", "to a person if not", "l")], flow=True), "How support automation handles a message."),
                 q4="Customers get help faster, and staff focus on real problems.",
                 example=("Online store", "\"Where is my order?\" is answered automatically with the tracking link."),
                 nhb="Customer support automation, chatbots and help-desk integrations."),
            dict(id="c4-3", no="4.3", toc="Saving time", title="How businesses save time with automation",
                 define="Automation gives staff back the hours they spend on repeated tasks.",
                 q1="The saved time goes to customers, sales and growing the business.",
                 q2="Small tasks add up. Ten minutes, fifty times a week, is more than eight hours.",
                 q3="Find the repeated tasks, automate them one by one, and check they work:",
                 notes=[("tip", "Start small", "Automate one painful task first, then the next.")],
                 extra=table(["Task", "Before", "After automation"], [["Lead follow-up", "Staff remember (or forget)", "Automatic reminder"], ["Appointment reminders", "Calling each patient", "WhatsApp sent automatically"], ["Daily sales report", "Typed up every evening", "Ready on a dashboard"], ["Invoices", "Made by hand", "Created after each order"]], ["28%", "34%", None]),
                 q4="Lower costs, fewer mistakes and calmer, happier staff.",
                 example=("Coaching institute", "Fee reminders go out automatically. Staff stop chasing parents by phone."),
                 nhb="Automation projects that start by mapping how work moves through the business."),
        ]),
        dict(no="05", title="Choosing the right kind", title_short="Choosing", sprite="sun", topics=[
            dict(id="c5-1", no="5.1", toc="Traditional vs AI automation", title="Traditional vs AI automation",
                 define="Traditional automation follows fixed rules. AI automation can understand language and handle new situations.",
                 q1="Traditional: \"If payment received, send receipt.\" AI: \"Read this message and reply helpfully.\"",
                 q2="Some tasks have clear rules. Others are messy and need understanding.",
                 q3="Use rules where the task is clear. Use AI only where it adds real value:",
                 notes=[("rem", "Simplest first", "If a simple rule works, use it. AI is not always needed.")],
                 extra=TRAD_VS_AI,
                 q4="Choosing correctly keeps costs down and results reliable.",
                 example=("Hospital", "Reminders use simple rules. Reading and sorting patient messages uses AI."),
                 nhb="NHB uses AI where it removes real work — and says so when a simple rule does the job better."),
            dict(page=START_PAGE, id="c5-2", no="5.2", toc="Spotting opportunities"),
        ]),
    ],
    keywords=[
        ("AI", "Computers doing tasks that need thinking."), ("AI agent", "AI that can take actions."), ("API", "A doorway for apps to share information."),
        ("Automation", "Software doing repeated tasks by itself."), ("Chatbot", "A program that chats with people."), ("Generative AI", "AI that creates text, images or audio."),
        ("Guardrails", "Rules that limit what AI can do."), ("Integration", "Connecting apps to share information."), ("Opt-in", "Agreeing to receive messages."),
        ("Pattern", "Something that repeats predictably."), ("Prompt", "An instruction given to AI."), ("Step", "One action in a workflow."),
        ("Ticket", "A tracked customer request."), ("Trigger", "The event that starts an automation."), ("Voice agent", "AI that talks on phone calls."),
        ("WhatsApp automation", "Automatic WhatsApp messages and replies."), ("Workflow", "The steps a task goes through."), ("Support automation", "Faster help using bots and sorting."),
    ],
    revision=[
        "<strong>AI</strong> = computers doing thinking tasks. <strong>Generative AI</strong> creates content.",
        "<strong>Chatbot</strong> answers. <strong>AI agent</strong> answers and takes action.",
        "<strong>Automation</strong> = \"when this happens, do that\", every time.",
        "<strong>Workflow</strong> = the steps. <strong>Integration</strong> = apps sharing information.",
        "WhatsApp automation needs customers' <strong>opt-in</strong>.",
        "Use simple rules where possible. Use AI where it adds real value. A person should check AI's important work.",
    ],
    faqs=[
        ("Will AI replace staff?", "Usually it takes over repeated tasks, so staff can focus on customers and harder work."),
        ("Can AI make mistakes?", "Yes. That's why important answers and actions need checks and limits."),
        ("Is automation only for big companies?", "No. Even a small shop can save hours with simple reminders and replies."),
        ("Do we need AI for every automation?", "No. Many automations are simple rules and don't need AI at all."),
    ],
    quiz=[
        dict(q="AI that creates text or images is called…", opts=["Generative AI", "ERP", "Hosting", "SEO"], a="A", why="Generative AI creates new content."),
        dict(q="What starts an automation?", opts=["A trigger", "A logo", "A brochure"], cols=3, a="A", why="A trigger is the event that starts it."),
        dict(q="Connecting apps so they share information is…", opts=["Integration", "Branding", "Ranking", "Printing"], a="A", why="Integration connects software."),
        dict(q="Which can take actions, not just chat?", opts=["A logo", "An AI agent", "A domain"], cols=3, a="B", why="AI agents can do tasks using tools."),
        dict(q="Before sending WhatsApp offers, a business needs customers'…", opts=["Opt-in", "Logo", "Domain", "Font"], a="A", why="Customers must agree to receive messages."),
        dict(q="True or false: AI is always the best choice for automation.", tf=True, a="F", why="Simple rules are often cheaper and more reliable."),
        dict(q="True or false: a chatbot can answer customers at night.", tf=True, a="T", why="Chatbots work 24/7."),
        dict(q="A clinic's patients often miss appointments. What automation would help?", a="—", why="Automatic WhatsApp reminders a day before each appointment."),
        dict(q="A shop types online orders into Excel every night. What would you suggest?", a="—", why="An integration that sends orders straight into a sheet or system."),
    ],
    summary_lede="You can now explain AI, chatbots, agents and automation — and spot where they could save a business time.",
    summary_points=["AI and generative AI", "AI chatbots and AI agents", "Automation, workflows and integration", "WhatsApp and support automation", "Traditional vs AI automation"],
    next=("Website Planning and Structure", "Sitemaps, navigation, landing pages, wireframes and how a website is planned."),
)
