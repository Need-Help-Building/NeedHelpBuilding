import Image from "next/image";
import { measure, why } from "@/content/home";
import ManualWorkCalculator from "./ManualWorkCalculator";
import { Container, PillLink, SectionTitle } from "./ui";

/** The left column is pulled up so its heading sits in the notch of the sky panel above. */
export default function MeasureSection() {
  return (
    <section aria-labelledby="measure-title" className="pt-14 md:pt-4">
      <Container className="grid gap-14 lg:grid-cols-[minmax(0,540fr)_minmax(0,584fr)] lg:gap-11">
        <div className="md:-mt-9">
          <SectionTitle id="measure-title">
            {measure.title.ink} <span className="block text-violet">{measure.title.violet}</span>
          </SectionTitle>
          <p className="mt-4 mb-10 max-w-md text-base leading-relaxed font-light text-body">{measure.intro}</p>
          <ManualWorkCalculator />
        </div>

        <div>
          <figure className="on-violet relative overflow-hidden rounded-card">
            <Image
              src={why.image.src}
              alt={why.image.alt}
              width={why.image.width}
              height={why.image.height}
              sizes="(min-width: 1232px) 584px, (min-width: 1024px) 50vw, 100vw"
              className="h-[420px] w-full object-cover md:h-[520px]"
            />
            <figcaption className="absolute inset-x-0 bottom-0 flex flex-wrap items-end justify-between gap-4 bg-linear-to-t from-black/75 to-transparent p-6 pt-24 text-white md:p-8 md:pt-28">
              <span className="max-w-64 text-[15px] leading-snug">{why.caption}</span>
              <PillLink href={why.pill.href} variant="glass" size="sm">
                {why.pill.label}
              </PillLink>
            </figcaption>
          </figure>
          <h2 className="mt-12 text-[32px] leading-[1.15] tracking-[-0.02em] md:text-4xl">{why.title}</h2>
          <p className="mt-4 max-w-[34rem] text-base leading-[1.65] font-light text-body">{why.body}</p>
        </div>
      </Container>
    </section>
  );
}
