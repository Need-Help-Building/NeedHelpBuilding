import { insights, type Insight } from "./insights";
import { processStages } from "./process";
import { ctas, site } from "./site";
import { testimonials } from "./work";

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

export const nav = {
  links: [
    { label: "Services", href: "/#services" },
    { label: "Work", href: "/#work" },
    { label: "Process", href: "/#process" },
    { label: "Contact", href: "/#contact" },
  ] satisfies LinkItem[],
  cta: { label: "Start a project", href: ctas.startProject.href },
};

export const hero = {
  tag: "AI, software and technology consulting",
  title: { ink: "Engineering for businesses", violet: "that can't afford to guess" },
  intro: {
    before: "We partner with ambitious businesses to engineer ",
    strong: "digital products, intelligent systems, and technology-driven experiences",
    after: " that solve real problems.",
  },
  facts: ["Idea to production", "One team throughout"],
  cta: { label: "Start a project", href: ctas.startProject.href },
};

export const sky = {
  title: "Technology decisions, made simpler",
  subject: {
    src: "/images/founders.webp",
    alt: "NHB co-founders Divy Shukla and Suyash Shukla, arms crossed, rising out of the clouds.",
    width: 1434,
    height: 971,
  } satisfies Img,
  services: [
    { label: "AI & agents", href: "/services/ai-agents" },
    { label: "Automation", href: "/services/ai-development" },
    { label: "Product engineering", href: "/services/software-development" },
  ] satisfies LinkItem[],
};

export const measure = {
  title: { ink: "A difference", violet: "you can measure" },
  intro: "Put your own numbers in and see how much time a repetitive task takes from your team each year.",
};

export interface SliderField {
  id: "tasks" | "minutes" | "rate";
  label: string;
  min: number;
  max: number;
  step: number;
  value: number;
  /** Prefix shown before the number, e.g. a currency sign. */
  prefix?: string;
}

export const calculator = {
  title: "What is manual work costing you?",
  fields: [
    { id: "tasks", label: "Repetitive tasks per week", min: 5, max: 500, step: 5, value: 40 },
    { id: "minutes", label: "Minutes per task", min: 1, max: 120, step: 1, value: 15 },
    { id: "rate", label: "Cost per hour", min: 100, max: 5000, step: 50, value: 500, prefix: "₹" },
  ] satisfies SliderField[],
  results: { month: "Hours per month", year: "Hours per year", cost: "Cost per year" },
  note: "An estimate from the numbers you enter, over 52 weeks. It shows what the work costs today, not what you would save.",
};

export const why = {
  image: {
    src: "/images/desk-evening-light.webp",
    alt: "A laptop on a wooden desk in low evening sunlight, next to a potted plant.",
    width: 1200,
    height: 1040,
  } satisfies Img,
  caption: "Still at the desk, finishing work a system could do?",
  pill: { label: "Talk it through", href: "/#contact" } satisfies LinkItem,
  title: "Why choose NHB",
  body: "Most businesses don't need more developers. They need someone who understands the problem, recommends an architecture that fits it, and then builds it properly.",
};

/** Published storefronts, names, links and descriptions as listed on teamy.in. */
export interface Storefront {
  name: string;
  url: string;
  description: string;
  image: string;
}

export const storefronts: Storefront[] = [
  { name: "Zoff", url: "https://zofffoods.com/", description: "Spices, masalas and dry fruits, sold direct to kitchens across India.", image: "/images/work/zoff.webp" },
  { name: "Bummer", url: "https://bummer.in/", description: "Innerwear and comfort wear in soft, breathable micromodal.", image: "/images/work/bummer.webp" },
  { name: "Marbleous", url: "https://www.themarbleous.com/", description: "Handcrafted marble home décor and serveware from Jaipur.", image: "/images/work/marbleous.webp" },
  { name: "True Diamond", url: "https://truediamond.in/", description: "Lab-grown diamond rings, earrings and everyday fine jewellery.", image: "/images/work/true-diamond.webp" },
  { name: "Beyoung", url: "https://www.beyoung.in/", description: "Everyday fashion for men and women, shipped across India.", image: "/images/work/beyoung.webp" },
  { name: "Kimti", url: "https://kimti.in/", description: "Anti-tarnish, 18K gold-plated jewellery for every day.", image: "/images/work/kimti.webp" },
  { name: "Gems for Luck", url: "https://www.gemsforluck.com/", description: "Certified gemstones, rudraksha and spiritual products.", image: "/images/work/gems-for-luck.webp" },
  { name: "Ganges", url: "https://ganges.world/", description: "Shoppers worldwide buy from Indian stores and artisans, with international shipping.", image: "/images/work/ganges.webp" },
  { name: "haat", url: "https://haatglobal.com/", description: "A premium marketplace for products made in India, with verified sellers.", image: "/images/work/haat.webp" },
];

export const work = {
  title: "Our work",
  intro: "Live shops you can open, browse and buy from today.",
  credit: { label: "Storefronts from Teamy's portfolio", href: "https://www.teamy.in" } satisfies LinkItem,
};

export const highlights = {
  title: "What we build and how",
  storefronts: {
    figure: String(storefronts.length),
    label: "Live storefronts",
    image: { src: "/images/work/marbleous.webp", alt: "The Marbleous storefront homepage.", width: 1200, height: 750 } satisfies Img,
    href: "/#work",
  },
  products: [
    {
      title: "Voice agents that pick up",
      body: "Caller OS answers and places phone calls in natural speech, including Hinglish, using the business's own data.",
      /**
       * On 24 Dec 2026 https://caller.work showed a GoDaddy page offering the domain for auction, so this goes to
       * the case study. Change it back once the domain is live again.
       */
      link: { label: "See Caller OS", href: "/work/caller-os" } satisfies LinkItem,
    },
    {
      title: "A store in minutes",
      body: "YourStoreHere takes independent sellers from product photos to a working online shop, with checkout and an order dashboard.",
      link: { label: "Open YourStoreHere", href: "https://yourstorehere.vercel.app" } satisfies LinkItem,
    },
  ],
  process: {
    figure: String(processStages.length),
    label: "Stages, from discovery to launch and beyond",
    stages: processStages.map((s) => s.name),
    image: { src: "/images/process-staircase.webp", alt: "A curved staircase seen from above.", width: 800, height: 620 } satisfies Img,
  },
};

export const quotes = {
  title: "From founders we've built with",
  items: testimonials,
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
  primary: { label: "Book a consultation", href: `mailto:${site.email}` } satisfies LinkItem,
  secondary: { label: "WhatsApp us", href: site.whatsapp } satisfies LinkItem,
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
