import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages["benevolat-stages"];

export const Route = createFileRoute("/fonctionnalites_/benevolat-stages")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: VolunteersPage,
});

function VolunteersPage() {
  return <EditorialPage page={page} />;
}
