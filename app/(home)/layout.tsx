import type { Metadata, Viewport } from "next";
import { Poppins } from "next/font/google";
import "./landing.css";
import ChatWidget from "@/components/landing/ChatWidget";
import HiringBar from "@/components/landing/HiringBar";
import LandingFooter from "@/components/landing/LandingFooter";
import LandingNav from "@/components/landing/LandingNav";
import { cn } from "@/lib/cn";
import { JsonLd, siteJsonLd } from "@/lib/structured-data";
import { hiring, seo } from "@/content/home";
import { site } from "@/content/site";

const poppins = Poppins({
  subsets: ["latin"],
  weight: ["300", "400", "500"],
  variable: "--font-poppins",
  display: "swap",
});

export const metadata: Metadata = {
  metadataBase: new URL(site.url),
  title: { default: seo.title, template: `%s | ${site.name}` },
  description: seo.description,
  applicationName: site.name,
  authors: [{ name: site.name, url: site.url }],
  creator: site.name,
  publisher: site.name,
  formatDetection: { email: false, address: false, telephone: false },
  icons: {
    icon: [
      { url: "/favicon.png", type: "image/png", sizes: "32x32" },
      { url: "/icon.png", type: "image/png", sizes: "192x192" },
    ],
    apple: [{ url: "/apple-icon.png", type: "image/png", sizes: "180x180" }],
    shortcut: ["/favicon.png"],
  },
  openGraph: {
    type: "website",
    locale: "en_US",
    url: site.url,
    siteName: site.name,
    title: seo.title,
    description: seo.description,
  },
  twitter: { card: "summary_large_image", title: seo.title, description: seo.description },
  robots: { index: true, follow: true, googleBot: { index: true, follow: true, "max-image-preview": "large", "max-snippet": -1 } },
};

export const viewport: Viewport = { themeColor: "#0a2156", colorScheme: "light" };

/** Root layout for the accent landing design. Pages added to this group get its nav, footer, font and tokens. */
export default function LandingLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" className={poppins.variable}>
      {/* Every page opens with a dark hero that runs up behind the ribbon and nav; --ribbon-h is the ribbon's height. */}
      <body className={cn("bg-white font-sans text-ink", hiring.roles.length > 0 ? "[--nav-h:76px] [--ribbon-h:56px]" : "[--nav-h:76px] [--ribbon-h:0px]")}>
        <JsonLd data={siteJsonLd()} />
        <a
          href="#main"
          className="fixed top-3 left-3 z-50 -translate-y-24 rounded-full bg-ink px-5 py-2.5 text-sm text-white focus:translate-y-0"
        >
          Skip to content
        </a>
        <HiringBar />
        <LandingNav />
        {children}
        <LandingFooter />
        <ChatWidget />
      </body>
    </html>
  );
}
