import { sky } from "@/content/home";
import SkyPanel from "./SkyPanel";
import { Container, PillLink } from "./ui";

export default function SkySection() {
  return (
    <section id="services" aria-labelledby="sky-title">
      <Container>
        <SkyPanel subject={sky.subject} notched eager className="flex min-h-[540px] flex-col justify-between p-6 md:h-[460px] md:min-h-0 md:p-8 md:pt-9">
          <h2 id="sky-title" className="max-w-[11em] text-4xl leading-[1.2] tracking-[-0.02em] md:text-[44px] lg:text-[54px]">
            {sky.title}
          </h2>
          <ul aria-label="Services" className="flex flex-wrap gap-2.5 md:max-w-[54%] md:justify-end md:self-end lg:max-w-none">
            {sky.services.map((s) => (
              <li key={s.label}>
                <PillLink href={s.href} variant="glass" size="sm" className="lg:min-w-[150px]">
                  {s.label}
                </PillLink>
              </li>
            ))}
          </ul>
        </SkyPanel>
      </Container>
    </section>
  );
}
