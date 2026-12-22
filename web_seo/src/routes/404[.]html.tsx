import { createFileRoute, Link } from "@tanstack/react-router";

export const Route = createFileRoute("/404.html")({
  staticData: { sitemap: false },
  head: () => ({
    meta: [
      { title: "Page introuvable — OCNP" },
      {
        name: "description",
        content:
          "Cette page OCNP est introuvable. Retrouvez l’accueil et le catalogue des fonctionnalités.",
      },
      { name: "robots", content: "noindex, follow" },
      { property: "og:title", content: "Page introuvable — OCNP" },
      { property: "og:description", content: "Revenez à l’accueil pour découvrir OCNP 19." },
      { property: "og:type", content: "website" },
      { name: "twitter:card", content: "summary" },
    ],
  }),
  component: NotFoundPage,
});

function NotFoundPage() {
  return (
    <section className="mx-auto flex min-h-[65vh] max-w-3xl flex-col items-center justify-center px-5 py-20 text-center">
      <p className="font-display text-7xl font-semibold text-primary">404</p>
      <h1 className="mt-4 font-display text-3xl font-semibold">Cette page est introuvable</h1>
      <p className="mt-4 leading-7 text-muted-foreground">
        Elle a peut-être été déplacée. Retrouvez le projet OCNP et ses parcours associatifs.
      </p>
      <div className="mt-7 flex flex-wrap justify-center gap-3">
        <Link to="/" className="button-primary">
          Revenir à l’accueil
        </Link>
        <Link to="/fonctionnalites" className="button-secondary">
          Voir les fonctionnalités
        </Link>
      </div>
    </section>
  );
}
