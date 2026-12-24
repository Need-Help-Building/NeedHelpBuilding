/**
 * Country pages (/locations/<slug>). Each one must say something only true of that country: one page per market,
 * not the same text with the name swapped, which search engines treat as doorway pages. NHB works remotely from
 * India, so never imply a local office, local clients or a local registration.
 */

export interface Country {
  slug: string;
  name: string;
  /** Name as used mid-sentence, e.g. "the UK". */
  inText: string;
  code: string;
  headline: string;
  intro: string;
  /** Checked against UTC offsets; both seasons given where the clocks change. */
  time: { title: string; body: string };
  plan: { title: string; body: string }[];
  /** Keys into content/home.ts storefronts, plus "Maya Hospital". */
  work: string[];
  workIntro: string;
  faq: { q: string; a: string }[];
}

const scope = "It depends on scope. Tell us what you need on the enquiry form or a call, and we'll reply with what it would take before you commit to anything.";

export const countries: Country[] = [
  {
    slug: "india",
    name: "India",
    inText: "India",
    code: "IN",
    headline: "Software development company in India",
    intro: "Websites, online stores, apps and AI agents for Indian businesses, built for how people here actually pay, message and browse.",
    time: { title: "Same working day", body: "We're in the same time zone and speak Hindi and English, so most questions are settled on a call or on WhatsApp the day they come up." },
    plan: [
      { title: "UPI, cards and cash on delivery", body: "Checkout has to handle all three, along with failed UPI payments and COD orders that need confirming before they ship." },
      { title: "WhatsApp first", body: "Customers ask, order and complain on WhatsApp. We connect it to your store or CRM so replies don't depend on one phone." },
      { title: "Hindi and English", body: "Maya Hospital's site opens with a language choice. If your customers read Hindi first, we design for that from the start." },
      { title: "GST and personal data", body: "Invoices need the right GST details, and the Digital Personal Data Protection Act shapes how you ask for and store customer data." },
    ],
    work: ["Maya Hospital", "Zoff", "Beyoung"],
    workIntro: "All of these serve customers in India today.",
    faq: [
      { q: "Do you work with small businesses in India?", a: "Yes. A clinic, a local brand and a funded startup need different things, so we start with the problem and recommend the simplest system that solves it." },
      { q: "Can the website be in Hindi as well as English?", a: "Yes. We built Maya Hospital's website in both, with the visitor choosing a language on the first visit." },
      { q: "What does a project cost?", a: scope },
    ],
  },
  {
    slug: "united-arab-emirates",
    name: "UAE",
    inText: "the UAE",
    code: "AE",
    headline: "Software development company for the UAE",
    intro: "Online stores, web apps and AI agents for businesses in Dubai, Abu Dhabi and across the Emirates, delivered by one engineering team.",
    time: { title: "Only 1.5 hours apart", body: "10:00 in Dubai is 11:30 in India, all year round. Your working day and ours overlap almost completely, Monday to Friday." },
    plan: [
      { title: "Arabic and English", body: "Arabic reads right to left, which changes layout, forms and icons. It is far cheaper to design for both at the start than to add it later." },
      { title: "Cards and cash on delivery", body: "Many shoppers still choose to pay at the door. Orders, returns and reconciliation need to cope with both." },
      { title: "VAT on every invoice", body: "Prices, invoices and reports need to show 5% VAT correctly, including for exports and free-zone sales." },
      { title: "Personal data", body: "The federal data protection law, and separate rules in the DIFC and ADGM free zones, affect where and how you store customer records." },
    ],
    work: ["Ganges", "True Diamond", "haat"],
    workIntro: "Commerce that sells jewellery and Indian-made products, including to shoppers abroad.",
    faq: [
      { q: "Can you build an Arabic version of our website?", a: "We can design and build right-to-left layouts alongside English. You provide or approve the Arabic text, because a native speaker should have the final say." },
      { q: "How do we work together from the UAE?", a: "Remotely from India, with video calls in your working hours, preview builds you can open yourself, and written updates." },
      { q: "What does a project cost?", a: scope },
    ],
  },
  {
    slug: "united-kingdom",
    name: "UK",
    inText: "the UK",
    code: "GB",
    headline: "Software development company for the UK",
    intro: "Web platforms, automation and AI agents for UK businesses that want senior engineers on the call, not an account manager.",
    time: { title: "Your morning is our afternoon", body: "10:00 in London is 15:30 in India in winter and 14:30 in summer. Morning calls suit both sides, and work continues before you log on." },
    plan: [
      { title: "UK GDPR", body: "Decide early what personal data you collect, why, how long you keep it and which processors touch it. That includes any AI model provider." },
      { title: "Cookies and consent", body: "Analytics and advertising cookies need consent before they load, so the site has to work well for people who say no." },
      { title: "Accessibility", body: "The Equality Act covers digital services. We build with semantic HTML, keyboard support and readable contrast from the first screen." },
      { title: "Systems you already have", body: "Most projects connect to something: accounting, a CRM or an older internal tool. We map those links before quoting." },
    ],
    work: ["Ganges", "Marbleous", "Maya Hospital"],
    workIntro: "Work you can open and judge for yourself.",
    faq: [
      { q: "Will you sign a data processing agreement?", a: "Raise it on the first call. If the project involves personal data, we agree in writing who handles what before any of it is shared." },
      { q: "Can you take over an existing codebase?", a: "Yes. We review it first, then give you a written plan of what we'd change and why." },
      { q: "What does a project cost?", a: scope },
    ],
  },
  {
    slug: "united-states",
    name: "USA",
    inText: "the US",
    code: "US",
    headline: "Software development company for the USA",
    intro: "AI agents, SaaS products and custom platforms for US founders and growing companies, engineered for production rather than the demo.",
    time: { title: "An overnight rhythm", body: "9:00 in New York is 19:30 in India in winter and 18:30 in summer. We talk in your morning, and you wake up to the next build." },
    plan: [
      { title: "Privacy differs by state", body: "California's CCPA is the best known of many state laws. Knowing where your users are decides what your product has to offer them." },
      { title: "Health data", body: "If you handle patient information, HIPAA affects hosting, logging and every vendor you use, including AI providers. It has to be in the first design." },
      { title: "Accessibility", body: "ADA claims over websites are common. Keyboard support, labels and contrast are part of our build, not a plugin added later." },
      { title: "Sales tax", body: "Rates and rules change by state and product, so stores and subscriptions usually need a tax service connected to checkout." },
    ],
    work: ["Ganges", "haat", "Bummer"],
    workIntro: "Consumer products and marketplaces, live and open to inspect.",
    faq: [
      { q: "How does the time difference work in practice?", a: "We hold a fixed call in your morning, which is evening in India. Between calls you get preview builds and written updates, so nothing waits on a meeting." },
      { q: "Do you work with early-stage startups?", a: "Yes, on a paid basis. For a few selected startups we also act as technical co-founder for an agreed equity stake." },
      { q: "What does a project cost?", a: scope },
    ],
  },
  {
    slug: "canada",
    name: "Canada",
    inText: "Canada",
    code: "CA",
    headline: "Software development company for Canada",
    intro: "Websites, internal systems and automation for Canadian businesses, in English and French when your customers need both.",
    time: { title: "Mornings in Toronto, evenings here", body: "9:00 in Toronto is 19:30 in India in winter and 18:30 in summer. One morning call a week keeps decisions moving, with updates in between." },
    plan: [
      { title: "English and French", body: "Quebec's language law expects French to be available there. We structure content so both languages are edited in one place." },
      { title: "PIPEDA and Quebec's Law 25", body: "Federal and provincial privacy rules overlap. Consent, breach records and where data is stored are worth settling before the build." },
      { title: "GST, HST and PST", body: "Tax changes by province, so checkout and invoicing need the buyer's province, not a single rate." },
      { title: "Accessibility", body: "Ontario's AODA sets web standards for many organisations. We build towards the same WCAG guidelines it refers to." },
    ],
    work: ["Marbleous", "Ganges", "Gems for Luck"],
    workIntro: "Online stores with large catalogues, live today.",
    faq: [
      { q: "Can you build a bilingual English and French site?", a: "Yes. We build the structure for both languages. You provide or approve the French text, so it reads naturally to your customers." },
      { q: "Can you automate work between the tools we already use?", a: "Usually, yes. If your tools have an API or an n8n, Make or Zapier connector, we can connect them. If not, we'll tell you what it would take." },
      { q: "What does a project cost?", a: scope },
    ],
  },
];

export const locationsPage = {
  title: "Where we work",
  intro: "We work from India with businesses in these markets. Each page covers the time difference and what to plan for in that country.",
  legalNote: "We're engineers, not lawyers. Treat this as a checklist to take to your own adviser.",
};

export function getCountry(slug: string) {
  return countries.find((c) => c.slug === slug);
}
