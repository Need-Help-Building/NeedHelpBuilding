import Image from "next/image";
import Link from "next/link";
import SmartLink from "@/components/ui/SmartLink";
import { footer, logo } from "@/content/home";
import { site } from "@/content/site";
import ClosingPanel from "./ClosingPanel";
import { Container } from "./ui";

export default function LandingFooter() {
  return (
    <footer className="pt-24 pb-10 md:pt-32">
      <ClosingPanel />
      <Container>
        <div className="grid gap-10 sm:grid-cols-2 lg:grid-cols-[1.3fr_repeat(4,1fr)]">
          <div>
            <Link href="/" aria-label={`${site.name} home`} className="inline-block rounded-md">
              <Image src={logo.src} alt={logo.alt} width={logo.width} height={logo.height} sizes="100px" className="h-10 w-auto" />
            </Link>
            <p className="mt-5 max-w-60 text-[15px] leading-relaxed font-light text-body">{footer.line}</p>
          </div>
          {footer.columns.map((c) => (
            <nav key={c.title} aria-label={c.title}>
              <h2 className="text-[15px] font-medium">{c.title}</h2>
              <ul className="mt-3 text-[15px] font-light text-body">
                {c.links.map((l) => (
                  <li key={l.label}>
                    <SmartLink href={l.href} className="inline-block rounded-md py-1.5 transition-colors hover:text-accent-strong">
                      {l.label}
                    </SmartLink>
                  </li>
                ))}
              </ul>
            </nav>
          ))}
        </div>
        <p className="mt-14 text-sm font-light text-body">
          © {new Date().getFullYear()} {site.name}
        </p>
      </Container>
    </footer>
  );
}
