import "server-only";
import { aiCapabilities } from "@/content/ai";
import { openRoles } from "@/content/careers";
import { differentiators, referral, team } from "@/content/company";
import { coFounderProgramme, consultingTopics } from "@/content/consulting";
import { homeFaq } from "@/content/faq";
import { services, storefronts, work, type LinkItem } from "@/content/home";
import { industries } from "@/content/industries";
import { countries } from "@/content/locations";
import { processStages } from "@/content/process";
import { serviceGroups } from "@/content/services";
import { site, whatsapp } from "@/content/site";
import { techCategories } from "@/content/stack";

/**
 * What the chat assistant knows, all taken from the site's own content files, and the search that answers from it.
 * The search needs no API key. When one is set, app/api/chat uses the same facts to ground Claude's answers.
 */

interface Entry {
  /** Words a visitor might use, Hinglish included. */
  keywords: string;
  text: string;
  links: LinkItem[];
  /** Raise for questions with one clear intent (price, time, a country), so they beat the general topic words around them. */
  weight?: number;
}

const form: LinkItem = { label: "Open the enquiry form", href: "/#contact" };
const wa: LinkItem = { label: "WhatsApp us", href: site.whatsapp };
const growth = serviceGroups.find((g) => g.title === "Digital Growth")!;
const list = (items: string[]) => (items.length < 2 ? items.join("") : `${items.slice(0, -1).join(", ")} and ${items.at(-1)}`);

const entries: Entry[] = [
  {
    keywords: "hi hello hey namaste namaskar hii good morning evening",
    text: "Hello! Ask me what we build, what we've made, how a project runs, or about open roles.",
    links: [],
  },
  {
    keywords: "services service build make offer provide help karte banate kaam sewa software development company do",
    text: `We work in four areas: ${list(services.items.map((s) => s.title.replace(/^(?!AI)./, (c) => c.toLowerCase())))}. ${homeFaq[1].a}`,
    links: [{ label: "See all services", href: "/#services" }, form],
  },
  ...services.items.map((s, i) => ({
    keywords: ["ai agent agents chatbot bot rag llm gpt claude generative voice calling artificial intelligence", "automation automate workflow crm zapier n8n make manual integration", "website web app apps mobile android ios saas site platform software portal erp banwana banana", "consulting consultant advice architecture cto mvp audit strategy technology stack"][i],
    text: `${s.body} ${s.chipsLabel === "Tech stack" ? `We commonly use ${list(s.chips)}.` : `You get: ${list(s.chips.map((c) => (/^(MVP|Fractional)/.test(c) ? c : c.toLowerCase())))}.`}`,
    links: [{ label: `More about ${s.title}`, href: s.href }, form],
  })),
  {
    keywords: "store ecommerce e-commerce shop online shopify selling d2c dukaan cart checkout cod upi brand",
    text: `Yes, online stores are a large part of the work we show. Stores from Teamy's portfolio include ${list(storefronts.map((s) => s.name))}. All of them are live.`,
    links: [{ label: "See the stores", href: "/#work" }, { label: "Visit Teamy", href: "https://www.teamy.in" }],
  },
  {
    keywords: "teamy",
    text: `Teamy is a web and AI studio for D2C brands. ${work.teamy.summary} We show ${storefronts.length} stores from its portfolio in our work section.`,
    links: [{ label: "Visit Teamy", href: work.teamy.link.href }, { label: "See the stores", href: "/#work" }],
  },
  {
    keywords: "work portfolio projects project examples example clients client case study made built sample dikhao show previous",
    text: `Start with ${work.lead.name}: ${work.lead.summary} We also show ${storefronts.length} live online stores, including ${list(storefronts.slice(0, 3).map((s) => s.name))}.`,
    links: [{ label: "Read the case study", href: "/work/maya-hospital" }, { label: "See our work", href: "/#work" }],
  },
  {
    keywords: "maya hospital clinic doctor healthcare health medical patient appointment aspatal",
    text: `${work.lead.summary} It includes: ${work.lead.built.join("; ").toLowerCase()}.`,
    links: [{ label: "Read the case study", href: "/work/maya-hospital" }, { label: "Open mayahospital.care", href: "https://mayahospital.care" }],
  },
  {
    keywords: "price pricing cost costs budget quote quotation charge charges rate fees kitna kitne paisa paise rupees expensive cheap estimate much lagega",
    weight: 2.5,
    text: "Cost depends on scope, so I can't give you a figure here. Send us a few lines about what you need, and the founders will reply with what it would take before you commit to anything.",
    links: [form, wa],
  },
  {
    keywords: "time timeline long weeks days months deadline fast quickly duration kitne din delivery take",
    weight: 1.3,
    text: "The timeline depends on scope, so we agree it with you in writing before the build starts. Tell us your deadline and we'll say honestly whether it's realistic.",
    links: [form, { label: "How a project runs", href: "/#process" }],
  },
  {
    keywords: "process start begin steps stages how works kaise shuru onboarding",
    text: `${homeFaq[3].a} After that there are seven stages: ${list(processStages.map((p) => p.name.toLowerCase()))}.`,
    links: [{ label: "See the process", href: "/#process" }, form],
  },
  {
    keywords: "career careers job jobs hiring internship intern vacancy role roles apply naukri fresher resume openings",
    text: openRoles.length ? `Yes, we're hiring. Open roles: ${list(openRoles.map((r) => `${r.title} (${r.type.toLowerCase()}, ${r.workMode.toLowerCase()})`))}.` : "There are no open roles right now. The careers page always has the current list.",
    links: [...openRoles.slice(0, 2).map((r) => ({ label: r.title, href: `/careers/${r.slug}` })), { label: "Careers", href: "/careers" }],
  },
  {
    keywords: "contact call phone number email mail talk speak human whatsapp baat sampark meeting book consultation reach address",
    text: `You can reach the founders on ${site.phone.display} (call or WhatsApp) or at ${site.email}. You can also fill in the enquiry form or request a meeting.`,
    links: [wa, { label: "Request a meeting", href: "/book" }, form],
  },
  {
    keywords: "about nhb needhelpbuilding company",
    text: homeFaq[0].a,
    links: [{ label: "About NHB", href: "/about" }],
  },
  {
    keywords: "who founder founders team divy suyash owner ceo kaun people",
    text: `NHB was founded by ${list(team.founders.map((f) => f.name ?? "").filter(Boolean))}. ${team.statement}`,
    links: [{ label: "About NHB", href: "/about" }, form],
  },
  {
    keywords: "seo search google ranking geo marketing visibility traffic",
    text: `Yes. ${growth.summary} That covers ${list(growth.items.map((i) => i.label.replace(/^(Search|Technical|Generative)/, (w) => w.toLowerCase())))}.`,
    links: [form, wa],
  },
  {
    keywords: "why choose different better trust special kyu kyun",
    text: `${differentiators[0].practice} ${differentiators[1].practice}`,
    links: [{ label: "Why choose NHB", href: "/#why" }],
  },
  {
    keywords: "startup startups equity cofounder partner partnership idea invest funding",
    text: `${homeFaq[4].a} ${coFounderProgramme.summary}`,
    links: [{ label: "Startup Program", href: "/startups" }],
  },
  {
    keywords: "existing fix broken rescue legacy bug bugs slow error modernise repair maintain maintenance support",
    text: homeFaq[5].a,
    links: [{ label: "Code rescue", href: "/services/error-fixing" }, form],
  },
  {
    keywords: "refer referral commission reward discount earn introduce",
    text: referral.summary,
    links: [{ label: "Referral program", href: "/referral-program" }],
  },
  {
    keywords: "tech technology technologies stack tools language framework react next python node database aws",
    text: `We work with ${techCategories.map((c) => `${list(c.items.slice(0, 4).map((t) => t.name))} for ${c.label === "AI" ? "AI" : c.label.toLowerCase()}`).join("; ")}.`,
    links: [{ label: "Tools we work with", href: "/#stack" }],
  },
  {
    keywords: "industry industries sector sectors business businesses",
    text: `${homeFaq[2].a}`,
    links: [{ label: "Industries", href: "/industries" }],
  },
  ...industries
    .filter((i) => i.slug !== "healthcare" && i.slug !== "startups")
    .map((i) => ({
      keywords: `${i.name} ${{ education: "school college student coaching", retail: "retail inventory", hospitality: "hotel restaurant cafe booking", finance: "bank payments accounting invoice", manufacturing: "factory production warehouse", services: "law firm agency accountant", healthcare: "", startups: "" }[i.slug]}`,
      text: `${i.summary} Typical work: ${list(i.solutions)}.`,
      links: [{ label: "Industries", href: "/industries" }, form],
    })),
  {
    keywords: "country countries location locations where based india outside abroad international remote office kahan",
    text: `We work remotely from India with businesses in ${list(countries.map((c) => c.inText))}. Each has its own page covering time zones and what to plan for.`,
    links: [{ label: "Where we work", href: "/locations" }],
  },
  ...countries.map((c) => ({
    keywords: `${c.name} ${{ IN: "india delhi mumbai lucknow bangalore", AE: "dubai abu dhabi emirates gulf", GB: "london england britain united kingdom", US: "america united states york california", CA: "toronto vancouver canadian" }[c.code]}`,
    text: `${c.intro} ${c.time.body}`,
    weight: 2.5,
    links: [{ label: `NHB in ${c.inText}`, href: `/locations/${c.slug}` }, form],
  })),
];

const STOP = new Set("a an the is are was am i me my you your u we our us it its this that of to in on at for and or with can could would do does did have has be by from as if so what which please hai ho hain ka ki ke ko mujhe aap kya ek se mein main any some there want need tell give get".split(" "));

function tokens(text: string): string[] {
  return (text.toLowerCase().match(/[a-z0-9]+/g) ?? []).filter((t) => !STOP.has(t));
}

/** Light stemming, so "stores" finds "store" and "automating" finds "automation". */
const stem = (t: string) => (t.length > 4 ? t.replace(/(ations?|ating|ated|ate|ings?|ers?|ies|es|ed|s)$/, "") : t.length > 3 ? t.replace(/s$/, "") : t);

const index = entries.map((entry) => ({
  entry,
  keywords: new Set(tokens(entry.keywords).map(stem)),
  text: new Set(tokens(entry.text).map(stem)),
}));

/** Rare words say more about a question than words found in many entries. */
const rarity = (t: string) => Math.log(1 + index.length / (1 + index.filter((d) => d.keywords.has(t)).length));

export interface Answer {
  reply: string;
  links: LinkItem[];
}

export function searchAnswer(question: string): Answer {
  const words = [...new Set(tokens(question).map(stem))];
  let best: { score: number; entry: Entry } | null = null;
  for (const d of index) {
    const score = words.reduce((sum, w) => sum + (d.keywords.has(w) ? 3 * rarity(w) * (d.entry.weight ?? 1) : d.text.has(w) ? 0.6 : 0), 0);
    if (!best || score > best.score) best = { score, entry: d.entry };
  }
  if (best && best.score >= 2.5) return { reply: best.entry.text, links: best.entry.links };
  return {
    reply: "I don't have a sure answer to that. The founders will: send them your question on WhatsApp, or leave a few details in the form.",
    links: [{ label: "Send this on WhatsApp", href: whatsapp(`Hi NHB, I have a question: ${question.slice(0, 400)}`) }, form],
  };
}

/** Everything above as plain text, for the model's system prompt. Built once, so the prompt can be cached. */
export const knowledge = [
  ...entries.map((e) => `- ${e.text}`),
  ...aiCapabilities.map((c) => `- AI capability, ${c.title}: ${c.detail}`),
  ...consultingTopics.map((t) => `- Consulting, ${t.label}: ${t.deliverable}.`),
].join("\n");
