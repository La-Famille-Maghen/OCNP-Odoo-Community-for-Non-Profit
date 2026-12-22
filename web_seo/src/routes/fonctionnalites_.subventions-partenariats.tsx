import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages["subventions-partenariats"];

export const Route = createFileRoute("/fonctionnalites_/subventions-partenariats")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: GrantsPage,
});

function GrantsPage() {
  return <EditorialPage page={page} />;
}
