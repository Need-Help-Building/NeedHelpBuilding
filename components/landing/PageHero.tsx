import Image from "next/image";
import type { ReactNode } from "react";
import SmartLink from "@/components/ui/SmartLink";
import { Container } from "./ui";

/** Dark opening section for inner pages. Runs up behind the ribbon and nav like the home hero. */
export default function PageHero({ title, intro, trail, children }: { title: string; intro: string; trail: { label: string; href: string }[]; children?: ReactNode }) {
  return (
    <section aria-labelledby="page-title" className="on-accent relative isolate -mt-[calc(var(--ribbon-h)+var(--nav-h))] overflow-hidden rounded-b-panel bg-night text-white">
      <Image src="/images/closing-cards.webp" alt="" fill loading="eager" fetchPriority="high" sizes="100vw" className="-z-10 object-cover object-right" />
      <div aria-hidden className="absolute inset-0 -z-10 bg-night/70 md:bg-transparent md:bg-linear-to-r md:from-night md:from-25% md:to-transparent md:to-75%" />
      <Container className="pt-[calc(var(--ribbon-h)+8rem)] pb-16 md:pt-[calc(var(--ribbon-h)+9.5rem)] md:pb-24">
        <nav aria-label="Breadcrumb">
          <ol className="flex flex-wrap gap-x-2 text-sm">
            {trail.map((t) => (
              <li key={t.href} className="after:ml-2 after:content-['/'] last:after:content-none">
                <SmartLink href={t.href} className="rounded-md underline-offset-4 hover:underline">
                  {t.label}
                </SmartLink>
              </li>
            ))}
          </ol>
        </nav>
        <h1 id="page-title" className="mt-5 max-w-[13em] text-[40px] leading-[1.1] tracking-[-0.03em] md:text-[60px]">
          {title}
        </h1>
        <p className="mt-6 max-w-xl text-lg leading-relaxed font-light">{intro}</p>
        {children}
      </Container>
    </section>
  );
}
