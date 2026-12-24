import type { Metadata } from "next";
import Image from "next/image";
import { notFound } from "next/navigation";
import PageHero from "@/components/landing/PageHero";
import { Container, PillLink, SectionTitle } from "@/components/landing/ui";
import SmartLink from "@/components/ui/SmartLink";
import { nav, services, storefronts, work } from "@/content/home";
import { countries, getCountry, locationsPage } from "@/content/locations";
import { site } from "@/content/site";
import { breadcrumbJsonLd, clip, pageMetadata } from "@/lib/seo";
import { JsonLd } from "@/lib/structured-data";

interface Props {
  params: Promise<{ country: string }>;
}

export const dynamicParams = false;

export function generateStaticParams() {
  return countries.map((c) => ({ country: c.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const country = getCountry((await params).country);
  if (!country) return {};
  return pageMetadata({ title: country.headline, description: clip(country.intro), path: `/locations/${country.slug}` });
}

/** The few fields a work card needs, from either the lead project or a storefront. */
function workItem(name: string) {
  if (name === work.lead.name) return { name, category: work.lead.category, image: work.lead.image.src, href: work.lead.links[0].href };
  const s = storefronts.find((x) => x.name === name);
  if (!s) throw new Error(`Unknown project "${name}" in content/locations.ts`);
  return { name, category: s.category, image: s.image, href: s.url };
}

export default async function CountryPage({ params }: Props) {
  const country = getCountry((await params).country);
  if (!country) notFound();
  const path = `/locations/${country.slug}`;

  const service = {
    "@context": "https://schema.org",
    "@type": "Service",
    name: country.headline,
    serviceType: "Software development",
    description: country.intro,
    url: `${site.url}${path}`,
    provider: { "@id": `${site.url}/#organization` },
    areaServed: { "@type": "Country", name: country.name, identifier: country.code },
  };

  return (
    <main id="main">
      <JsonLd data={service} />
      <JsonLd data={breadcrumbJsonLd([["Home", "/"], ["Locations", "/locations"], [country.name, path]])} />
      <PageHero
        title={country.headline}
        intro={country.intro}
        trail={[
          { label: "Home", href: "/" },
          { label: "Locations", href: "/locations" },
        ]}
      >
        <PillLink href={nav.cta.href} variant="sun" className="mt-9">
          Start a project
        </PillLink>
      </PageHero>

      <section aria-labelledby="time-title" className="pt-20 md:pt-28">
        <Container className="grid gap-5 lg:grid-cols-[minmax(0,2fr)_minmax(0,3fr)] lg:gap-14">
          <SectionTitle id="time-title">{country.time.title}</SectionTitle>
          <p className="text-xl leading-relaxed font-light text-body md:text-2xl">{country.time.body}</p>
        </Container>
      </section>

      <section aria-labelledby="plan-title" className="pt-20 md:pt-28">
        <Container>
          <SectionTitle id="plan-title">What to plan for in {country.inText}</SectionTitle>
          <ul className="mt-9 grid gap-5 md:grid-cols-2">
            {country.plan.map((p) => (
              <li key={p.title} className="rounded-card bg-accent-wash p-6 md:p-8">
                <h3 className="text-xl tracking-[-0.01em]">{p.title}</h3>
                <p className="mt-2.5 text-base leading-relaxed font-light text-body">{p.body}</p>
              </li>
            ))}
          </ul>
          <p className="mt-5 text-sm font-light text-body">{locationsPage.legalNote}</p>
        </Container>
      </section>

      <section aria-labelledby="country-work-title" className="pt-20 md:pt-28">
        <Container>
          <SectionTitle id="country-work-title">Work to look at first</SectionTitle>
          <p className="mt-4 text-lg font-light text-body">{country.workIntro}</p>
          <ul className="mt-9 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            {country.work.map(workItem).map((w) => (
              <li key={w.name} className="group relative">
                <Image src={w.image} alt={`${w.name} website`} width={1200} height={750} sizes="(min-width: 1024px) 374px, (min-width: 640px) 48vw, 100vw" className="aspect-[16/10] w-full rounded-card bg-accent-wash object-cover object-top shadow-bar" />
                <h3 className="mt-4 px-1 text-xl">
                  <SmartLink href={w.href} className="rounded-md group-hover:text-accent-strong after:absolute after:inset-0 after:rounded-card">
                    {w.name}
                  </SmartLink>
                </h3>
                <p className="mt-1 px-1 text-[15px] font-light text-body">{w.category}</p>
              </li>
            ))}
          </ul>
        </Container>
      </section>

      <section aria-labelledby="country-services-title" className="pt-20 md:pt-28">
        <Container>
          <SectionTitle id="country-services-title">What we build</SectionTitle>
          <ul className="mt-8">
            {services.items.map((s) => (
              <li key={s.title} className="grid gap-2 border-t border-accent-soft py-6 md:grid-cols-[minmax(0,2fr)_minmax(0,3fr)] md:gap-8">
                <h3 className="text-xl">
                  <SmartLink href={s.href} className="rounded-md text-accent-strong underline-offset-4 hover:underline">
                    {s.title}
                  </SmartLink>
                </h3>
                <p className="text-base leading-relaxed font-light text-body">{s.body}</p>
              </li>
            ))}
          </ul>
        </Container>
      </section>

      <section aria-labelledby="country-faq-title" className="pt-20 md:pt-28">
        <Container className="grid gap-8 lg:grid-cols-[minmax(0,2fr)_minmax(0,3fr)] lg:gap-14">
          <SectionTitle id="country-faq-title">Questions from {country.inText}</SectionTitle>
          <dl className="grid gap-7">
            {country.faq.map((f) => (
              <div key={f.q}>
                <dt className="text-lg">{f.q}</dt>
                <dd className="mt-2 text-base leading-relaxed font-light text-body">{f.a}</dd>
              </div>
            ))}
          </dl>
        </Container>
      </section>
    </main>
  );
}
