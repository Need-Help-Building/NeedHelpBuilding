import Image from "next/image";
import type { ReactNode } from "react";
import SmartLink from "@/components/ui/SmartLink";
import type { Img } from "@/content/home";
import { cn } from "@/lib/cn";

/** Building blocks shared by every page that uses the landing design. */

export function Container({ className, children }: { className?: string; children: ReactNode }) {
  return <div className={cn("mx-auto w-full max-w-[calc(var(--container-page)+2.5rem)] px-5 md:max-w-[calc(var(--container-page)+4rem)] md:px-8", className)}>{children}</div>;
}

const buttonStyles = {
  accent: "bg-accent-strong text-white hover:bg-accent-deep",
  sun: "bg-sun text-ink hover:bg-white",
  /** Outlined white, for use on sky panels. The tint keeps the label readable over clouds. */
  glass: "border border-white bg-accent-deep/90 text-white hover:bg-accent-deep",
  ink: "bg-ink text-white hover:bg-accent-deep",
  white: "bg-white text-ink hover:bg-accent-wash",
  outline: "border border-accent-strong text-accent-strong hover:bg-accent-wash",
};

const buttonSizes = {
  sm: "min-h-9 px-5 text-sm",
  md: "min-h-12 px-7 text-[15px]",
  lg: "min-h-[60px] px-8 text-base",
};

export function PillLink({
  href,
  variant = "accent",
  size = "md",
  className,
  children,
  onClick,
}: {
  href: string;
  variant?: keyof typeof buttonStyles;
  size?: keyof typeof buttonSizes;
  className?: string;
  children: ReactNode;
  onClick?: () => void;
}) {
  return (
    <SmartLink
      href={href}
      onClick={onClick}
      className={cn(
        "inline-flex items-center justify-center rounded-full text-center transition-colors duration-200",
        buttonStyles[variant],
        buttonSizes[size],
        className,
      )}
    >
      {children}
    </SmartLink>
  );
}

export function Tag({ className, children }: { className?: string; children: ReactNode }) {
  return (
    <p className={cn("inline-flex min-h-8 items-center rounded-full bg-accent-strong px-5 py-1 text-sm font-medium text-white", className)}>
      {children}
    </p>
  );
}

/** A product screenshot in a plain browser window. */
export function BrowserFrame({ image, sizes, eager, className }: { image: Img; sizes: string; eager?: boolean; className?: string }) {
  return (
    <div className={cn("overflow-hidden rounded-inner bg-white shadow-float", className)}>
      <div aria-hidden className="flex h-6 items-center gap-1.5 px-3.5">
        <span className="size-2 rounded-full bg-accent-soft" />
        <span className="size-2 rounded-full bg-accent-soft" />
        <span className="size-2 rounded-full bg-accent-soft" />
      </div>
      <Image
        src={image.src}
        alt={image.alt}
        width={image.width}
        height={image.height}
        sizes={sizes}
        loading={eager ? "eager" : "lazy"}
        className="aspect-[2/1] w-full object-cover object-top"
      />
    </div>
  );
}

export function SectionTitle({ id, className, children }: { id?: string; className?: string; children: ReactNode }) {
  return (
    <h2 id={id} className={cn("text-[32px] leading-[1.15] tracking-[-0.02em] md:text-[40px]", className)}>
      {children}
    </h2>
  );
}
