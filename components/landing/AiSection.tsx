import { ai } from "@/content/home";
import { Container, PillLink, SectionTitle } from "./ui";

/** The seven layers of an AI system, then what NHB builds on top of them. */
export default function AiSection() {
  return (
    <section id="ai-engineering" aria-labelledby="ai-title" className="pt-24 md:pt-32">
      <Container>
        <div className="on-accent rounded-panel bg-night p-6 text-white md:p-10 lg:p-14">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <div className="max-w-xl">
              <SectionTitle id="ai-title">{ai.title}</SectionTitle>
              <p className="mt-4 text-lg leading-relaxed font-light">{ai.intro}</p>
            </div>
            <PillLink href={ai.link.href} variant="sun">
              {ai.link.label}
            </PillLink>
          </div>
          <ol className="mt-10 grid gap-2 sm:grid-cols-2 lg:grid-cols-7">
            {ai.layers.map((l) => (
              <li key={l.id} className="rounded-inner border border-white/20 bg-accent-deep/50 p-4 lg:min-h-36">
                <span aria-hidden className="text-sm text-accent-mist">
                  {l.index}
                </span>
                <h3 className="mt-2 text-base leading-snug">{l.name}</h3>
                <p className="mt-1 text-sm leading-snug font-light text-accent-mist">{l.role}</p>
              </li>
            ))}
          </ol>
          <ul className="mt-12 grid gap-x-10 gap-y-8 sm:grid-cols-2 lg:grid-cols-3">
            {ai.capabilities.map((c) => (
              <li key={c.title} className="border-t border-white/25 pt-4">
                <h3 className="text-lg">{c.title}</h3>
                <p className="mt-1.5 text-[15px] leading-relaxed font-light text-accent-mist">{c.detail}</p>
              </li>
            ))}
          </ul>
        </div>
      </Container>
    </section>
  );
}
