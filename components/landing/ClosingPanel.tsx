import Image from "next/image";
import { closing, enquiry } from "@/content/home";
import EnquiryForm from "./EnquiryForm";
import { Container, PillLink } from "./ui";

/** Rendered at the top of the footer: the enquiry form beside the founders. */
export default function ClosingPanel() {
  return (
    <section id="contact" aria-labelledby="closing-title" className="pb-16 md:pb-20">
      <Container>
        <div className="on-accent relative isolate grid overflow-hidden rounded-panel bg-night text-white lg:grid-cols-[minmax(0,6fr)_minmax(0,5fr)]">
          <Image src={closing.image} alt="" fill sizes="(min-width: 1232px) 1168px, 100vw" className="-z-10 object-cover object-right" />
          <div aria-hidden className="absolute inset-0 -z-10 bg-linear-to-b from-night from-30% to-transparent lg:bg-linear-to-r lg:from-night/90" />
          <div className="p-5 pt-10 md:p-10 lg:py-14 lg:pl-14">
            <h2 id="closing-title" className="text-4xl leading-[1.15] tracking-[-0.02em] lg:text-[46px]">
              {closing.title}
            </h2>
            <p className="mt-5 mb-8 flex flex-wrap items-center gap-x-6 gap-y-4 text-base">
              {closing.note}
              <PillLink href={enquiry.call.href} variant="glass" size="sm">
                {enquiry.call.label}
              </PillLink>
            </p>
            <EnquiryForm />
          </div>
          <Image
            src={closing.subject.src}
            alt={closing.subject.alt}
            width={closing.subject.width}
            height={closing.subject.height}
            sizes="(min-width: 1024px) 620px, 100vw"
            className="mx-auto w-full max-w-[560px] self-end lg:-ml-[8%] lg:w-[108%] lg:max-w-none"
          />
        </div>
      </Container>
    </section>
  );
}
