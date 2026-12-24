import Image from "next/image";
import type { ReactNode } from "react";
import SmartLink from "@/components/ui/SmartLink";
import { highlights, type Img } from "@/content/home";
import { cn } from "@/lib/cn";
import { Container, PillLink } from "./ui";

function Card({ raised, id, children }: { raised?: boolean; id?: string; children: ReactNode }) {
  return (
    <li
      id={id}
      className={cn(
        "flex flex-col rounded-card bg-violet-wash p-6 shadow-float lg:min-h-[336px]",
        raised ? "lg:mb-20" : "lg:mt-20",
      )}
    >
      {children}
    </li>
  );
}

function Figure({ value, label }: { value: string; label: string }) {
  return (
    <h3>
      <span className="block text-[64px] leading-none tracking-[-0.03em]">{value}</span>
      <span className="mt-3 block text-[15px] leading-snug">{label}</span>
    </h3>
  );
}

function CardImage({ image }: { image: Img }) {
  return (
    <Image
      src={image.src}
      alt={image.alt}
      width={image.width}
      height={image.height}
      sizes="(min-width: 1024px) 240px, (min-width: 640px) 45vw, 90vw"
      className="aspect-[4/3] w-full rounded-inner object-cover object-top"
    />
  );
}

export default function Highlights() {
  const { storefronts, products, process } = highlights;
  return (
    <section aria-labelledby="highlights-title" className="pt-20 md:pt-28">
      <Container>
        <h2 id="highlights-title" className="sr-only">
          {highlights.title}
        </h2>
        <ul className="grid gap-5 sm:grid-cols-2 lg:grid-cols-4 lg:gap-4">
          <Card>
            <Figure value={storefronts.figure} label={storefronts.label} />
            <SmartLink href={storefronts.href} aria-label="See the storefronts" className="mt-auto block rounded-inner pt-5">
              <CardImage image={storefronts.image} />
            </SmartLink>
          </Card>

          {products.map((p) => (
            <Card key={p.title} raised>
              <h3 className="text-[27px] leading-[1.18] tracking-[-0.02em]">{p.title}</h3>
              <p className="mt-4 mb-7 text-[15px] leading-relaxed font-light text-body">{p.body}</p>
              <PillLink href={p.link.href} variant="outline" size="sm" className="mt-auto min-h-11 w-full">
                {p.link.label}
              </PillLink>
            </Card>
          ))}

          <Card id="process">
            <Figure value={process.figure} label={process.label} />
            <p className="sr-only">{process.stages.join(", ")}</p>
            <div className="mt-auto pt-5">
              <CardImage image={process.image} />
            </div>
          </Card>
        </ul>
      </Container>
    </section>
  );
}
