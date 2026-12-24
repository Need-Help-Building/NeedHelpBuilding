import { aiCapabilities, architectureLayers } from "./ai";
import { openRoles, urgentRoles } from "./careers";
import { differentiators, referral, team } from "./company";
import { coFounderProgramme, consultingTopics } from "./consulting";
import { homeFaq } from "./faq";
import { industries as industryList, type IndustryGlyph } from "./industries";
import { insights, type Insight } from "./insights";
import { countries } from "./locations";
import { processStages } from "./process";
import { site } from "./site";
import { techCategories } from "./stack";
import { getProject, testimonials } from "./work";

/**
 * All copy for the landing page (app/(home)). Facts shared with the rest of the site (contact details, quotes,
 * blog posts, process stages) are imported from their own files so they are only written once.
 */

export interface Img {
  src: string;
  alt: string;
  width: number;
  height: number;
}

export interface LinkItem {
  label: string;
  href: string;
}

export const seo = {
  title: "NeedHelpBuilding | AI, Software & Technology Consulting",
  description:
    "NHB engineers digital products, AI agents and automation for ambitious businesses. One team throughout, from the first idea to production.",
};

export const logo: Img = { src: "/images/nhb-logo.png", alt: "NHB", width: 395, height: 160 };

/** Where every "talk to us" button goes: the enquiry form at the foot of the page. */
const contactHref = "/#contact";

export const nav = {
  links: [
    { label: "Work", href: "/#work" },
    { label: "Services", href: "/#services" },
    { label: "Industries", href: "/#industries" },
    { label: "Process", href: "/#process" },
    { label: "Blog", href: "/blog" },
    { label: "Careers", href: "/careers", badge: urgentRoles.length > 0 ? "Hiring" : undefined },
  ] as (LinkItem & { badge?: string })[],
  cta: { label: "Let's talk", href: contactHref },
};

export const hero = {
  title: { plain: "Engineering for businesses", accent: "that can't afford to guess" },
  intro: "We partner with ambitious businesses to engineer digital products, intelligent systems, and technology-driven experiences that solve real problems.",
  cta: { label: "Start a project", href: contactHref } satisfies LinkItem,
  secondary: { label: "See our work", href: "/#work" } satisfies LinkItem,
  /** Curved cards carrying real project screens. Rendered artwork, see CREDITS.md. */
  image: { desktop: "/images/hero-desktop.webp", mobile: "/images/hero-mobile.webp" },
};

/** Roles marked `urgent` in content/careers.ts. The ribbon and nav badge disappear when there are none. */
export const hiring = {
  label: "We're hiring",
  roles: urgentRoles.map((r) => ({ label: r.title, href: `/careers/${r.slug}` })),
  cta: { label: "Apply now", href: urgentRoles.length === 1 ? `/careers/${urgentRoles[0].slug}` : "/careers#roles" } satisfies LinkItem,
};

export type ServiceArt = "agents" | "automation" | "engineering" | "consulting";

export interface Service {
  art: ServiceArt;
  title: string;
  body: string;
  /** Small heading above the chips. */
  chipsLabel: string;
  chips: string[];
  href: string;
}

export const services = {
  title: "What we can build for you",
  intro: "Four ways we work. Pick one, or bring the problem and we'll help you choose.",
  quote: "Get a quote",
  view: "View service",
  items: [
    {
      art: "agents",
      title: "AI & agents",
      body: "Agents, retrieval systems and generative AI engineered for production, not demos. They call tools, check their work and know when to ask a human.",
      chipsLabel: "Tech stack",
      chips: ["OpenAI", "Anthropic", "Gemini", "Vector databases"],
      href: "/services/ai-agents",
    },
    {
      art: "automation",
      title: "Business automation",
      body: "Workflows that move data, documents and decisions between your tools without manual handoffs, from CRM updates to WhatsApp replies.",
      chipsLabel: "Tech stack",
      chips: ["n8n", "Make", "Zapier", "Custom integrations"],
      href: "/services/ai-development",
    },
    {
      art: "engineering",
      title: "Product engineering",
      body: "Websites, web apps, SaaS products and internal systems with clean architecture, built to stay fast and maintainable as you grow.",
      chipsLabel: "Tech stack",
      chips: ["Next.js", "React", "Node.js", "PostgreSQL"],
      href: "/services/software-development",
    },
    {
      art: "consulting",
      title: "Technology consulting",
      body: "Architecture, stack and AI-readiness decisions made before the money is spent, by the people who will be accountable for the build.",
      chipsLabel: "What you get",
      chips: ["Architecture review", "Stack choice", "MVP scope", "Fractional CTO"],
      href: "/services/tech-consultancy",
    },
  ] satisfies Service[],
};

export const why = {
  image: {
    src: "/images/desk-evening-light.webp",
    alt: "A laptop on a wooden desk in low evening sunlight, next to a potted plant.",
    width: 1200,
    height: 1040,
  } satisfies Img,
  title: "Why choose NHB",
  body: "Most businesses don't need more developers. They need someone who understands the problem, recommends an architecture that fits it, and then builds it properly.",
  statement: team.statement,
  points: differentiators,
};

/**
 * Published storefronts. Names, links, categories and Shark Tank seasons are as listed on teamy.in.
 * The first two are shown largest.
 */
export interface Storefront {
  name: string;
  url: string;
  category: string;
  description: string;
  image: string;
  /** Season of Shark Tank India the brand appeared on. */
  sharkTank?: string;
}

export const storefronts: Storefront[] = [
  { name: "Ganges", url: "https://ganges.world/", category: "Cross-border e-commerce", description: "Shoppers worldwide buy from Indian stores and artisans, with international shipping.", image: "/images/work/ganges.webp" },
  { name: "Zoff", url: "https://zofffoods.com/", category: "Food & spices", sharkTank: "Season 2", description: "Spices, masalas and dry fruits, sold direct to kitchens across India.", image: "/images/work/zoff.webp" },
  { name: "Marbleous", url: "https://www.themarbleous.com/", category: "Home décor", sharkTank: "Season 5", description: "Handcrafted marble home décor and serveware from Jaipur.", image: "/images/work/marbleous.webp" },
  { name: "Bummer", url: "https://bummer.in/", category: "Comfort wear", sharkTank: "Season 1", description: "Innerwear and comfort wear in soft, breathable micromodal.", image: "/images/work/bummer.webp" },
  { name: "True Diamond", url: "https://truediamond.in/", category: "Fine jewellery", description: "Lab-grown diamond rings, earrings and everyday fine jewellery.", image: "/images/work/true-diamond.webp" },
  { name: "Beyoung", url: "https://www.beyoung.in/", category: "Fashion", description: "Everyday fashion for men and women, shipped across India.", image: "/images/work/beyoung.webp" },
  { name: "Kimti", url: "https://kimti.in/", category: "Jewellery", description: "Anti-tarnish, 18K gold-plated jewellery for every day.", image: "/images/work/kimti.webp" },
  { name: "Gems for Luck", url: "https://www.gemsforluck.com/", category: "Spiritual & wellness", description: "Certified gemstones, rudraksha and spiritual products.", image: "/images/work/gems-for-luck.webp" },
  { name: "haat", url: "https://haatglobal.com/", category: "Global marketplace", description: "A premium marketplace for products made in India, with verified sellers.", image: "/images/work/haat.webp" },
];

const mayaHospital = getProject("maya-hospital");
if (!mayaHospital?.image) throw new Error('"maya-hospital" is missing from content/work.ts');

export const work = {
  title: "Our work",
  intro: "Websites and online stores that people use every day. Open any of them.",
  lead: {
    name: mayaHospital.name,
    category: mayaHospital.category,
    headline: "Finding the right doctor, in your own language",
    summary: mayaHospital.summary,
    built: mayaHospital.built.slice(0, 3),
    image: mayaHospital.image as Img,
    phone: { src: "/images/work/maya-hospital-mobile.webp", alt: "The same page on a phone, with Call, WhatsApp and Book buttons fixed at the bottom.", width: 600, height: 1191 } satisfies Img,
    links: [
      { label: "Read the case study", href: "/work/maya-hospital" },
      { label: "Open the live site", href: "https://mayahospital.care" },
    ] satisfies LinkItem[],
  },
  /** Every fact and figure here is Teamy's own, as published on teamy.in, and is labelled as such on the page. */
  teamy: {
    name: "Teamy",
    category: "Web & AI studio for D2C brands",
    headline: "Online stores, built to sell",
    summary: "Custom-coded online stores and WhatsApp AI agents that confirm COD orders, answer customers and bring back abandoned carts.",
    facts: [
      { value: "450+", label: "projects" },
      { value: "5+", label: "years with D2C brands" },
      { value: "4.9/5", label: "from clients" },
    ],
    source: "Teamy's figures, from teamy.in",
    image: { src: "/images/work/teamy.webp", alt: "Teamy homepage with the headline Your store, built to sell. Your WhatsApp, answering 24/7.", width: 1400, height: 875 } satisfies Img,
    link: { label: "Visit teamy.in", href: "https://www.teamy.in" } satisfies LinkItem,
  },
  storefrontsTitle: `${storefronts.length} live stores from Teamy's portfolio`,
note: "Shark Tank is a trademark of Sony Pictures Networks India. NHB is not affiliated with the show.",
};

export const ai = {
  title: "AI built like software",
  intro: "Every system we ship runs through the same seven layers, so it can be tested, traced and trusted.",
  layers: architectureLayers.map(({ id, index, name, role }) => ({ id, index, name, role })),
  capabilities: aiCapabilities,
  link: { label: "More about AI development", href: "/services/ai-development" } satisfies LinkItem,
};

const industryPhotos: Record<IndustryGlyph, string> = {
  healthcare: "Department cards on Maya Hospital's website.",
  education: "An empty lecture hall with rows of desks facing a screen.",
  retail: "A market stall stacked with brass lamps and metalware.",
  hospitality: "A bright café with blue and yellow cushions along the wall.",
  finance: "Close-up of the keys on a financial calculator.",
  manufacturing: "Two tall towers of a cement plant behind trees.",
  startups: "A shared workspace with white tables and yellow chairs.",
  services: "A meeting room with yellow chairs around a long table.",
};

export const industries = {
  title: "Industries we work with",
  intro: "The same engineering, shaped around how each business actually runs.",
  all: { label: "See all industries", href: "/industries" } satisfies LinkItem,
  items: industryList.map((i) => ({
    slug: i.slug,
    name: i.name,
    summary: i.summary,
    solutions: i.solutions.slice(0, 3),
    evidence: i.slug === "healthcare" ? i.evidence : undefined,
    image: {
      src: `/images/industries/${i.slug}.webp`,
      alt: industryPhotos[i.slug],
      width: 960,
      height: 720,
    } satisfies Img,
  })),
};

export const stack = {
  title: "Tools we work with",
  intro: "Chosen for the job, not the hype cycle.",
  categories: techCategories.map((c) => ({ id: c.id, label: c.label, intent: c.intent, items: c.items.map((t) => t.name) })),
};

export const consulting = {
  title: "Questions we help you answer",
  intro: "Pick the one that sounds like you. Each ends in something you can use, whoever builds it.",
  topics: consultingTopics,
  cta: { label: "Ask us yours", href: contactHref } satisfies LinkItem,
  coFounder: coFounderProgramme,
};

export const process = {
  title: "How a project runs",
  intro: "Seven stages, one team. You always know what happens next and what you'll get.",
  stages: processStages.map(({ index, name, summary }) => ({ index, name, summary })),
  image: { src: "/images/process-staircase.webp", alt: "A curved staircase seen from above.", width: 800, height: 620 } satisfies Img,
};

export const faq = {
  title: "Common questions",
  intro: "Can't find yours?",
  link: { label: "Ask us directly", href: `mailto:${site.email}` } satisfies LinkItem,
  items: homeFaq,
};

export const careers = {
  title: "Build with us",
  body: "Work directly with the founders on products that real businesses use.",
  roles: openRoles.map((r) => ({ title: r.title, meta: `${r.type} · ${r.workMode}`, href: `/careers/${r.slug}` })),
  all: { label: "See careers at NHB", href: "/careers" } satisfies LinkItem,
};

export const quotes = {
  title: "From founders we've built with",
  items: testimonials,
  referral,
};

const covers: Record<string, string> = {
  "agents-need-boundaries": "/images/blog/agents-need-boundaries.webp",
  "build-buy-or-integrate": "/images/blog/build-buy-or-integrate.webp",
  "your-rag-prototype-works": "/images/blog/your-rag-prototype-works.webp",
};

export const blog = {
  title: "Latest from the blog",
  all: { label: "See all posts", href: "/blog" } satisfies LinkItem,
  posts: insights
    .filter((p): p is Insight & { date: string } => p.date !== null && p.slug in covers)
    .slice(0, 3)
    .map((p) => ({ ...p, cover: covers[p.slug] })),
};

export const closing = {
  title: "The right conversation can change your business.",
  note: "You'll talk to the founders, Divy and Suyash Shukla.",
  image: "/images/closing-cards.webp",
  subject: {
    src: "/images/founders.webp",
    alt: "NHB co-founders Divy Shukla and Suyash Shukla, arms crossed.",
    width: 1434,
    height: 971,
  } satisfies Img,
};

/** The enquiry form opens WhatsApp or the visitor's email app with the details filled in. Nothing is stored. */
export const enquiry = {
  title: "Tell us what you need",
  needs: ["AI or an AI agent", "Automation", "A website or web app", "An online store", "Technology advice", "Something else"],
  labels: { name: "Your name", business: "Business name", optional: "optional", need: "What do you need?", details: "What are you trying to solve?" },
  errors: { name: "Please add your name.", details: "Please add a line about the project." },
  whatsapp: "Send on WhatsApp",
  email: "Send by email",
  hint: "Opens WhatsApp or your email app with everything filled in. You press send.",
  call: { label: `Call ${site.phone.display}`, href: `tel:${site.phone.e164}` } satisfies LinkItem,
};

export const chat = {
  name: "NHB assistant",
  greeting: "Hi, I'm NHB's assistant. Ask me about our services, work, process or careers. I can also pass your question to the founders.",
  teaser: "Need a website, an app or an AI agent? Ask me anything.",
  suggestions: ["What can you build for me?", "Show me your work", "How does a project start?", "Are you hiring?"],
  placeholder: "Type your question",
  disclaimer: "Automated answers. For anything important, talk to us.",
  failed: "I couldn't answer just now. You can message the founders directly.",
};

export const footer = {
  line: site.descriptor,
  columns: [
    {
      title: "Services",
      links: [
        { label: "AI agents", href: "/services/ai-agents" },
        { label: "AI development", href: "/services/ai-development" },
        { label: "Software development", href: "/services/software-development" },
        { label: "Technology consulting", href: "/services/tech-consultancy" },
      ],
    },
    { title: "Where we work", links: [...countries.map((c) => ({ label: c.name, href: `/locations/${c.slug}` })), { label: "All locations", href: "/locations" }] },
    {
      title: "Company",
      links: [
        { label: "About", href: "/about" },
        { label: "Industries", href: "/industries" },
        { label: "Careers", href: "/careers" },
        { label: "Blog", href: "/blog" },
        { label: "Sitemap", href: "/sitemap" },
      ],
    },
    {
      title: "Contact",
      links: [
        { label: site.email, href: `mailto:${site.email}` },
        { label: site.phone.display, href: `tel:${site.phone.e164}` },
        { label: "WhatsApp", href: site.whatsapp },
        { label: "Instagram", href: site.instagram },
      ],
    },
  ] satisfies { title: string; links: LinkItem[] }[],
};
