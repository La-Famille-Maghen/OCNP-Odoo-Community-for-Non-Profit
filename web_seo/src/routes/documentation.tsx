import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages.documentation;

export const Route = createFileRoute("/documentation")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: DocumentationPage,
});

function DocumentationPage() {
  return <EditorialPage page={page} />;
}
