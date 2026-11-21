from gen import boxes, tree, hub, table, checklist

G, CR, TC, CH = "#1f4d3a", "#f3ead8", "#c8643b", "#2b2b2b"   # Leaf & Bean brand colours
LEAF = lambda x, y, s=1, c=G: f'<path transform="translate({x} {y}) scale({s})" d="M0 30 C0 10 15 0 34 0 C34 20 22 34 0 30 Z M4 27 L26 7" fill="{c}" stroke="{CR}" stroke-width="1.5"/>'
SERIF = "font-family:Georgia, 'Times New Roman', serif"

LOGOS = f'''<svg viewBox="0 0 680 150" style="max-height:34mm; margin:0 auto">
<g stroke="#171717" stroke-width="1.5" fill="#fbfaf6"><rect x="2" y="2" width="216" height="110"/><rect x="232" y="2" width="216" height="110"/><rect x="462" y="2" width="216" height="110"/></g>
<text x="110" y="66" text-anchor="middle" style="{SERIF}; font-size:30px; fill:{G}; font-weight:700">Leaf&amp;Bean</text>
{LEAF(322, 24, 1.6)}
{LEAF(486, 38, 1.1)}<text x="534" y="66" style="{SERIF}; font-size:24px; fill:{G}; font-weight:700">Leaf&amp;Bean</text>
<text x="110" y="136" text-anchor="middle" class="lbl">Wordmark</text><text x="340" y="136" text-anchor="middle" class="lbl">Symbol</text><text x="570" y="136" text-anchor="middle" class="lbl">Combination</text>
</svg>'''

SWATCH = f'''<svg viewBox="0 0 680 120" style="max-height:28mm; margin:0 auto">
<g stroke="#171717" stroke-width="1.5"><rect x="2" y="2" width="160" height="70" fill="{G}"/><rect x="174" y="2" width="160" height="70" fill="{CR}"/><rect x="346" y="2" width="160" height="70" fill="{TC}"/><rect x="518" y="2" width="160" height="70" fill="{CH}"/></g>
<text x="10" y="96" class="lbl">Forest green</text><text x="10" y="114" class="sub">main colour · {G}</text>
<text x="182" y="96" class="lbl">Cream</text><text x="182" y="114" class="sub">background · {CR}</text>
<text x="354" y="96" class="lbl">Terracotta</text><text x="354" y="114" class="sub">highlight · {TC}</text>
<text x="526" y="96" class="lbl">Charcoal</text><text x="526" y="114" class="sub">text · {CH}</text>
</svg>'''

FONTS = f'''<svg viewBox="0 0 680 130" style="max-height:30mm; margin:0 auto">
<g stroke="#171717" stroke-width="1.5" fill="#fbfaf6"><rect x="2" y="2" width="216" height="100"/><rect x="232" y="2" width="216" height="100"/><rect x="462" y="2" width="216" height="100"/></g>
<text x="110" y="70" text-anchor="middle" style="{SERIF}; font-size:48px">Aa</text>
<text x="340" y="70" text-anchor="middle" style="font-size:48px; font-weight:600">Aa</text>
<text x="570" y="70" text-anchor="middle" style="font-family:'Pixelify Sans'; font-size:46px; font-weight:700">Aa</text>
<text x="110" y="124" text-anchor="middle" class="lbl">Serif · classic, trusted</text><text x="340" y="124" text-anchor="middle" class="lbl">Sans-serif · clean, modern</text><text x="570" y="124" text-anchor="middle" class="lbl">Display · fun, bold</text>
</svg>'''

CARD = f'''<svg viewBox="0 0 680 160" style="max-height:36mm; margin:0 auto">
<rect x="60" y="6" width="250" height="144" rx="6" fill="{G}"/>{LEAF(160, 40, 1.4, CR)}<text x="185" y="120" text-anchor="middle" style="{SERIF}; font-size:22px; fill:{CR}; font-weight:700">Leaf&amp;Bean</text>
<rect x="370" y="6" width="250" height="144" rx="6" fill="{CR}" stroke="#cdc9bd"/>
<text x="392" y="44" style="font-size:16px; font-weight:700; fill:{CH}">Anika Rao</text><text x="392" y="64" style="font-size:12px; fill:{TC}">Founder</text>
<text x="392" y="100" style="font-size:12px; fill:{CH}">+91 00000 00000</text><text x="392" y="118" style="font-size:12px; fill:{CH}">hello@leafandbean.in</text><text x="392" y="136" style="font-size:12px; fill:{CH}">leafandbean.in</text>
<text x="185" y="158" text-anchor="middle" class="mono" style="font-size:10px">Front</text><text x="495" y="158" text-anchor="middle" class="mono" style="font-size:10px">Back</text>
</svg>'''

BROCHURE = f'''<svg viewBox="0 0 680 170" style="max-height:36mm; margin:0 auto">
<rect x="40" y="6" width="200" height="150" fill="{CR}" stroke="#171717"/><rect x="240" y="6" width="200" height="150" fill="#fff" stroke="#171717"/><rect x="440" y="6" width="200" height="150" fill="{G}" stroke="#171717"/>
<text x="60" y="40" style="font-size:14px; font-weight:700; fill:{G}">Our story</text><g fill="#cdc9bd"><rect x="60" y="54" width="150" height="6"/><rect x="60" y="68" width="160" height="6"/><rect x="60" y="82" width="130" height="6"/></g>
<text x="260" y="40" style="font-size:14px; font-weight:700; fill:{G}">Menu</text><g fill="#cdc9bd"><rect x="260" y="54" width="150" height="6"/><rect x="260" y="68" width="120" height="6"/><rect x="260" y="82" width="140" height="6"/></g><rect x="260" y="100" width="160" height="40" fill="#ead9e4"/>
{LEAF(515, 40, 1.4, CR)}<text x="540" y="120" text-anchor="middle" style="{SERIF}; font-size:20px; fill:{CR}; font-weight:700">Leaf&amp;Bean</text>
</svg>'''

LETTER = f'''<svg viewBox="0 0 680 210" style="max-height:44mm; margin:0 auto">
<rect x="230" y="4" width="220" height="200" fill="#fff" stroke="#171717" stroke-width="1.5"/>
{LEAF(246, 16, .7)}<text x="276" y="34" style="{SERIF}; font-size:14px; fill:{G}; font-weight:700">Leaf&amp;Bean</text>
<line x1="246" y1="46" x2="434" y2="46" stroke="{TC}" stroke-width="2"/>
<g fill="#e3e0d7"><rect x="246" y="64" width="120" height="6"/><rect x="246" y="84" width="188" height="6"/><rect x="246" y="98" width="180" height="6"/><rect x="246" y="112" width="188" height="6"/><rect x="246" y="126" width="140" height="6"/></g>
<rect x="230" y="182" width="220" height="22" fill="{G}"/><text x="340" y="197" text-anchor="middle" style="font-size:9px; fill:{CR}">12 Park Street · leafandbean.in · +91 00000 00000</text>
<text x="140" y="34" text-anchor="end" class="sub">logo and name</text><line x1="146" y1="30" x2="240" y2="30" stroke="#171717"/>
<text x="140" y="100" text-anchor="end" class="sub">space for the letter</text><line x1="146" y1="96" x2="240" y2="96" stroke="#171717"/>
<text x="140" y="196" text-anchor="end" class="sub">contact details</text><line x1="146" y1="192" x2="230" y2="192" stroke="#171717"/>
</svg>'''

POSTS = f'''<svg viewBox="0 0 680 190" style="max-height:40mm; margin:0 auto">
<rect x="20" y="4" width="180" height="180" fill="{G}"/><text x="110" y="80" text-anchor="middle" style="{SERIF}; font-size:28px; fill:{CR}; font-weight:700">20% off</text><text x="110" y="108" text-anchor="middle" style="font-size:13px; fill:{CR}">all cold coffees</text><rect x="60" y="130" width="100" height="26" fill="{TC}"/><text x="110" y="148" text-anchor="middle" style="font-size:12px; fill:#fff; font-weight:600">This weekend</text>
<rect x="250" y="4" width="180" height="180" fill="{CR}" stroke="#cdc9bd"/><rect x="270" y="20" width="140" height="100" fill="#ead9e4"/><text x="340" y="146" text-anchor="middle" style="{SERIF}; font-size:18px; fill:{G}; font-weight:700">New: Matcha Latte</text>
<rect x="480" y="4" width="180" height="180" fill="{TC}"/><text x="570" y="70" text-anchor="middle" style="{SERIF}; font-size:16px; fill:#fff">"Best coffee</text><text x="570" y="92" text-anchor="middle" style="{SERIF}; font-size:16px; fill:#fff">in town!"</text><text x="570" y="124" text-anchor="middle" style="font-size:12px; fill:#fff">— a customer</text>{LEAF(556, 140, .7, CR)}
</svg>'''

PACK = f'''<svg viewBox="0 0 680 180" style="max-height:38mm; margin:0 auto">
<path d="M110 30 L190 30 L180 170 L120 170 Z" fill="{CR}" stroke="#171717" stroke-width="1.5"/><rect x="104" y="18" width="92" height="14" fill="{G}"/>{LEAF(135, 80, .9)}
<rect x="270" y="40" width="130" height="130" fill="{G}" stroke="#171717" stroke-width="1.5"/><path d="M270 40 L300 10 L370 10 L400 40" fill="{TC}" stroke="#171717" stroke-width="1.5"/><text x="335" y="120" text-anchor="middle" style="{SERIF}; font-size:18px; fill:{CR}; font-weight:700">Leaf&amp;Bean</text>
<rect x="480" y="60" width="140" height="110" fill="{CR}" stroke="#171717" stroke-width="1.5"/><rect x="480" y="60" width="140" height="24" fill="{TC}"/><text x="550" y="130" text-anchor="middle" style="{SERIF}; font-size:16px; fill:{G}; font-weight:700">Coffee beans</text>
</svg>'''

import re as _re
_big = lambda svg: _re.sub(r' style="max-height:[0-9]+mm; margin:0 auto"', '', svg)
KIT_PAGE = f'''<div class="concept-head" id="c3-3"><div class="tag"><span class="num-chip">3.3</span><span class="eyebrow">Example</span></div><h2>Example: a complete brand kit</h2><p class="def">Here is a brand kit for <strong>Leaf &amp; Bean</strong>, an imaginary café. Notice how every item uses the same logo, colours and fonts.</p></div>
<div class="cols-2" style="gap:5mm;">
  <div class="figure"><div class="fig-body" style="padding:4mm">{_big(LOGOS)}</div><div class="fig-cap"><span class="n">Logo</span>Three versions for different spaces.</div></div>
  <div class="figure"><div class="fig-body" style="padding:4mm">{_big(SWATCH)}</div><div class="fig-cap"><span class="n">Colours</span>Four colours, each with one job.</div></div>
  <div class="figure"><div class="fig-body" style="padding:4mm">{_big(FONTS)}</div><div class="fig-cap"><span class="n">Fonts</span>Serif for headings, sans-serif for text.</div></div>
  <div class="figure"><div class="fig-body" style="padding:4mm">{_big(CARD)}</div><div class="fig-cap"><span class="n">Business card</span>Front and back.</div></div>
  <div class="figure"><div class="fig-body" style="padding:4mm">{_big(POSTS)}</div><div class="fig-cap"><span class="n">Social posts</span>Offer, new product, review.</div></div>
  <div class="figure"><div class="fig-body" style="padding:4mm">{_big(PACK)}</div><div class="fig-cap"><span class="n">Packaging</span>Cup, bag and box.</div></div>
  <div class="figure"><div class="fig-body" style="padding:4mm">{_big(BROCHURE)}</div><div class="fig-cap"><span class="n">Brochure</span>Story, menu and cover.</div></div>
  <div class="figure"><div class="fig-body" style="padding:4mm">{_big(LETTER)}</div><div class="fig-cap"><span class="n">Letterhead</span>For bills and letters.</div></div>
</div>
<div class="spacer"></div>
<div class="card soft mt-4"><div class="eyebrow mb-2">Tone of voice</div><p class="small">Warm and friendly. Short sentences. "Your coffee is ready" — not "Order number 52 is now available for collection."</p></div>'''

M = dict(
    id="03",
    kicker="Branding",
    cover_title='Branding and<br><span class="pixel-mark">Graphic Design</span>',
    cover_size=48,
    cover_sub="How a business looks, sounds and feels — and why looking the same everywhere builds trust.",
    welcome_title='Looking the <span class="pixel-mark">part</span>.',
    welcome_lede="People judge a business in seconds by how it looks. Branding makes that first impression a good one.",
    welcome_body=[
        "You will learn what a brand is, and the pieces that make it: logo, colours, fonts and more.",
        "You will also see a complete example brand kit, and the printed and online items every business needs.",
    ],
    objectives=[
        "Explain branding and brand identity", "Explain logos, brand colours and fonts",
        "Explain a brand kit and brand guidelines", "Know business cards, brochures and letterheads",
        "Know social media creatives and packaging", "Explain why brand consistency matters",
    ],
    chapters=[
        dict(no="01", title="Brand basics", title_short="Brand basics", sprite="dino", topics=[
            dict(id="c1-1", no="1.1", toc="Branding", title="What is branding?",
                 define="Branding is how a business shapes what people think and feel about it.",
                 q1="A brand is more than a logo. It is the name, look, words and experience that people remember.",
                 q2="Many businesses sell similar things. Branding helps people remember one and choose it.",
                 q3="A brand works on three levels:",
                 notes=[("new", "Brand", "What people think and feel when they hear a business's name.")],
                 figure=(boxes([("See", "How it looks", "logo, colours, fonts, photos", "ys"), ("Hear", "How it sounds", "words, tone, slogan", "m"), ("Feel", "How it feels", "trust, quality, care", "l")]), "Three levels of a brand."),
                 q4="A strong brand builds trust, makes a business memorable, and lets it charge fair prices.",
                 example=("Restaurant", "Two cafés sell the same coffee. One has a warm name, a clear logo and friendly staff. People remember that one."),
                 nhb="Branding and graphic design, as set out in NHB's service list. Details are confirmed per project."),
            dict(id="c1-2", no="1.2", toc="Brand identity", title="What is a brand identity?",
                 define="Brand identity is the set of visual pieces that make a business recognisable.",
                 q1="It is the brand's \"face\": logo, colours, fonts, images and style.",
                 q2="People should recognise the business at a glance — on a sign, a bag or a phone screen.",
                 q3="Designers create each piece to match the brand's personality, then use them together:",
                 notes=[("new", "Visual", "Something you see: shapes, colours, pictures.")],
                 figure=(hub("Brand identity", "the brand's face", ["Logo", "Colours", "Fonts", "Photos", "Icons", "Tone of voice"], max_h=40), "The pieces that make up a brand identity."),
                 q4="A clear identity makes a small business look professional and easy to remember.",
                 example=("Clinic", "A clinic uses calm blue, a simple cross logo and clean fonts — on its sign, website and prescriptions."),
                 nhb="Creating a brand identity: logo, colours, fonts and style."),
        ]),
        dict(no="02", title="Brand building blocks", title_short="Building blocks", sprite="saguaro", topics=[
            dict(id="c2-1", no="2.1", toc="Logo", title="What is a logo?",
                 define="A logo is a small design that stands for a business — a symbol, a styled name, or both.",
                 q1="It is the business's signature. It appears on signs, websites, bills and packaging.",
                 q2="People remember pictures faster than words. A logo helps them spot the business quickly.",
                 q3="Designers create a simple shape and name style. Logos come in three main types:",
                 notes=[("tip", "Keep it simple", "A good logo still works when it's tiny or in black and white.")],
                 figure=(LOGOS, "Three logo types for Leaf &amp; Bean, an imaginary café."),
                 q4="A good logo makes the business look trustworthy and easy to recognise.",
                 example=("Startup", "A delivery startup uses a simple arrow logo. It works on the app icon, scooters and T-shirts."),
                 nhb="Logo design, with versions for different sizes and backgrounds."),
            dict(id="c2-2", no="2.2", toc="Brand colours", title="What are brand colours?",
                 define="Brand colours are the few colours a business always uses.",
                 q1="Usually 2–4 colours: one main colour, one background colour, and one or two highlight colours.",
                 q2="Colours create feelings and help people recognise a brand quickly.",
                 q3="Each colour gets a fixed code so it looks the same everywhere:",
                 notes=[("new", "Colour code", "A code like #1f4d3a that gives the exact colour.")],
                 figure=(SWATCH, "Leaf &amp; Bean's four brand colours."),
                 extra=table(["Colour", "Often linked with", "Often used by"], [["Blue", "Trust, calm", "Hospitals, banks"], ["Green", "Nature, health", "Organic food, pharmacies"], ["Red", "Energy, appetite", "Fast food, sales"]], ["20%", "36%", None]),
                 q4="The same colours everywhere make the business instantly recognisable.",
                 example=("Clothing shop", "A shop uses one deep red on its sign, bags and Instagram posts."),
                 nhb="Choosing a colour palette as part of a brand identity."),
            dict(id="c2-3", no="2.3", toc="Typography", title="What is typography?",
                 define="Typography is the choice and style of fonts (letter designs) a brand uses.",
                 q1="Fonts have personalities. Some look classic, some modern, some playful.",
                 q2="The right fonts make text easy to read and match the brand's feeling.",
                 q3="A brand picks one font for headings and one for normal text, and sticks to them:",
                 notes=[("new", "Font", "A set of letters in one design, like Arial or Georgia.")],
                 figure=(FONTS, "Three common font styles and the feeling each gives."),
                 q4="Clear, consistent fonts look professional and are easy for customers to read.",
                 example=("School", "A school uses a classic serif font for its name and a clean font for notices."),
                 nhb="Choosing fonts that match the brand and are easy to read."),
        ]),
        dict(no="03", title="Keeping the brand together", title_short="Brand kit", sprite="dinoRun", topics=[
            dict(id="c3-1", no="3.1", toc="Brand kit", title="What is a brand kit?",
                 define="A brand kit is a package of all the brand's files and basics in one place.",
                 q1="It holds the logo files, colour codes, fonts and ready-made templates.",
                 q2="Many people make things for a business. A brand kit gives them everything they need.",
                 q3="It is shared as a folder or document. Anyone making designs uses only what's inside:",
                 notes=[("new", "Template", "A ready design you fill in, like a post or bill layout.")],
                 figure=(boxes([("1", "Logo files", "all versions and sizes", "ys"), ("2", "Colours", "with exact codes", "p"), ("3", "Fonts", "headings and text", "p"), ("4", "Templates", "posts, cards, bills", "m")]), "What goes inside a brand kit."),
                 q4="Saves time, avoids mistakes and keeps everything looking the same.",
                 example=("Restaurant chain", "Five branches use one brand kit, so every menu and poster matches."),
                 nhb="A brand kit delivered with the brand identity. Contents are agreed per project."),
            dict(id="c3-2", no="3.2", toc="Brand guidelines", title="What are brand guidelines?",
                 define="Brand guidelines are the rules for using the brand correctly.",
                 q1="A short document that explains how to use the logo, colours, fonts and tone of voice.",
                 q2="Without rules, people stretch logos, change colours and the brand starts to look messy.",
                 q3="It shows clear do's and don'ts with pictures:",
                 notes=[("new", "Tone of voice", "How a brand speaks: friendly, formal, fun.")],
                 extra=table(["Do", "Don't"], [["Use the logo with space around it", "Stretch or squash the logo"], ["Use only brand colours", "Pick random colours"], ["Use the brand fonts", "Mix many different fonts"], ["Write in the brand's tone", "Switch between formal and slang"]], ["50%", None]),
                 q4="The brand stays consistent, even when different people make designs.",
                 example=("Hospital", "A hospital's guidelines make sure every department's posters look like one hospital."),
                 nhb="Brand guidelines as part of a branding project."),
            dict(page=KIT_PAGE, id="c3-3", no="3.3", toc="Example brand kit"),
        ]),
        dict(no="04", title="The brand in use", title_short="In use", sprite="cactusPair", topics=[
            dict(id="c4-1", no="4.1", toc="Business cards", title="What are business cards?",
                 define="A business card is a small printed card with a person's name, role and contact details.",
                 q1="People hand them out at meetings so others remember them and can get in touch.",
                 q2="It is a quick, professional way to share contact details face to face.",
                 q3="The front usually shows the logo. The back shows name, role, phone, email and website.",
                 notes=[("tip", "Add a QR code", "A QR code can open the website or WhatsApp.")],
                 figure=(CARD, "A Leaf &amp; Bean business card, front and back."),
                 q4="A good card looks professional and keeps the business in people's wallets.",
                 example=("Service provider", "An electrician leaves a card after every job. Customers call him again."),
                 nhb="Business card design that matches the brand."),
            dict(id="c4-2", no="4.2", toc="Brochures", title="What are brochures?",
                 define="A brochure is a printed (or PDF) booklet that explains a business and its services.",
                 q1="Often a folded sheet with sections like \"About us\", \"Services\" and \"Contact\".",
                 q2="Some customers like something to read and keep, or to share with family.",
                 q3="Designers lay out text and photos in brand colours, then print it or share it as a PDF:",
                 notes=[("new", "Tri-fold", "A sheet folded into three panels.")],
                 figure=(BROCHURE, "A tri-fold brochure in Leaf &amp; Bean's style."),
                 q4="It explains services in detail and helps customers decide.",
                 example=("School", "At admission time, a school gives parents a brochure about classes, fees and facilities."),
                 nhb="Brochure design for print and PDF."),
            dict(id="c4-3", no="4.3", toc="Letterheads", title="What are letterheads?",
                 define="A letterhead is the top (and often bottom) part of official paper, with the business's logo and details.",
                 q1="It is used for letters, quotations, invoices and certificates.",
                 q2="It makes documents look official and shows who sent them.",
                 q3="The logo and name go at the top, contact details at the bottom, and the letter in between:",
                 notes=[("new", "Invoice", "A bill sent to a customer asking for payment.")],
                 figure=(LETTER, "The parts of a letterhead."),
                 q4="Every letter and bill looks professional and trustworthy.",
                 example=("Hospital", "Reports and bills on a hospital letterhead look official and are easy to trust."),
                 nhb="Letterhead and document templates in the brand style."),
            dict(id="c4-4", no="4.4", toc="Social media creatives", title="What are social media creatives?",
                 define="Social media creatives are the images and short videos a business posts online.",
                 q1="Offer posts, new product posts, festival greetings, customer reviews and stories.",
                 q2="Social media is very visual. Good designs make people stop scrolling.",
                 q3="Designers use the brand kit to make posts in the right sizes for each platform:",
                 notes=[("new", "Creative", "A designed image or video used in marketing.")],
                 figure=(POSTS, "Three Leaf &amp; Bean posts: an offer, a new product, a review."),
                 q4="Posts that look the same build recognition every time someone scrolls past.",
                 example=("Clothing shop", "A shop posts new arrivals in the same style every week. Followers know it instantly."),
                 nhb="Social media creatives and templates designed with the brand."),
            dict(id="c4-5", no="4.5", toc="Packaging design", title="What is packaging design?",
                 define="Packaging design is how a product's box, bag, bottle or label looks.",
                 q1="It is the outside of a product: cups, boxes, bags, labels and stickers.",
                 q2="On a shelf, packaging is the first thing a customer sees. It must stand out and inform.",
                 q3="Designers combine the brand look with the needed information:",
                 notes=[("new", "Label", "Printed information stuck on a product.")],
                 figure=(PACK, "Leaf &amp; Bean packaging: a cup, a bag and a box."),
                 q4="Good packaging attracts buyers, explains the product and makes it feel worth the price.",
                 example=("Food startup", "A snack startup uses bright, clear packs. Shoppers spot them across the aisle."),
                 nhb="Packaging and label design in the brand style."),
        ]),
        dict(no="05", title="Why consistency matters", title_short="Consistency", sprite="sun", topics=[
            dict(id="c5-1", no="5.1", toc="Brand consistency", title="Why brand consistency matters",
                 define="Brand consistency means a business looks and sounds the same everywhere.",
                 q1="The same logo, colours, fonts and tone — on the sign, website, posts, bills and packaging.",
                 q2="People trust what they recognise. Mixed styles make a business look careless.",
                 q3="Use the brand kit for everything, and follow the guidelines:",
                 notes=[("rem", "Same everywhere", "Every time people see the brand, it should feel like one business.")],
                 extra=table(["Inconsistent brand", "Consistent brand"], [["Different logos on sign and website", "One logo everywhere"], ["New colours in every post", "Same brand colours"], ["Many random fonts", "Two brand fonts"], ["Formal on email, slang on Instagram", "One friendly tone"]], ["50%", None]),
                 q4="More trust, faster recognition and a more professional image.",
                 example=("Café", "Leaf &amp; Bean's cups, posts and website all match. Customers recognise it in a second."),
                 nhb="Brand identity, brand kit and guidelines that keep everything consistent — plus websites in the same style."),
        ]),
    ],
    keywords=[
        ("Brand", "What people think and feel about a business."), ("Brand guidelines", "Rules for using the brand."), ("Brand identity", "The visual face of a brand."),
        ("Brand kit", "All brand files in one place."), ("Brand colours", "The few colours a brand always uses."), ("Brochure", "A booklet about a business."),
        ("Business card", "A small card with contact details."), ("Colour code", "A code for an exact colour."), ("Consistency", "Looking the same everywhere."),
        ("Creative", "A designed image or video."), ("Font", "A set of letters in one design."), ("Invoice", "A bill asking for payment."),
        ("Label", "Printed information on a product."), ("Letterhead", "Official paper with logo and details."), ("Logo", "A design that stands for a business."),
        ("Packaging", "A product's box, bag or label."), ("QR code", "A square code a phone can scan."), ("Sans-serif", "Clean fonts without small feet."),
        ("Serif", "Classic fonts with small feet."), ("Template", "A ready design to fill in."), ("Tone of voice", "How a brand speaks."),
        ("Typography", "The choice and style of fonts."), ("Visual", "Something you see."), ("Wordmark", "A logo made of the name only."),
    ],
    revision=[
        "<strong>Brand</strong> = what people think and feel. <strong>Identity</strong> = how it looks.",
        "<strong>Logo</strong>, <strong>colours</strong> and <strong>fonts</strong> are the main building blocks.",
        "<strong>Brand kit</strong> = all the files. <strong>Guidelines</strong> = the rules.",
        "Print items: <strong>business cards</strong>, <strong>brochures</strong>, <strong>letterheads</strong>, <strong>packaging</strong>.",
        "Online items: <strong>social media creatives</strong> and the website.",
        "<strong>Consistency</strong> builds trust: same look and tone everywhere.",
    ],
    faqs=[
        ("Is a logo the same as a brand?", "No. A logo is one part of a brand. The brand is the whole experience."),
        ("How many brand colours should a business use?", "Usually 2 to 4, each with a clear job."),
        ("Can a business change its logo later?", "Yes. This is called a rebrand. It should be planned so everything changes together."),
        ("Why not just use free templates?", "They are fine to start, but many businesses use the same ones. A custom look stands out."),
    ],
    quiz=[
        dict(q="What is a brand kit?", opts=["A printer", "All brand files in one place", "A shop sign", "A type of ad"], a="B", why="It holds logos, colours, fonts and templates."),
        dict(q="Which is NOT part of brand identity?", opts=["Logo", "Colours", "Fonts", "Electricity bill"], a="D", why="The others are visual pieces of a brand."),
        dict(q="A logo made only of the business name is a…", opts=["Symbol", "Wordmark", "Label"], cols=3, a="B", why="Wordmarks are name-only logos."),
        dict(q="Brand guidelines are…", opts=["Rules for using the brand", "A price list", "A website", "An invoice"], a="A", why="They explain how to use the brand correctly."),
        dict(q="Official paper with a logo at the top is a…", opts=["Brochure", "Letterhead", "Creative"], cols=3, a="B", why="Letterheads are used for letters and bills."),
        dict(q="True or false: using a new colour in every post builds a strong brand.", tf=True, a="F", why="Consistency builds a strong brand."),
        dict(q="True or false: a good logo should still work when very small.", tf=True, a="T", why="Logos appear on tiny spaces like app icons."),
        dict(q="A bakery's sign, menu and Instagram all look different. What would you suggest?", a="—", why="Create a brand identity and brand kit, then redesign items to match."),
        dict(q="A new snack brand wants to stand out in shops. What should it focus on?", a="—", why="Packaging design that matches the brand and is clear on the shelf."),
    ],
    summary_lede="You can now explain what makes a brand, the pieces of a brand identity, and why consistency builds trust.",
    summary_points=["Branding and brand identity", "Logos, brand colours and typography", "Brand kits and brand guidelines", "Cards, brochures, letterheads, creatives and packaging", "Why brand consistency matters"],
    next=("Software and Applications", "Software, apps, dashboards, databases, CRM, ERP, e-commerce and SaaS — explained simply."),
)
