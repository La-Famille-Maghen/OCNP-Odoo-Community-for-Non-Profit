import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages["evenements-boutique"];

export const Route = createFileRoute("/fonctionnalites_/evenements-boutique")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: EventsPage,
});

function EventsPage() {
  return <EditorialPage page={page} />;
}
