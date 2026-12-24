import { hero } from "@/content/home";
import { Container, PillLink, Tag } from "./ui";

export default function LandingHero() {
  return (
    <section aria-labelledby="hero-title" className="pt-14 pb-12 md:pt-[72px] md:pb-[72px]">
      <Container className="grid items-start gap-10 lg:grid-cols-[minmax(0,1fr)_minmax(0,344px)] lg:gap-8">
        <div className="motion-safe:animate-enter">
          <Tag>{hero.tag}</Tag>
          <h1
            id="hero-title"
            className="mt-5 text-[40px] leading-[1.1] tracking-[-0.03em] md:text-[clamp(3rem,6.6vw,4.75rem)] lg:text-[clamp(2.75rem,calc(7.1vw-1.66rem),3.875rem)]"
          >
            {hero.title.ink} <span className="block font-medium text-accent-gradient">{hero.title.accent}</span>
          </h1>
        </div>
        <div className="motion-safe:animate-enter motion-safe:[animation-delay:120ms]">
          <p className="max-w-xl text-[17px] leading-[1.55] font-light">
            {hero.intro.before}
            <strong className="font-normal">{hero.intro.strong}</strong>
            {hero.intro.after}
          </p>
          <ul className="mt-6 flex flex-wrap gap-2 text-sm">
            {hero.facts.map((f) => (
              <li key={f} className="rounded-full bg-accent-wash px-4 py-2 font-medium text-accent-deep">
                {f}
              </li>
            ))}
          </ul>
          <PillLink href={hero.cta.href} size="lg" className="mt-6 w-full">
            {hero.cta.label}
          </PillLink>
        </div>
      </Container>
    </section>
  );
}
