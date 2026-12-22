import { GITHUB_URL, SITE_URL, type PagePath } from "@/lib/content";

export function createPageHead(
  title: string,
  description: string,
  path: PagePath = "/",
  jsonLd?: Record<string, unknown>,
) {
  const canonical = `${SITE_URL}${path}`;
  const structuredData =
    jsonLd ??
    (path === "/"
      ? {
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "Organization",
              "@id": `${SITE_URL}/#association`,
              name: "La Famille Maghen",
              url: "https://maghen.fr/",
              identifier: ["W343027898", "883931222"],
            },
            {
              "@type": "WebSite",
              "@id": `${SITE_URL}/#site`,
              url: `${SITE_URL}/`,
              name: "OCNP — Odoo Community For Non Profit",
              inLanguage: "fr-FR",
              publisher: { "@id": `${SITE_URL}/#association` },
            },
            {
              "@type": "SoftwareApplication",
              name: "OCNP — Odoo Community For Non Profit",
              applicationCategory: "BusinessApplication",
              softwareVersion: "19",
              description,
              codeRepository: GITHUB_URL,
              author: { "@id": `${SITE_URL}/#association` },
            },
          ],
        }
      : {
          "@context": "https://schema.org",
          "@graph": [
            {
              "@type": "WebPage",
              name: title,
              description,
              url: canonical,
              inLanguage: "fr-FR",
              isPartOf: { "@id": `${SITE_URL}/#site` },
            },
            {
              "@type": "BreadcrumbList",
              itemListElement: [
                { "@type": "ListItem", position: 1, name: "Accueil", item: `${SITE_URL}/` },
                { "@type": "ListItem", position: 2, name: title, item: canonical },
              ],
            },
          ],
        });

  return {
    meta: [
      { title },
      { name: "description", content: description },
      { property: "og:title", content: title },
      { property: "og:description", content: description },
      { property: "og:type", content: "website" },
      { property: "og:locale", content: "fr_FR" },
      { property: "og:url", content: canonical },
      { name: "twitter:card", content: "summary_large_image" },
    ],
    links: [{ rel: "canonical", href: canonical }],
    scripts: [{ type: "application/ld+json", children: JSON.stringify(structuredData) }],
  };
}
