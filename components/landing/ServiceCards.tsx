import SmartLink from "@/components/ui/SmartLink";
import { nav, services } from "@/content/home";
import ServiceArt from "./ServiceArt";
import { Container, PillLink, SectionTitle } from "./ui";

export default function ServiceCards() {
  return (
    <section id="services" aria-labelledby="services-title" className="pt-24 md:pt-32">
      <Container>
        <SectionTitle id="services-title">{services.title}</SectionTitle>
        <p className="mt-4 max-w-xl text-lg leading-relaxed font-light text-body">{services.intro}</p>
        <ul className="mt-10 grid gap-6 md:grid-cols-2">
          {services.items.map((s) => (
            <li key={s.title} id={s.art === "automation" ? "discipline-automation" : undefined} className="flex flex-col rounded-panel bg-accent-wash p-3">
              <div className="dot-field grid place-items-center rounded-card py-8">
                <ServiceArt name={s.art} className="w-[76%] max-w-[360px]" />
              </div>
              <div className="flex grow flex-col px-4 pt-7 pb-5 md:px-6">
                <h3 className="text-[28px] leading-[1.15] tracking-[-0.02em] md:text-[32px]">{s.title}</h3>
                <p className="mt-3 text-base leading-relaxed font-light text-body">{s.body}</p>
                <h4 className="mt-6 text-sm font-medium">{s.chipsLabel}</h4>
                <ul className="mt-3 mb-8 flex flex-wrap gap-2 text-sm">
                  {s.chips.map((c) => (
                    <li key={c} className="rounded-full bg-white px-3.5 py-1.5">
                      {c}
                    </li>
                  ))}
                </ul>
                <div className="mt-auto flex flex-wrap items-center gap-x-7 gap-y-3">
                  <PillLink href={nav.cta.href} variant="ink">
                    {services.quote}
                    <span className="sr-only"> for {s.title}</span>
                  </PillLink>
                  <SmartLink href={s.href} className="rounded-md py-2 text-[15px] font-medium text-accent-strong underline-offset-4 hover:underline">
                    {services.view}
                    <span className="sr-only">: {s.title}</span>
                  </SmartLink>
                </div>
              </div>
            </li>
          ))}
        </ul>
      </Container>
    </section>
  );
}
