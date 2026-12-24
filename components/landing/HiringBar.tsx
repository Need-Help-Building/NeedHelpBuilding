import { ArrowRight } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { hiring } from "@/content/home";
import { Container } from "./ui";

/** Careers ribbon above the nav. Renders nothing when no role is marked urgent. */
export default function HiringBar() {
  if (hiring.roles.length === 0) return null;
  return (
    <aside aria-label="Open roles" className="pt-3 md:pt-4">
      <Container>
        <div className="flex min-h-11 items-center gap-x-5 rounded-full bg-sun pr-1.5 pl-5 text-sm text-ink">
          <p className="font-medium whitespace-nowrap">{hiring.label}</p>
          <ul className="hidden min-w-0 items-center gap-x-5 md:flex">
            {hiring.roles.map((r) => (
              <li key={r.href}>
                <SmartLink href={r.href} className="rounded-md underline decoration-ink/40 underline-offset-4 hover:decoration-ink">
                  {r.label}
                </SmartLink>
              </li>
            ))}
          </ul>
          <SmartLink
            href={hiring.cta.href}
            className="ml-auto inline-flex min-h-8 items-center gap-1.5 rounded-full bg-ink px-4 whitespace-nowrap text-white transition-colors hover:bg-accent-deep"
          >
            {hiring.cta.label}
            <ArrowRight aria-hidden className="size-3.5" />
          </SmartLink>
        </div>
      </Container>
    </aside>
  );
}
