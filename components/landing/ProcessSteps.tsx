import Image from "next/image";
import { process } from "@/content/home";
import { Container, SectionTitle } from "./ui";

/** Seven numbered stages plus a photo, which fills the eighth cell of the grid. */
export default function ProcessSteps() {
  return (
    <section id="process" aria-labelledby="process-title" className="pt-24 md:pt-32">
      <Container>
        <SectionTitle id="process-title">{process.title}</SectionTitle>
        <p className="mt-4 max-w-lg text-base leading-relaxed font-light text-body">{process.intro}</p>
        <div className="mt-10 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
          <ol className="contents">
            {process.stages.map((s) => (
              <li key={s.index} className="rounded-card bg-accent-wash p-6 lg:min-h-[216px]">
                <span aria-hidden className="inline-grid h-9 min-w-12 place-items-center rounded-full bg-sun px-3 text-sm font-medium">
                  {s.index}
                </span>
                <h3 className="mt-6 text-xl tracking-[-0.01em]">{s.name}</h3>
                <p className="mt-2 text-[15px] leading-relaxed font-light text-body">{s.summary}</p>
              </li>
            ))}
          </ol>
          <Image
            src={process.image.src}
            alt={process.image.alt}
            width={process.image.width}
            height={process.image.height}
            sizes="(min-width: 1024px) 280px, (min-width: 640px) 48vw, 92vw"
            className="h-52 w-full rounded-card object-cover sm:h-full sm:max-h-[260px]"
          />
        </div>
      </Container>
    </section>
  );
}
