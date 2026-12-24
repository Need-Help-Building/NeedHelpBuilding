import { ArrowRight } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { services } from "@/content/home";
import { cn } from "@/lib/cn";
import { serviceIcons } from "./service-icons";
import { Container, SectionTitle } from "./ui";

/** Four staggered cards: the middle two sit higher on desktop. */
export default function ServiceCards() {
  return (
    <section id="services" aria-labelledby="services-title" className="pt-24 md:pt-32">
      <Container>
        <SectionTitle id="services-title" className="text-center">
          {services.title}
        </SectionTitle>
        <ul className="mt-12 grid gap-5 sm:grid-cols-2 lg:grid-cols-4 lg:gap-4">
          {services.items.map((s, i) => {
            const Icon = serviceIcons[s.icon];
            return (
              <li
                key={s.label}
                className={cn(
                  "group relative flex flex-col rounded-card bg-accent-wash p-6 shadow-float lg:min-h-[336px]",
                  i === 1 || i === 2 ? "lg:mb-14" : "lg:mt-14",
                )}
              >
                <span aria-hidden className="grid size-14 place-items-center rounded-inner bg-accent-strong text-white">
                  <Icon className="size-7" strokeWidth={1.5} />
                </span>
                <h3 className="mt-7 text-2xl leading-[1.2] tracking-[-0.02em]">{s.title}</h3>
                <p className="mt-3 mb-7 text-[15px] leading-relaxed font-light text-body">{s.body}</p>
                <SmartLink
                  href={s.href}
                  className="mt-auto inline-flex items-center gap-2 rounded-md text-[15px] font-medium text-accent-strong after:absolute after:inset-0 after:rounded-card"
                >
                  {s.label}
                  <ArrowRight aria-hidden className="size-4 transition-transform duration-200 group-hover:translate-x-1" />
                </SmartLink>
              </li>
            );
          })}
        </ul>
      </Container>
    </section>
  );
}
