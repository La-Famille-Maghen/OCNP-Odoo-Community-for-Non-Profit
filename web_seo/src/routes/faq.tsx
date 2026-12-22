import { useMemo, useState } from "react";
import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowRight, ChevronDown, Search, SearchX, X } from "lucide-react";
import { PageHero } from "@/components/page-elements";
import { faqItems } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

const faqCategories = [
  "Toutes",
  "Disponibilité",
  "Usage",
  "Technique",
  "Sécurité",
  "Contribution",
  "Gouvernance",
] as const;
type FaqCategory = (typeof faqCategories)[number];

const faqJsonLd = {
  "@context": "https://schema.org",
  "@type": "FAQPage",
  mainEntity: faqItems.map((item) => ({
    "@type": "Question",
    name: item.question,
    acceptedAnswer: { "@type": "Answer", text: item.answer },
  })),
};

export const Route = createFileRoute("/faq")({
  staticData: { sitemap: true },
  head: () =>
    createPageHead(
      "Questions fréquentes — OCNP",
      "Disponibilité, gratuité, auto-hébergement, licence Odoo, données et contribution : trouvez les réponses aux principales questions sur OCNP.",
      "/faq",
      faqJsonLd,
    ),
  component: FaqPage,
});

function normalize(value: string) {
  return value
    .normalize("NFD")
    .replace(/\p{Diacritic}/gu, "")
    .toLowerCase();
}

function FaqPage() {
  const [query, setQuery] = useState("");
  const [category, setCategory] = useState<FaqCategory>("Toutes");
  const filtered = useMemo(() => {
    const needle = normalize(query.trim());
    return faqItems.filter((item) => {
      const inCategory = category === "Toutes" || item.category === category;
      const matchesQuery =
        !needle || normalize(`${item.question} ${item.answer} ${item.category}`).includes(needle);
      return inCategory && matchesQuery;
    });
  }, [query, category]);

  function resetFilters() {
    setQuery("");
    setCategory("Toutes");
  }

  return (
    <>
      <PageHero
        eyebrow="Questions fréquentes"
        title="Des réponses claires, y compris sur les limites."
        description="Disponibilité, coûts, hébergement, licence ou contribution : l’essentiel pour comprendre ce qu’OCNP vise et ce que le projet ne promet pas."
      />
      <section className="mx-auto max-w-5xl px-5 py-16 sm:px-8 lg:px-12 lg:py-24">
        <div className="relative">
          <Search className="pointer-events-none absolute top-1/2 left-5 size-5 -translate-y-1/2 text-muted-foreground" />
          <label htmlFor="faq-search" className="sr-only">
            Rechercher dans les questions fréquentes
          </label>
          <input
            id="faq-search"
            type="search"
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="Rechercher : gratuité, données, licence, contribution…"
            className="form-field py-4 pr-12 pl-13 shadow-sm"
          />
          {query ? (
            <button
              type="button"
              onClick={() => setQuery("")}
              aria-label="Effacer la recherche"
              className="absolute top-1/2 right-4 flex size-8 -translate-y-1/2 items-center justify-center rounded-full text-muted-foreground hover:bg-muted hover:text-primary"
            >
              <X className="size-4" />
            </button>
          ) : null}
        </div>
        <div
          className="mt-6 flex flex-wrap gap-2"
          role="group"
          aria-label="Filtrer les questions par catégorie"
        >
          {faqCategories.map((item) => (
            <button
              key={item}
              type="button"
              aria-pressed={category === item}
              onClick={() => setCategory(item)}
              className={`rounded-full border px-3.5 py-2 text-xs font-bold transition-colors ${category === item ? "border-primary bg-primary text-primary-foreground" : "border-border bg-card text-muted-foreground hover:border-primary hover:text-primary"}`}
            >
              {item}
            </button>
          ))}
        </div>
        <div className="mt-5 flex items-center justify-between gap-4" aria-live="polite">
          <p className="text-sm text-muted-foreground">
            {filtered.length} réponse{filtered.length > 1 ? "s" : ""}
            {query ? ` pour « ${query} »` : ""}
            {category !== "Toutes" ? ` dans ${category}` : ""}
          </p>
          {query || category !== "Toutes" ? (
            <button type="button" onClick={resetFilters} className="text-xs font-bold text-primary">
              Tout afficher
            </button>
          ) : null}
        </div>
        {filtered.length ? (
          <div key={`${query}-${category}`} className="faq-results mt-7 space-y-3">
            {filtered.map((item) => (
              <details
                key={item.question}
                className="group rounded-2xl border border-border bg-card px-5 open:border-primary/30 open:shadow-md open:shadow-secondary/40 sm:px-7"
              >
                <summary className="flex items-center justify-between gap-5 py-5 sm:py-6">
                  <span>
                    <span className="mb-2 block text-[0.62rem] font-bold tracking-[0.12em] text-primary uppercase">
                      {item.category}
                    </span>
                    <span className="font-display text-lg leading-7 font-semibold sm:text-xl">
                      {item.question}
                    </span>
                  </span>
                  <span className="flex size-9 shrink-0 items-center justify-center rounded-full bg-muted text-primary">
                    <ChevronDown className="faq-chevron size-4 transition-transform" />
                  </span>
                </summary>
                <p className="max-w-3xl border-t border-border pt-5 pb-6 text-sm leading-8 text-muted-foreground">
                  {item.answer}
                </p>
              </details>
            ))}
          </div>
        ) : (
          <div className="mt-8 rounded-3xl border border-border bg-card px-6 py-14 text-center">
            <SearchX className="mx-auto size-8 text-primary" />
            <h2 className="mt-5 font-display text-2xl font-semibold">
              Aucune réponse ne correspond
            </h2>
            <p className="mt-3 text-sm text-muted-foreground">
              Essayez un terme plus court, une autre catégorie ou posez directement votre question à
              l’équipe.
            </p>
            <div className="mt-6 flex flex-wrap justify-center gap-3">
              <button type="button" onClick={resetFilters} className="button-secondary">
                Réinitialiser les filtres
              </button>
              <Link to="/contact" className="button-primary">
                Nous écrire <ArrowRight className="size-4" />
              </Link>
            </div>
          </div>
        )}
      </section>
      <section className="border-t border-border bg-secondary/45">
        <div className="mx-auto flex max-w-5xl flex-col gap-5 px-5 py-10 sm:flex-row sm:items-center sm:justify-between sm:px-8 lg:px-12">
          <div>
            <h2 className="font-display text-xl font-semibold">
              Votre question reste sans réponse ?
            </h2>
            <p className="mt-2 text-sm text-muted-foreground">
              L’équipe du projet vous répond directement par e-mail.
            </p>
          </div>
          <Link to="/contact" className="button-primary shrink-0">
            Contacter le projet <ArrowRight className="size-4" />
          </Link>
        </div>
      </section>
    </>
  );
}
