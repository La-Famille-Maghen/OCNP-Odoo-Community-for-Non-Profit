import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages.architecture;

export const Route = createFileRoute("/architecture")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: ArchitecturePage,
});

function ArchitecturePage() {
  return <EditorialPage page={page} />;
}
