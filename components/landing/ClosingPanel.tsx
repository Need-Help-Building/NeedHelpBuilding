import { closing } from "@/content/home";
import SkyPanel from "./SkyPanel";
import { Container, PillLink } from "./ui";

/** Rendered at the top of the footer, with the founders standing in the clouds. */
export default function ClosingPanel() {
  return (
    <section id="contact" aria-labelledby="closing-title" className="pb-16 md:pb-20">
      <Container>
        <SkyPanel subject={closing.subject} className="min-h-[740px] p-6 pt-10 md:min-h-[520px] md:p-10 md:pt-14 lg:p-14">
          <h2 id="closing-title" className="text-4xl leading-[1.18] tracking-[-0.02em] md:max-w-[48%] lg:text-[46px]">
            {closing.title}
          </h2>
          <p className="mt-5 text-base leading-relaxed md:max-w-[38%]">{closing.note}</p>
          <div className="mt-8 flex flex-wrap gap-3 md:max-w-[48%]">
            <PillLink href={closing.primary.href} variant="sun">
              {closing.primary.label}
            </PillLink>
            <PillLink href={closing.secondary.href} variant="glass">
              {closing.secondary.label}
            </PillLink>
          </div>
        </SkyPanel>
      </Container>
    </section>
  );
}
