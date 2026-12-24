import { quotes } from "@/content/home";
import { Container, PillLink, SectionTitle } from "./ui";

export default function Quotes() {
  return (
    <section id="testimonials" aria-labelledby="quotes-title" className="pt-24 md:pt-32">
      <Container>
        <SectionTitle id="quotes-title">{quotes.title}</SectionTitle>
        <div className="mt-10 grid gap-5 md:mt-12 lg:grid-cols-2 lg:gap-6">
          {quotes.items.map((q) => (
            <figure key={q.name} className="flex flex-col rounded-panel bg-accent-wash p-7 md:p-11">
              <blockquote className="text-lg leading-[1.6] font-light md:text-xl">
                <p>“{q.quote}”</p>
              </blockquote>
              <figcaption className="mt-auto pt-9">
                <span className="block text-base font-medium">{q.name}</span>
                <span className="mt-0.5 block text-[15px] font-light text-body">
                  {q.role}, {q.organization}
                </span>
              </figcaption>
            </figure>
          ))}
        </div>
        <div className="mt-6 flex flex-wrap items-center justify-between gap-x-10 gap-y-5 rounded-panel border border-accent-soft p-7 md:px-11">
          <div className="max-w-2xl">
            <h3 className="text-xl">{quotes.referral.title}</h3>
            <p className="mt-1.5 text-[15px] leading-relaxed font-light text-body">{quotes.referral.summary}</p>
          </div>
          <PillLink href={quotes.referral.cta.href} variant="outline">
            {quotes.referral.cta.label}
          </PillLink>
        </div>
      </Container>
    </section>
  );
}
