import Image from "next/image";
import { ArrowUpRight } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { storefronts, work } from "@/content/home";
import FeaturedWork from "./FeaturedWork";
import { Container } from "./ui";

/** The heading is pulled up so it sits in the notch of the sky panel above. */
export default function WorkGrid() {
  return (
    <section id="work" aria-labelledby="work-title" className="pt-14 md:pt-4">
      <Container>
        <div className="md:-mt-10 md:max-w-[38%]">
          <h2 id="work-title" className="text-[48px] leading-[1.1] font-medium tracking-[-0.03em] text-accent-gradient lg:text-[72px]">
            {work.title}
          </h2>
        </div>
        <p className="mt-4 max-w-xl text-lg leading-relaxed font-light text-body">{work.intro}</p>
        <div className="mt-10">
          <FeaturedWork />
        </div>

        <h3 className="mt-20 text-[28px] leading-[1.15] tracking-[-0.02em] md:mt-24 md:text-4xl">{work.storefrontsTitle}</h3>

        <ul className="mt-9 grid gap-x-6 gap-y-11 sm:grid-cols-2 md:grid-cols-3">
          {storefronts.map((s) => (
            <li key={s.name} className="group relative">
              <div className="relative overflow-hidden rounded-card bg-accent-wash transition-shadow duration-300 after:absolute after:inset-0 after:rounded-card after:inset-ring after:inset-ring-ink/8 group-hover:shadow-float">
                <Image
                  src={s.image}
                  alt={`${s.name} website`}
                  width={1200}
                  height={750}
                  sizes="(min-width: 1232px) 374px, (min-width: 768px) 31vw, (min-width: 640px) 48vw, 100vw"
                  className="aspect-[16/10] w-full object-cover object-top"
                />
                <span aria-hidden className="absolute right-3 bottom-3 z-10 grid size-10 place-items-center rounded-full bg-sun text-ink shadow-float transition-colors duration-200 group-hover:bg-white">
                  <ArrowUpRight className="size-5" />
                </span>
              </div>
              <h4 className="mt-5 px-1 text-xl tracking-[-0.01em]">
                {/* The ::after makes the whole card clickable while the link text stays short. */}
                <SmartLink href={s.url} className="rounded-md transition-colors group-hover:text-accent-strong after:absolute after:inset-0 after:rounded-card">
                  {s.name}
                  <span className="sr-only"> (opens in a new tab)</span>
                </SmartLink>
              </h4>
              <p className="mt-1.5 px-1 text-[15px] leading-relaxed font-light text-body">{s.description}</p>
            </li>
          ))}
        </ul>

        <p className="mt-12 text-center text-sm">
          <SmartLink href={work.credit.href} className="rounded-md text-accent-strong underline decoration-accent-soft underline-offset-4 hover:decoration-accent-strong">
            {work.credit.label}
          </SmartLink>
        </p>
      </Container>
    </section>
  );
}
