import type { Metadata } from "next";
import AiSection from "@/components/landing/AiSection";
import BlogTeaser from "@/components/landing/BlogTeaser";
import CareersPanel from "@/components/landing/CareersPanel";
import ConsultingSection from "@/components/landing/ConsultingSection";
import Faq from "@/components/landing/Faq";
import IndustryCarousel from "@/components/landing/IndustryCarousel";
import LandingHero from "@/components/landing/LandingHero";
import ProcessSteps from "@/components/landing/ProcessSteps";
import Quotes from "@/components/landing/Quotes";
import ServiceCards from "@/components/landing/ServiceCards";
import StackSection from "@/components/landing/StackSection";
import WhySection from "@/components/landing/WhySection";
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
      <WorkGrid />
      <ServiceCards />
      <AiSection />
      <IndustryCarousel />
      <WhySection />
      <ProcessSteps />
      <StackSection />
      <ConsultingSection />
      <Quotes />
      <Faq />
      <BlogTeaser />
      <CareersPanel />
    </main>
  );
}
