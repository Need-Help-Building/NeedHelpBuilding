import SmartLink from "@/components/ui/SmartLink";
import { services, sky } from "@/content/home";
import SkyPanel from "./SkyPanel";
import { serviceIcons } from "./service-icons";
import { BrowserFrame, Container } from "./ui";

const placement = [
  "top-[2%] right-0 w-[62%] rotate-3 lg:top-[8%]",
  "top-[22%] left-0 w-[62%] -rotate-3 lg:top-[27%]",
  "top-[43%] right-[4%] w-[80%] lg:top-[47%]",
];

/** Product screens rising out of the clouds. */
function Screens() {
  return (
    <div className="absolute inset-x-4 bottom-0 -z-10 h-[300px] md:left-auto md:right-6 md:h-[74%] md:w-[50%] lg:right-[3%] lg:h-full lg:w-[46%]">
      {sky.screens.map((image, i) => (
        <div key={image.src} className={`absolute ${placement[i]}`}>
          <BrowserFrame image={image} eager sizes="(min-width: 1024px) 440px, (min-width: 768px) 300px, 75vw" />
        </div>
      ))}
    </div>
  );
}

export default function SkySection() {
  return (
    <section aria-labelledby="sky-title">
      <Container>
        <SkyPanel notched eager scene={<Screens />} className="min-h-[760px] p-6 md:h-[560px] md:min-h-0 md:p-8 md:pt-9">
          <h2 id="sky-title" className="max-w-[11em] text-4xl leading-[1.2] tracking-[-0.02em] md:text-[44px] lg:text-[54px]">
            {sky.title}
          </h2>
          <ul aria-label="Services" className="mt-8 flex flex-wrap gap-3 md:max-w-[44%] lg:max-w-[460px]">
            {services.items.map((s) => {
              const Icon = serviceIcons[s.icon];
              return (
                <li key={s.label}>
                  <SmartLink
                    href={s.href}
                    className="inline-flex min-h-[52px] items-center gap-3 rounded-full bg-white py-1.5 pr-5 pl-1.5 text-[15px] font-medium text-ink shadow-float transition-colors duration-200 hover:bg-sun md:text-base"
                  >
                    <span aria-hidden className="grid size-10 place-items-center rounded-full bg-sun text-ink">
                      <Icon className="size-5" strokeWidth={1.75} />
                    </span>
                    {s.label}
                  </SmartLink>
                </li>
              );
            })}
          </ul>
        </SkyPanel>
      </Container>
    </section>
  );
}
