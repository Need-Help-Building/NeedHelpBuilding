import { stack } from "@/content/home";
import { Container, SectionTitle } from "./ui";

export default function StackSection() {
  return (
    <section id="stack" aria-labelledby="stack-title" className="pt-24 md:pt-32">
      <Container className="grid gap-9 lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)] lg:gap-12">
        <div>
          <SectionTitle id="stack-title">{stack.title}</SectionTitle>
          <p className="mt-4 text-lg leading-relaxed font-light text-body">{stack.intro}</p>
        </div>
        <dl>
          {stack.categories.map((c) => (
            <div key={c.id} className="grid gap-4 border-t border-accent-soft py-6 md:grid-cols-[minmax(0,2fr)_minmax(0,3fr)] md:gap-8">
              <dt>
                <span className="text-xl tracking-[-0.01em]">{c.label}</span>
                <span className="mt-1 block text-[15px] leading-relaxed font-light text-body">{c.intent}</span>
              </dt>
              <dd className="flex flex-wrap content-start gap-2 text-sm">
                {c.items.map((t) => (
                  <span key={t} className="rounded-full bg-accent-wash px-3.5 py-2">
                    {t}
                  </span>
                ))}
              </dd>
            </div>
          ))}
        </dl>
      </Container>
    </section>
  );
}
