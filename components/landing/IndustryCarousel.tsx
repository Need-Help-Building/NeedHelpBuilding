"use client";

import { useRef } from "react";
import Image from "next/image";
import { ArrowLeft, ArrowRight } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { industries } from "@/content/home";
import { Container, SectionTitle } from "./ui";

/** A native scroll-snap row, so it swipes and works from the keyboard. The buttons move it one card at a time. */
export default function IndustryCarousel() {
  const row = useRef<HTMLUListElement>(null);
  const move = (dir: 1 | -1) => {
    const card = row.current?.firstElementChild;
    if (!row.current || !card) return;
    const smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    row.current.scrollBy({ left: dir * (card.clientWidth + 20), behavior: smooth ? "smooth" : "auto" });
  };
  const button = "grid size-12 place-items-center rounded-full bg-accent-wash text-accent-strong transition-colors hover:bg-accent-strong hover:text-white";

  return (
    <section id="industries" aria-labelledby="industries-title" className="pt-24 md:pt-32">
      <Container>
        <div className="flex flex-wrap items-end justify-between gap-6">
          <div className="max-w-xl">
            <SectionTitle id="industries-title">{industries.title}</SectionTitle>
            <p className="mt-4 text-lg leading-relaxed font-light text-body">{industries.intro}</p>
          </div>
          <div className="flex items-center gap-3">
            <SmartLink href={industries.all.href} className="mr-3 rounded-md text-[15px] font-medium text-accent-strong underline-offset-4 hover:underline">
              {industries.all.label}
            </SmartLink>
            <button type="button" aria-label="Previous industries" onClick={() => move(-1)} className={button}>
              <ArrowLeft aria-hidden className="size-5" />
            </button>
            <button type="button" aria-label="Next industries" onClick={() => move(1)} className={button}>
              <ArrowRight aria-hidden className="size-5" />
            </button>
          </div>
        </div>
        <ul
          ref={row}
          tabIndex={0}
          aria-label="Industries"
          className="no-scrollbar -mx-5 mt-10 flex snap-x snap-mandatory scroll-px-5 gap-5 overflow-x-auto px-5 pb-2 md:-mx-8 md:scroll-px-8 md:px-8"
        >
          {industries.items.map((i) => (
            <li key={i.slug} className="flex w-[82%] shrink-0 snap-start flex-col overflow-hidden rounded-card bg-accent-wash sm:w-[340px] lg:w-[372px]">
              <Image src={i.image.src} alt={i.image.alt} width={i.image.width} height={i.image.height} sizes="(min-width: 640px) 372px, 82vw" className="aspect-[4/3] w-full object-cover object-top" />
              <div className="flex grow flex-col p-6">
                <h3 className="text-2xl tracking-[-0.02em]">{i.name}</h3>
                <p className="mt-2.5 text-[15px] leading-relaxed font-light text-body">{i.summary}</p>
                <ul className="mt-5 flex flex-wrap gap-2 text-[13px]">
                  {i.solutions.map((s) => (
                    <li key={s} className="rounded-full bg-white px-3 py-1.5">
                      {s}
                    </li>
                  ))}
                </ul>
                {i.evidence && (
                  <SmartLink href={i.evidence.href} className="mt-5 self-start rounded-md text-[15px] font-medium text-accent-strong underline underline-offset-4">
                    {i.evidence.label}
                  </SmartLink>
                )}
              </div>
            </li>
          ))}
        </ul>
      </Container>
    </section>
  );
}
