import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages["dons-adhesions"];

export const Route = createFileRoute("/fonctionnalites_/dons-adhesions")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: DonationsPage,
});

function DonationsPage() {
  return <EditorialPage page={page} />;
}
