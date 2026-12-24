import Image from "next/image";
import SmartLink from "@/components/ui/SmartLink";
import { storefronts, work } from "@/content/home";
import { cn } from "@/lib/cn";
import { BrowserFrame, Container, PillLink } from "./ui";

/** Two large cards, then three, then four. */
function span(i: number) {
  if (i < 2) return "lg:col-span-6";
  return i < 5 ? "lg:col-span-4" : "lg:col-span-3";
}

/** The heading is pulled up so it sits in the notch of the hero above. */
export default function WorkGrid() {
  const { lead, teamy } = work;
  return (
    <section id="work" aria-labelledby="work-title" className="pt-14 md:pt-4">
      <Container>
        <div className="relative md:-mt-10 md:max-w-[34%]">
          <h2 id="work-title" className="text-[48px] leading-[1.1] font-medium tracking-[-0.03em] text-accent-gradient lg:text-[72px]">
            {work.title}
          </h2>
        </div>
        <p className="mt-4 max-w-xl text-lg leading-relaxed font-light text-body">{work.intro}</p>

        <article className="mt-10 grid items-center gap-10 overflow-hidden rounded-panel bg-accent-wash p-6 md:p-10 lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] lg:gap-12 lg:p-12">
          <div>
            <p className="flex flex-wrap items-center gap-x-3 gap-y-2">
              <span className="text-lg font-medium">{lead.name}</span>
              <span className="rounded-full bg-white px-3.5 py-1 text-sm">{lead.category}</span>
            </p>
            <h3 className="mt-5 text-[32px] leading-[1.12] tracking-[-0.025em] md:text-[42px]">{lead.headline}</h3>
            <p className="mt-4 text-base leading-relaxed text-body">{lead.summary}</p>
            <ul className="mt-6 grid gap-2.5 border-l-2 border-sun pl-5 text-[15px] leading-snug">
              {lead.built.map((b) => (
                <li key={b}>{b}</li>
              ))}
            </ul>
            <div className="mt-8 flex flex-wrap gap-3">
              {lead.links.map((l, i) => (
                <PillLink key={l.href} href={l.href} variant={i === 0 ? "accent" : "outline"}>
                  {l.label}
                  <span className="sr-only">: {lead.name}</span>
                </PillLink>
              ))}
            </div>
          </div>
          <div className="relative pb-10 lg:pb-14">
            <BrowserFrame image={lead.image} sizes="(min-width: 1232px) 600px, (min-width: 1024px) 52vw, 92vw" />
            <div className="absolute right-3 bottom-0 w-[27%] overflow-hidden rounded-inner border-4 border-white shadow-float md:right-6 md:w-[24%] md:rounded-card md:border-[6px]">
              <Image src={lead.phone.src} alt={lead.phone.alt} width={lead.phone.width} height={lead.phone.height} sizes="160px" className="w-full" />
            </div>
          </div>
        </article>

        <article className="on-accent mt-6 grid items-center gap-10 rounded-panel bg-accent-strong p-6 text-white md:p-10 lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)] lg:gap-12 lg:p-12">
          <div className="lg:order-2">
            <p className="flex flex-wrap items-center gap-x-3 gap-y-2">
              <span className="text-lg font-medium">{teamy.name}</span>
              <span className="rounded-full bg-accent-deep px-3.5 py-1 text-sm">{teamy.category}</span>
            </p>
            <h3 className="mt-5 text-[32px] leading-[1.12] tracking-[-0.025em] md:text-[42px]">{teamy.headline}</h3>
            <p className="mt-4 text-base leading-relaxed">{teamy.summary}</p>
            <dl className="mt-7 flex flex-wrap gap-x-8 gap-y-4">
              {teamy.facts.map((f) => (
                <div key={f.label} className="flex flex-col-reverse">
                  <dt className="text-sm">{f.label}</dt>
                  <dd className="text-[28px] leading-tight tracking-[-0.02em]">{f.value}</dd>
                </div>
              ))}
            </dl>
            <p className="mt-3 text-sm">{teamy.source}</p>
            <PillLink href={teamy.link.href} variant="sun" className="mt-7">
              {teamy.link.label}
            </PillLink>
          </div>
          <BrowserFrame image={teamy.image} sizes="(min-width: 1232px) 600px, (min-width: 1024px) 52vw, 92vw" />
        </article>

        <h3 className="mt-20 text-[28px] leading-[1.15] tracking-[-0.02em] md:mt-24 md:text-4xl">{work.storefrontsTitle}</h3>
        <ul className="mt-9 grid gap-x-6 gap-y-11 sm:grid-cols-2 lg:grid-cols-12">
          {storefronts.map((s, i) => (
            <li key={s.name} className={cn("group relative", span(i))}>
              <div className="relative overflow-hidden rounded-card bg-accent-wash transition-shadow duration-300 after:absolute after:inset-0 after:rounded-card after:inset-ring after:inset-ring-ink/8 group-hover:shadow-float">
                <Image
                  src={s.image}
                  alt={`${s.name} website`}
                  width={1200}
                  height={750}
                  sizes={i < 2 ? "(min-width: 1024px) 572px, (min-width: 640px) 48vw, 100vw" : "(min-width: 1024px) 374px, (min-width: 640px) 48vw, 100vw"}
                  className="aspect-[16/10] w-full object-cover object-top"
                />
              </div>
              <p className="mt-5 flex flex-wrap gap-2 px-1 text-[13px]">
                <span className="rounded-full bg-accent-wash px-3 py-1 text-accent-deep">{s.category}</span>
                {s.sharkTank && <span className="rounded-full bg-sun px-3 py-1">Shark Tank India, {s.sharkTank}</span>}
              </p>
              <h4 className={cn("mt-3 px-1 tracking-[-0.01em]", i < 2 ? "text-2xl" : "text-xl")}>
                {/* The ::after makes the whole card clickable while the link text stays short. */}
                <SmartLink href={s.url} className="rounded-md transition-colors group-hover:text-accent-strong after:absolute after:inset-0 after:rounded-card">
                  {s.name}
                  <span className="sr-only"> (opens in a new tab)</span>
                </SmartLink>
              </h4>
              <p className="mt-1.5 px-1 text-[15px] leading-relaxed font-light text-body">{s.description}</p>
            </li>
          ))}
        </ul>
        <p className="mt-12 text-sm font-light text-body">{work.note}</p>
      </Container>
    </section>
  );
}
