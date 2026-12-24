import type { Metadata } from "next";
import BlogTeaser from "@/components/landing/BlogTeaser";
import ClosingPanel from "@/components/landing/ClosingPanel";
import Highlights from "@/components/landing/Highlights";
import LandingHero from "@/components/landing/LandingHero";
import MeasureSection from "@/components/landing/MeasureSection";
import Quotes from "@/components/landing/Quotes";
import SkySection from "@/components/landing/SkySection";
import WorkGrid from "@/components/landing/WorkGrid";
import { JsonLd } from "@/lib/structured-data";
import { seo } from "@/content/home";
import { site } from "@/content/site";

export const metadata: Metadata = {
  alternates: { canonical: "/" },
};

const webPageJsonLd = {
  "@context": "https://schema.org",
  "@type": "WebPage",
  "@id": `${site.url}/#webpage`,
  url: site.url,
  name: seo.title,
  description: seo.description,
  isPartOf: { "@id": `${site.url}/#website` },
  about: { "@id": `${site.url}/#organization` },
  inLanguage: "en",
};

export default function HomePage() {
  return (
    <main id="main">
      <JsonLd data={webPageJsonLd} />
      <LandingHero />
      <SkySection />
      <MeasureSection />
      <Highlights />
      <WorkGrid />
      <Quotes />
      <BlogTeaser />
      <ClosingPanel />
    </main>
  );
}
