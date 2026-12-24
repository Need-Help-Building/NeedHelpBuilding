import { Check } from "lucide-react";
import { featured, type FeaturedProject } from "@/content/home";
import { cn } from "@/lib/cn";
import { BrowserFrame, PillLink } from "./ui";

const tones = {
  night: { panel: "on-accent bg-night text-white", tag: "bg-white/15", primary: "sun", secondary: "glass" },
  sun: { panel: "bg-sun text-ink", tag: "bg-ink/10", primary: "ink", secondary: "white" },
  accent: { panel: "on-accent bg-accent-strong text-white", tag: "bg-white/15", primary: "sun", secondary: "glass" },
} as const satisfies Record<FeaturedProject["tone"], unknown>;

/** Large project panels. The screenshot swaps sides on every other panel. */
export default function FeaturedWork() {
  return (
    <ul className="grid gap-6">
      {featured.map((p, i) => {
        const tone = tones[p.tone];
        return (
          <li
            key={p.name}
            className={cn(
              "grid items-center gap-9 rounded-panel p-6 md:p-9 lg:gap-12 lg:p-12",
              i % 2 === 1 ? "lg:grid-cols-[minmax(0,7fr)_minmax(0,5fr)]" : "lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)]",
              tone.panel,
            )}
          >
            <div className={cn(i % 2 === 1 && "lg:order-2")}>
              <p className="flex flex-wrap items-center gap-x-3 gap-y-2 text-sm">
                <span className="text-lg font-medium">{p.name}</span>
                <span className={cn("rounded-full px-3.5 py-1", tone.tag)}>{p.category}</span>
              </p>
              <h3 className="mt-5 text-[32px] leading-[1.12] tracking-[-0.025em] md:text-[44px]">{p.headline}</h3>
              <p className="mt-4 text-base leading-relaxed">{p.summary}</p>
              <ul className="mt-6 grid gap-2.5 text-[15px] leading-snug">
                {p.built.map((b) => (
                  <li key={b} className="flex gap-2.5">
                    <Check aria-hidden className="mt-0.5 size-4 shrink-0" />
                    {b}
                  </li>
                ))}
              </ul>
              <div className="mt-8 flex flex-wrap gap-3">
                {p.links.map((l, n) => (
                  <PillLink key={l.href} href={l.href} variant={n === 0 ? tone.primary : tone.secondary}>
                    {l.label}
                    <span className="sr-only">: {p.name}</span>
                  </PillLink>
                ))}
              </div>
            </div>
            <BrowserFrame image={p.image} sizes="(min-width: 1232px) 600px, (min-width: 1024px) 52vw, 92vw" />
          </li>
        );
      })}
    </ul>
  );
}
