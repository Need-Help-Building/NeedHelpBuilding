import Image from "next/image";
import type { ReactNode } from "react";
import type { Img } from "@/content/home";
import { cn } from "@/lib/cn";

/**
 * Accent sky with photographic clouds. The clouds are transparent cut-outs over a CSS gradient, so the sky follows
 * the accent tokens. `subject` (a cut-out photo) or `scene` (anything else)
 * stands between the back and front clouds. `notched` cuts the bottom-left corner so the
 * next section's heading can sit in the gap (from 768px up).
 */
export default function SkyPanel({
  subject,
  scene,
  notched,
  eager,
  className,
  children,
}: {
  subject?: Img;
  scene?: ReactNode;
  notched?: boolean;
  /** Set when the panel is near the top of the page. */
  eager?: boolean;
  className?: string;
  children: ReactNode;
}) {
  const loading = eager ? "eager" : "lazy";
  const sizes = "(min-width: 1232px) 1168px, (min-width: 768px) 100vw, 900px";
  return (
    <div className={cn("on-accent sky relative isolate overflow-hidden rounded-panel text-white", notched && "sky-notch", className)}>
      <Image src="/images/sky-clouds.webp" alt="" fill loading={loading} sizes={sizes} className={cn("-z-10 object-cover object-left-bottom", !scene && "translate-y-[22%]")} />
      {scene}
      {subject && (
        <Image
          src={subject.src}
          alt={subject.alt}
          width={subject.width}
          height={subject.height}
          loading={loading}
          sizes="(min-width: 1024px) 620px, (min-width: 768px) 460px, 100vw"
          className="absolute right-1/2 bottom-0 -z-10 w-[112%] max-w-[480px] translate-x-1/2 mask-b-from-75% mask-b-to-100% md:right-0 md:w-[52%] md:max-w-none md:translate-x-0 lg:right-[2%]"
        />
      )}
      {(subject || scene) && (
        <Image src="/images/sky-clouds-front.webp" alt="" fill loading={loading} sizes={sizes} className="-z-10 object-cover object-right-bottom max-md:top-auto! max-md:h-[26%]!" />
      )}
      {children}
    </div>
  );
}
