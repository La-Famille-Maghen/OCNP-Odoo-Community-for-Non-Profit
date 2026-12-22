import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages.gouvernance;

export const Route = createFileRoute("/gouvernance")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: GovernancePage,
});

function GovernancePage() {
  return <EditorialPage page={page} />;
}
