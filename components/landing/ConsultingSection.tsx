import { consulting } from "@/content/home";
import { Container, PillLink, SectionTitle } from "./ui";

export default function ConsultingSection() {
  const { coFounder } = consulting;
  return (
    <section id="consulting" aria-labelledby="consulting-title" className="pt-24 md:pt-32">
      <Container>
        <div className="flex flex-wrap items-end justify-between gap-6">
          <div className="max-w-xl">
            <SectionTitle id="consulting-title">{consulting.title}</SectionTitle>
            <p className="mt-4 text-lg leading-relaxed font-light text-body">{consulting.intro}</p>
          </div>
          <PillLink href={consulting.cta.href}>{consulting.cta.label}</PillLink>
        </div>
        <ul className="mt-10 grid gap-x-12 md:grid-cols-2">
          {consulting.topics.map((t) => (
            <li key={t.id} className="border-t border-accent-soft py-5">
              <h3 className="text-lg leading-snug">{t.question}</h3>
              <p className="mt-1.5 text-[15px] leading-relaxed font-light text-body">You get: {t.deliverable}.</p>
            </li>
          ))}
        </ul>
        <div id="co-founder" className="on-accent mt-10 grid gap-8 rounded-panel bg-accent-strong p-6 text-white md:p-10 lg:grid-cols-[minmax(0,3fr)_minmax(0,2fr)] lg:gap-14 lg:p-12">
          <div>
            <h3 className="text-[28px] leading-[1.15] tracking-[-0.02em] md:text-4xl">{coFounder.title}</h3>
            <p className="mt-4 text-base leading-relaxed">{coFounder.summary}</p>
          </div>
          <div className="flex flex-col items-start justify-between gap-7">
            <ul className="grid gap-3 border-l-2 border-sun pl-5">
              {coFounder.points.map((p) => (
                <li key={p}>{p}</li>
              ))}
            </ul>
            <PillLink href={coFounder.cta.href} variant="sun">
              {coFounder.cta.label}
            </PillLink>
          </div>
        </div>
      </Container>
    </section>
  );
}
