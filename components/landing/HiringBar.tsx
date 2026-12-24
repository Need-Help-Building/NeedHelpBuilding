import { ArrowRight } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { hiring } from "@/content/home";
import { Container } from "./ui";

/** Careers ribbon above the nav, drawn over the dark hero. Renders nothing when no role is marked urgent. */
export default function HiringBar() {
  if (hiring.roles.length === 0) return null;
  return (
    <aside aria-label="Open roles" className="on-accent relative z-30 h-(--ribbon-h) pt-3">
      <Container>
        <div className="flex h-11 items-center gap-x-5 rounded-full border border-white/25 bg-night/75 pr-5 pl-1.5 text-sm text-white backdrop-blur-md">
          <p className="rounded-full bg-sun px-4 py-1.5 font-medium whitespace-nowrap text-ink">{hiring.label}</p>
          <ul className="hidden min-w-0 items-center gap-x-6 md:flex">
            {hiring.roles.map((r) => (
              <li key={r.href}>
                <SmartLink href={r.href} className="rounded-md underline-offset-4 hover:underline">
                  {r.label}
                </SmartLink>
              </li>
            ))}
          </ul>
          <SmartLink href={hiring.cta.href} className="ml-auto inline-flex min-h-8 items-center gap-1.5 rounded-md font-medium whitespace-nowrap underline-offset-4 hover:underline">
            {hiring.cta.label}
            <ArrowRight aria-hidden className="size-3.5" />
          </SmartLink>
        </div>
      </Container>
    </aside>
  );
}
