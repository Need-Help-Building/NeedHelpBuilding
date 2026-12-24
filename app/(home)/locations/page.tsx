import type { Metadata } from "next";
import PageHero from "@/components/landing/PageHero";
import { Container } from "@/components/landing/ui";
import SmartLink from "@/components/ui/SmartLink";
import { countries, locationsPage } from "@/content/locations";
import { breadcrumbJsonLd, pageMetadata } from "@/lib/seo";
import { JsonLd } from "@/lib/structured-data";

export const metadata: Metadata = pageMetadata({
  title: "Where We Work",
  description: "NHB builds software, online stores and AI agents for businesses in India, the UAE, the UK, the USA and Canada. See how we work in each.",
  path: "/locations",
});

export default function LocationsPage() {
  return (
    <main id="main">
      <JsonLd data={breadcrumbJsonLd([["Home", "/"], ["Locations", "/locations"]])} />
      <PageHero title={locationsPage.title} intro={locationsPage.intro} trail={[{ label: "Home", href: "/" }]} />
      <Container className="pt-16 md:pt-24">
        <ul className="grid gap-5 md:grid-cols-2">
          {countries.map((c) => (
            <li key={c.slug} className="group relative rounded-card bg-accent-wash p-6 transition-shadow hover:shadow-float md:p-8">
              <h2 className="text-[28px] tracking-[-0.02em]">
                <SmartLink href={`/locations/${c.slug}`} className="rounded-md group-hover:text-accent-strong after:absolute after:inset-0 after:rounded-card">
                  {c.name}
                </SmartLink>
              </h2>
              <p className="mt-3 text-base leading-relaxed font-light text-body">{c.intro}</p>
              <p className="mt-5 border-l-2 border-sun pl-4 text-[15px]">{c.time.title}</p>
            </li>
          ))}
        </ul>
      </Container>
    </main>
  );
}
