import Image from "next/image";
import SmartLink from "@/components/ui/SmartLink";
import { storefronts, work } from "@/content/home";
import { Container } from "./ui";

export default function WorkGrid() {
  return (
    <section id="work" aria-labelledby="work-title" className="pt-24 md:pt-32">
      <Container>
        <div className="text-center">
          <h2 id="work-title" className="text-[40px] leading-[1.15] font-medium tracking-[-0.02em] text-violet-gradient md:text-[52px]">
            {work.title}
          </h2>
          <p className="mt-5 text-base font-light text-body">{work.intro}</p>
        </div>

        <ul className="mt-12 grid gap-x-6 gap-y-11 sm:grid-cols-2 md:mt-16 md:grid-cols-3">
          {storefronts.map((s) => (
            <li key={s.name} className="group relative">
              <div className="relative overflow-hidden rounded-card bg-violet-wash transition-shadow duration-300 after:absolute after:inset-0 after:rounded-card after:inset-ring after:inset-ring-ink/8 group-hover:shadow-float">
                <Image
                  src={s.image}
                  alt={`${s.name} website`}
                  width={1200}
                  height={750}
                  sizes="(min-width: 1232px) 374px, (min-width: 768px) 31vw, (min-width: 640px) 48vw, 100vw"
                  className="aspect-[16/10] w-full object-cover object-top"
                />
              </div>
              <h3 className="mt-5 px-1 text-xl tracking-[-0.01em]">
                {/* The ::after makes the whole card clickable while the link text stays short. */}
                <SmartLink href={s.url} className="rounded-md transition-colors group-hover:text-violet-strong after:absolute after:inset-0 after:rounded-card">
                  {s.name}
                  <span className="sr-only"> (opens in a new tab)</span>
                </SmartLink>
              </h3>
              <p className="mt-1.5 px-1 text-[15px] leading-relaxed font-light text-body">{s.description}</p>
            </li>
          ))}
        </ul>

        <p className="mt-12 text-center text-sm">
          <SmartLink href={work.credit.href} className="rounded-md text-violet-strong underline decoration-violet-soft underline-offset-4 hover:decoration-violet-strong">
            {work.credit.label}
          </SmartLink>
        </p>
      </Container>
    </section>
  );
}
