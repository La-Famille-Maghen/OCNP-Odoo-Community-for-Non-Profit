import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages["finance-documents"];

export const Route = createFileRoute("/fonctionnalites_/finance-documents")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: FinancePage,
});

function FinancePage() {
  return <EditorialPage page={page} />;
}
