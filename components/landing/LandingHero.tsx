import { getImageProps } from "next/image";
import { hero } from "@/content/home";
import { Container, PillLink } from "./ui";

/** Full-page hero. The artwork differs by screen shape, so it is a <picture> rather than one cropped image. */
export default function LandingHero() {
  const common = { alt: "", sizes: "100vw", loading: "eager" as const, fetchPriority: "high" as const };
  const { srcSet: desktop } = getImageProps({ ...common, src: hero.image.desktop, width: 2400, height: 1350 }).props;
  const mobile = getImageProps({ ...common, src: hero.image.mobile, width: 900, height: 1800 }).props;

  return (
    <section aria-labelledby="hero-title" className="on-accent relative isolate -mt-[calc(var(--ribbon-h)+var(--nav-h))] text-white">
      <div className="sky-notch absolute inset-0 -z-10 overflow-hidden rounded-b-panel bg-night md:rounded-b-none">
        <picture>
          <source media="(min-width: 768px)" srcSet={desktop} sizes="100vw" />
          <img {...mobile} alt="" className="absolute inset-0 size-full object-cover object-bottom md:object-[25%] lg:object-[40%] xl:object-[60%]" />
        </picture>
        <div aria-hidden className="absolute inset-0 bg-linear-to-b from-night from-30% to-transparent to-70% md:bg-linear-to-r md:from-night/80 md:from-20% md:to-60%" />
      </div>
      <Container className="flex min-h-[940px] flex-col pt-[calc(var(--ribbon-h)+7.5rem)] pb-14 md:min-h-[min(100svh,960px)] md:justify-center md:pt-[calc(var(--ribbon-h)+6.5rem)] md:pb-32">
        <div className="motion-safe:animate-enter md:max-w-[50%]">
          <h1 id="hero-title" className="text-[40px] leading-[1.1] tracking-[-0.03em] md:text-[clamp(2.5rem,4.9vw,4.25rem)]">
            {hero.title.plain} <span className="font-medium text-accent-mist">{hero.title.accent}</span>
          </h1>
          <p className="mt-6 max-w-lg md:max-w-[min(26rem,38vw)] text-[17px] leading-[1.6] font-light md:text-lg">{hero.intro}</p>
          <div className="mt-9 flex flex-wrap gap-3">
            <PillLink href={hero.cta.href} variant="sun">
              {hero.cta.label}
            </PillLink>
            <PillLink href={hero.secondary.href} variant="glass">
              {hero.secondary.label}
            </PillLink>
          </div>
        </div>
      </Container>
    </section>
  );
}
