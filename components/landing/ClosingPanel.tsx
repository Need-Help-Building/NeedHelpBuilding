import { closing } from "@/content/home";
import SkyPanel from "./SkyPanel";
import { Container, PillLink } from "./ui";

export default function ClosingPanel() {
  return (
    <section id="contact" aria-labelledby="closing-title" className="pt-24 md:pt-32">
      <Container>
        <SkyPanel className="flex min-h-[480px] flex-col items-center px-6 pt-16 pb-12 text-center md:min-h-[460px] md:pt-20">
          <h2 id="closing-title" className="max-w-[17em] text-4xl leading-[1.18] tracking-[-0.02em] md:text-[52px]">
            {closing.title}
          </h2>
          <div className="mt-9 flex flex-col gap-3 self-stretch sm:flex-row sm:self-auto">
            <PillLink href={closing.primary.href} variant="white">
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
