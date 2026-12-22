import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages["mentions-legales"];

export const Route = createFileRoute("/mentions-legales")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: LegalPage,
});

function LegalPage() {
  return <EditorialPage page={page} />;
}
