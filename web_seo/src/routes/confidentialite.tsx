import { createFileRoute } from "@tanstack/react-router";
import { EditorialPage } from "@/components/editorial-page";
import { editorialPages } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const page = editorialPages.confidentialite;

export const Route = createFileRoute("/confidentialite")({
  staticData: { sitemap: true },
  head: () => createPageHead(page.seoTitle, page.seoDescription, page.path),
  component: PrivacyPage,
});

function PrivacyPage() {
  return <EditorialPage page={page} />;
}
