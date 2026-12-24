import type { ReactNode } from "react";
import SmartLink from "@/components/ui/SmartLink";
import { cn } from "@/lib/cn";

/** Building blocks shared by every page that uses the landing design. */

export function Container({ className, children }: { className?: string; children: ReactNode }) {
  return <div className={cn("mx-auto w-full max-w-[calc(var(--container-page)+2.5rem)] px-5 md:max-w-[calc(var(--container-page)+4rem)] md:px-8", className)}>{children}</div>;
}

const buttonStyles = {
  violet: "bg-violet-strong text-white hover:bg-violet-deep",
  white: "bg-white text-violet-deep hover:bg-violet-wash",
  /** Outlined white, for use on sky panels. The tint keeps the label readable over clouds. */
  glass: "border border-white bg-violet-deep/90 text-white hover:bg-violet-deep",
  outline: "border border-violet-strong text-violet-strong hover:bg-violet-wash",
};

const buttonSizes = {
  sm: "min-h-9 px-5 text-sm",
  md: "min-h-12 px-7 text-[15px]",
  lg: "min-h-[60px] px-8 text-base",
};

export function PillLink({
  href,
  variant = "violet",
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
    <p className={cn("inline-flex min-h-8 items-center rounded-full border border-violet px-5 py-1 text-sm text-violet-strong", className)}>
      {children}
    </p>
  );
}

export function SectionTitle({ id, className, children }: { id?: string; className?: string; children: ReactNode }) {
  return (
    <h2 id={id} className={cn("text-[32px] leading-[1.15] tracking-[-0.02em] md:text-[40px]", className)}>
      {children}
    </h2>
  );
}
