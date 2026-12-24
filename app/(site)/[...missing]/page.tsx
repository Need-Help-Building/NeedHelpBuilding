import { notFound } from "next/navigation";

/**
 * The app has two root layouts, (home) and (site), so Next has no single layout for unmatched URLs.
 * This catch-all keeps the 404 page inside the (site) header and footer.
 */
export default function MissingPage() {
  notFound();
}
