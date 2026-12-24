import { Plus } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { faq } from "@/content/home";
import { Container, SectionTitle } from "./ui";

/** Native <details>, so it opens by keyboard and without JavaScript. */
export default function Faq() {
  return (
    <section id="faq" aria-labelledby="faq-title" className="pt-24 md:pt-32">
      <Container className="grid gap-9 lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)] lg:gap-12">
        <div>
          <SectionTitle id="faq-title">{faq.title}</SectionTitle>
          <p className="mt-4 text-base font-light text-body">
            {faq.intro}{" "}
            <SmartLink href={faq.link.href} className="rounded-md font-normal text-accent-strong underline underline-offset-4">
              {faq.link.label}
            </SmartLink>
          </p>
        </div>
        <div className="grid gap-3">
          {faq.items.map((f, i) => (
            <details key={f.q} name="faq" open={i === 0} className="group rounded-card bg-accent-wash">
              <summary className="flex cursor-pointer list-none items-center justify-between gap-5 rounded-card p-5 text-lg leading-snug md:px-7 [&::-webkit-details-marker]:hidden">
                {f.q}
                <span aria-hidden className="grid size-9 shrink-0 place-items-center rounded-full bg-white text-accent-strong group-open:bg-sun group-open:text-ink">
                  <Plus className="size-5 transition-transform duration-200 group-open:rotate-45" />
                </span>
              </summary>
              <p className="max-w-[42rem] px-5 pb-6 text-base leading-relaxed font-light text-body md:px-7">{f.a}</p>
            </details>
          ))}
        </div>
      </Container>
    </section>
  );
}
