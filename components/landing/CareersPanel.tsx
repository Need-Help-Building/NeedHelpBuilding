import { ArrowRight } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { careers } from "@/content/home";
import { Container, PillLink, SectionTitle } from "./ui";

export default function CareersPanel() {
  if (careers.roles.length === 0) return null;
  return (
    <section id="careers" aria-labelledby="careers-title" className="pt-24 md:pt-32">
      <Container>
        <div className="grid items-center gap-10 rounded-panel bg-sun p-6 md:p-10 lg:grid-cols-2 lg:gap-16 lg:p-14">
          <div>
            <p className="text-[15px] font-medium">{careers.tag}</p>
            <SectionTitle id="careers-title" className="mt-3">
              {careers.title}
            </SectionTitle>
            <p className="mt-4 max-w-md text-base leading-relaxed">{careers.body}</p>
            <PillLink href={careers.all.href} variant="ink" className="mt-7">
              {careers.all.label}
            </PillLink>
          </div>
          <ul className="grid gap-3">
            {careers.roles.map((r) => (
              <li key={r.href}>
                <SmartLink href={r.href} className="group flex items-center justify-between gap-5 rounded-card bg-white p-5 md:px-7">
                  <span>
                    <span className="block text-lg leading-snug">{r.title}</span>
                    <span className="mt-1 block text-[15px] font-light text-body">{r.meta}</span>
                  </span>
                  <ArrowRight aria-hidden className="size-5 shrink-0 text-accent-strong transition-transform duration-200 group-hover:translate-x-1" />
                </SmartLink>
              </li>
            ))}
          </ul>
        </div>
      </Container>
    </section>
  );
}
