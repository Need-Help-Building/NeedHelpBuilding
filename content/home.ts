import { openRoles, urgentRoles } from "./careers";
import { homeFaq } from "./faq";
import { insights, type Insight } from "./insights";
import { processStages } from "./process";
import { ctas, site } from "./site";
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

export const nav = {
  links: [
    { label: "Services", href: "/#services" },
    { label: "Work", href: "/#work" },
    { label: "Process", href: "/#process" },
    { label: "Careers", href: "/careers", badge: urgentRoles.length > 0 ? "Hiring" : undefined },
    { label: "Contact", href: "/#contact" },
  ] as (LinkItem & { badge?: string })[],
  cta: { label: "Start a project", href: ctas.startProject.href },
};

export const hero = {
  tag: "AI, software and technology consulting",
  title: { ink: "Engineering for businesses", accent: "that can't afford to guess" },
  intro: {
    before: "We partner with ambitious businesses to engineer ",
    strong: "digital products, intelligent systems, and technology-driven experiences",
    after: " that solve real problems.",
  },
  facts: ["Idea to production", "One team throughout"],
  cta: { label: "Start a project", href: ctas.startProject.href },
};

/** Roles marked `urgent` in content/careers.ts. The ribbon and nav badge disappear when there are none. */
export const hiring = {
  label: "We're hiring",
  roles: urgentRoles.map((r) => ({ label: r.title, href: `/careers/${r.slug}` })),
  cta: { label: "Apply now", href: urgentRoles.length === 1 ? `/careers/${urgentRoles[0].slug}` : "/careers#roles" } satisfies LinkItem,
};

export type ServiceIconName = "agents" | "automation" | "engineering" | "consulting";

export interface Service extends LinkItem {
  icon: ServiceIconName;
  title: string;
  body: string;
}

export const services = {
  title: "What we can build for you",
  items: [
    {
      icon: "agents",
      label: "AI & agents",
      title: "AI that does the work",
      body: "Agents, retrieval systems and generative AI engineered for production, not demos.",
      href: "/services/ai-agents",
    },
    {
      icon: "automation",
      label: "Automation",
      title: "No more manual handoffs",
      body: "Workflows that move data, documents and decisions between your tools.",
      href: "/services/ai-development",
    },
    {
      icon: "engineering",
      label: "Product engineering",
      title: "Products built to last",
      body: "Custom platforms, SaaS products and internal systems with clean architecture.",
      href: "/services/software-development",
    },
    {
      icon: "consulting",
      label: "Tech consulting",
      title: "Decisions before budget",
      body: "Architecture, stack and AI-readiness decisions made before the money is spent.",
      href: "/services/tech-consultancy",
    },
  ] satisfies Service[],
};

export const measure = {
  title: { ink: "A difference", accent: "you can measure" },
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
  intro: "Products we've designed, engineered and launched, from voice agents to online stores.",
  storefrontsTitle: `${storefronts.length} live shops you can buy from today`,
  credit: { label: "Storefronts from Teamy's portfolio", href: "https://www.teamy.in" } satisfies LinkItem,
};

export interface FeaturedProject {
  name: string;
  category: string;
  headline: string;
  summary: string;
  built: string[];
  image: Img;
  tone: "night" | "sun" | "accent";
  links: LinkItem[];
}

function project(slug: string) {
  const found = getProject(slug);
  if (!found) throw new Error(`Unknown project "${slug}" in content/home.ts`);
  return found;
}

/** Names, summaries and build lists come from content/work.ts. */
const callerOs = project("caller-os");
const yourStoreHere = project("yourstorehere");
const ganges = project("ganges");

export const featured: FeaturedProject[] = [
  {
    name: callerOs.name,
    category: callerOs.category,
    headline: "Voice agents that pick up",
    summary: callerOs.summary,
    built: [callerOs.built[1], callerOs.built[3], callerOs.built[5]],
    image: { src: "/images/products/caller-os.webp", alt: "Caller OS website with a live transcription panel.", width: 1280, height: 650 },
    tone: "night",
    /**
     * On 24 Dec 2026 https://caller.work showed a GoDaddy page offering the domain for auction, so only the case
     * study is linked. Add the domain back once it is live again.
     */
    links: [{ label: "Read the case study", href: "/work/caller-os" }],
  },
  {
    name: yourStoreHere.name,
    category: yourStoreHere.category,
    headline: "A store in minutes",
    summary: yourStoreHere.summary,
    built: [yourStoreHere.built[1], yourStoreHere.built[2], yourStoreHere.built[4]],
    image: { src: "/images/products/yourstorehere.webp", alt: "YourStoreHere demo grocery shop with search, categories and a cart.", width: 1400, height: 669 },
    tone: "sun",
    links: [
      { label: "Open the live site", href: "https://yourstorehere.vercel.app" },
      { label: "Case study", href: "/work/yourstorehere" },
    ],
  },
  {
    name: ganges.name,
    category: ganges.category,
    headline: "From concept to launch",
    summary: ganges.summary,
    built: ganges.built,
    image: { src: "/images/work/ganges.webp", alt: "Ganges homepage with the headline Shop like you are in India.", width: 1200, height: 750 },
    tone: "accent",
    links: [
      { label: "Open the live site", href: "https://ganges.world/" },
      { label: "Case study", href: "/work/ganges" },
    ],
  },
];

/** Screens rising out of the hero clouds, back to front. */
export const sky = {
  title: "Technology decisions, made simpler",
  screens: [featured[2].image, featured[0].image, featured[1].image],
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
  tag: "Careers",
  title: "Build with us",
  body: "Work directly with the founders on products that real businesses use.",
  roles: openRoles.map((r) => ({ title: r.title, meta: `${r.type} · ${r.workMode}`, href: `/careers/${r.slug}` })),
  all: { label: "See careers at NHB", href: "/careers" } satisfies LinkItem,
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
  note: "You'll talk to the founders, Divy and Suyash Shukla.",
  subject: {
    src: "/images/founders.webp",
    alt: "NHB co-founders Divy Shukla and Suyash Shukla, arms crossed, rising out of the clouds.",
    width: 1434,
    height: 971,
  } satisfies Img,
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
