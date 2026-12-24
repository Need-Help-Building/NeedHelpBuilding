import Image from "next/image";
import { why } from "@/content/home";
import { Container, SectionTitle } from "./ui";

export default function WhySection() {
  return (
    <section id="why" aria-labelledby="why-title" className="pt-24 md:pt-32">
      <Container>
        <div className="grid items-center gap-10 lg:grid-cols-2 lg:gap-14">
          <Image
            src={why.image.src}
            alt={why.image.alt}
            width={why.image.width}
            height={why.image.height}
            sizes="(min-width: 1232px) 560px, (min-width: 1024px) 46vw, 100vw"
            className="h-[320px] w-full rounded-panel object-cover md:h-[440px]"
          />
          <div>
            <SectionTitle id="why-title">{why.title}</SectionTitle>
            <p className="mt-5 text-lg leading-relaxed font-light text-body">{why.body}</p>
            <p className="mt-5 border-l-2 border-sun pl-5 text-base leading-relaxed">{why.statement}</p>
          </div>
        </div>
        <ul className="mt-14 grid gap-x-8 gap-y-10 sm:grid-cols-2 lg:grid-cols-4">
          {why.points.map((p) => (
            <li key={p.title} className="border-t border-accent-soft pt-5">
              <h3 className="text-lg leading-snug">{p.title}</h3>
              <p className="mt-2 text-[15px] leading-relaxed font-light text-body">{p.practice}</p>
            </li>
          ))}
        </ul>
      </Container>
    </section>
  );
}
