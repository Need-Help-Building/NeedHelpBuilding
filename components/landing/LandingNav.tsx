"use client";

import { useEffect, useRef, useState } from "react";
import Image from "next/image";
import Link from "next/link";
import { Menu, X } from "lucide-react";
import SmartLink from "@/components/ui/SmartLink";
import { logo, nav } from "@/content/home";
import { site } from "@/content/site";
import { Container, PillLink } from "./ui";

export default function LandingNav() {
  const [open, setOpen] = useState(false);
  const toggleRef = useRef<HTMLButtonElement>(null);
  const barRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key !== "Escape") return;
      setOpen(false);
      toggleRef.current?.focus();
    };
    const onPointer = (e: PointerEvent) => {
      if (!barRef.current?.contains(e.target as Node)) setOpen(false);
    };
    document.addEventListener("keydown", onKey);
    document.addEventListener("pointerdown", onPointer);
    return () => {
      document.removeEventListener("keydown", onKey);
      document.removeEventListener("pointerdown", onPointer);
    };
  }, [open]);

  const close = () => setOpen(false);

  return (
    <header className="sticky top-0 z-40 pt-3">
      <Container>
        <div ref={barRef} className="relative flex h-16 items-center justify-between rounded-[22px] bg-white pr-3 pl-5 shadow-bar lg:pr-3">
          <Link href="/" aria-label={`${site.name} home`} className="rounded-md">
            <Image src={logo.src} alt={logo.alt} width={logo.width} height={logo.height} loading="eager" sizes="80px" className="h-8 w-auto" />
          </Link>

          <nav aria-label="Primary" className="hidden lg:block">
            <ul className="flex items-center gap-6 text-sm xl:gap-7">
              {nav.links.map((l) => (
                <li key={l.label}>
                  <SmartLink href={l.href} className="rounded-md py-2 whitespace-nowrap transition-colors hover:text-accent-strong">
                    {l.label}
                    {l.badge && <span className="ml-2 rounded-full bg-sun px-2.5 py-0.5 text-xs font-medium text-ink">{l.badge}</span>}
                  </SmartLink>
                </li>
              ))}
              <li>
                <PillLink href={nav.cta.href} variant="ink" size="sm">
                  {nav.cta.label}
                </PillLink>
              </li>
            </ul>
          </nav>

          <button
            ref={toggleRef}
            type="button"
            aria-expanded={open}
            aria-controls="mobile-menu"
            aria-label={open ? "Close menu" : "Open menu"}
            onClick={() => setOpen((v) => !v)}
            className="grid size-11 place-items-center rounded-full text-accent-strong hover:bg-accent-wash lg:hidden"
          >
            {open ? <X aria-hidden className="size-6" /> : <Menu aria-hidden className="size-6" />}
          </button>

          <nav
            id="mobile-menu"
            aria-label="Mobile"
            hidden={!open}
            className="absolute inset-x-0 top-[calc(100%+8px)] rounded-card bg-white p-5 shadow-float lg:hidden"
          >
            <ul>
              {nav.links.map((l) => (
                <li key={l.label}>
                  <SmartLink href={l.href} onClick={close} className="block rounded-xl px-3 py-3 text-lg hover:bg-accent-wash">
                    {l.label}
                    {l.badge && <span className="ml-2 rounded-full bg-sun px-2.5 py-0.5 text-xs font-medium text-ink">{l.badge}</span>}
                  </SmartLink>
                </li>
              ))}
            </ul>
            <PillLink href={nav.cta.href} onClick={close} className="mt-3 w-full">
              {nav.cta.label}
            </PillLink>
          </nav>
        </div>
      </Container>
    </header>
  );
}
