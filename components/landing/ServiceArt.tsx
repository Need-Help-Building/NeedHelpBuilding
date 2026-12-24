import type { ReactNode } from "react";
import type { ServiceArt as ArtName } from "@/content/home";

/** Hand-drawn line illustrations in the accent colours. Decorative, so hidden from screen readers. */
const art: Record<ArtName, ReactNode> = {
  /* A question goes in, an agent works through tools, a checked answer comes out. */
  agents: (
    <>
      <path d="M116 96h38M206 78c26-34 40-38 62-38M206 96h62M206 114c26 34 40 38 62 38" />
      <path className="fill-white" d="M30 62h72a14 14 0 0 1 14 14v36a14 14 0 0 1-14 14H60l-18 16v-16H30a14 14 0 0 1-14-14V76a14 14 0 0 1 14-14Z" />
      <path d="M36 84h60M36 100h38" />
      <circle className="fill-sun" cx="180" cy="96" r="30" />
      <path d="M180 66V50" />
      <circle className="fill-white" cx="180" cy="45" r="5" />
      <path d="M170 91v6M190 91v6M170 108c6 5 14 5 20 0" />
      <rect className="fill-white" x="268" y="22" width="36" height="36" rx="11" />
      <path d="M277 46V36M286 46V32M295 46v-7" />
      <rect className="fill-white" x="268" y="78" width="36" height="36" rx="11" />
      <path d="m277 96 6 7 12-14" />
      <rect className="fill-white" x="268" y="134" width="36" height="36" rx="11" />
      <path d="M277 146h18M277 153h18M277 160h11" />
    </>
  ),
  /* Documents travel along a belt and are filed on their own. */
  automation: (
    <>
      <path d="M20 146h280" />
      <circle className="fill-white" cx="52" cy="158" r="9" />
      <circle className="fill-white" cx="124" cy="158" r="9" />
      <circle className="fill-white" cx="196" cy="158" r="9" />
      <circle className="fill-white" cx="268" cy="158" r="9" />
      <path className="fill-white" d="M30 84h32l16 16v46H30Z" />
      <path d="M62 84v16h16M40 114h26M40 126h18" />
      <path className="fill-sun" d="M112 56a16 16 0 0 1 16-16h64a16 16 0 0 1 16 16v90h-22v-34a10 10 0 0 0-10-10h-32a10 10 0 0 0-10 10v34h-22Z" />
      <path d="M160 40V24M150 24h20M130 66h26M130 80h44" />
      <circle className="fill-white" cx="188" cy="70" r="7" />
      <path className="fill-white" d="M242 84h32l16 16v46h-48Z" />
      <path d="M274 84v16h16M254 122l8 8 15-17" />
    </>
  ),
  /* The same product on a laptop and a phone, assembled from blocks. */
  engineering: (
    <>
      <rect className="fill-white" x="40" y="26" width="196" height="124" rx="14" />
      <path d="M40 50h196M54 38h.5M66 38h.5M78 38h.5" />
      <rect className="fill-accent-mist" x="56" y="64" width="72" height="42" rx="8" />
      <path d="M144 70h70M144 84h52M144 98h62" />
      <rect className="fill-sun" x="56" y="118" width="46" height="18" rx="9" />
      <path d="M116 127h34" />
      <path d="M22 164h188" />
      <rect className="fill-white" x="220" y="66" width="62" height="108" rx="14" />
      <path d="M243 78h16" />
      <rect className="fill-accent-mist" x="231" y="90" width="40" height="28" rx="6" />
      <path d="M231 130h40M231 141h24" />
      <rect className="fill-sun" x="231" y="151" width="40" height="12" rx="6" />
    </>
  ),
  /* A route with a decision point and a chosen path. */
  consulting: (
    <>
      <path className="fill-white" d="m24 52 68-22 68 22 68-22 68 22v112l-68-22-68 22-68-22-68 22Z" transform="translate(0 4)" />
      <path d="M92 34v112M160 56v112M228 34v112" className="stroke-accent-soft" />
      <path d="M50 138c10-34 30-40 54-38s34 2 44-8" strokeDasharray="3 9" />
      <path d="M176 82c24-6 52-6 74-16" />
      <path d="M176 102c18 22 32 30 54 32" className="stroke-accent-soft" strokeDasharray="3 9" />
      <path className="fill-sun" d="m162 68 22 22-22 22-22-22Z" />
      <path d="M157 86c1-7 11-6 10 0-1 4-5 4-5 8M162 99v.5" />
      <circle className="fill-white" cx="50" cy="142" r="7" />
      <path className="fill-white" d="M262 70c-12-14-18-20-18-29a18 18 0 0 1 36 0c0 9-6 15-18 29Z" />
      <circle className="fill-sun" cx="262" cy="41" r="6" />
    </>
  ),
};

export default function ServiceArt({ name, className }: { name: ArtName; className?: string }) {
  return (
    <svg viewBox="0 0 320 190" fill="none" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round" aria-hidden className={`stroke-accent-deep ${className ?? ""}`}>
      {art[name]}
    </svg>
  );
}
