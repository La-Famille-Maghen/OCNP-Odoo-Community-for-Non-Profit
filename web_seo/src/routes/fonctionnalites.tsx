import { createFileRoute, Link, useHydrated } from "@tanstack/react-router";
import {
  ArrowRight,
  Blocks,
  Check,
  FileSignature,
  HandHeart,
  Landmark,
  Package,
  Search,
  SearchX,
  UsersRound,
  type LucideIcon,
} from "lucide-react";
import { z } from "zod";
import { PageHero, SectionHeading, StatusPill } from "@/components/page-elements";
import {
  catalogDomains,
  catalogOrigins,
  featureCatalog,
  filterCatalog,
  moduleInventories,
} from "@/lib/feature-catalog";
import { createPageHead } from "@/lib/seo";

export const Route = createFileRoute("/fonctionnalites")({
  staticData: { sitemap: true },
  validateSearch: z.object({
    q: z.string().optional(),
    origin: z.string().optional(),
    domain: z.string().optional(),
  }),
  head: () =>
    createPageHead(
      "Fonctionnalités OCNP 19 — Community, OCA et ajouts associatifs",
      "Explorez le catalogue OCNP 19 : comptabilité associative complète, signature électronique, RH, dons, projets et socle Odoo Community avec modules OCA.",
      "/fonctionnalites",
    ),
  component: FeaturesPage,
});
const domainIcons: Record<string, LucideIcon> = {
  Finance: Landmark,
  Équipes: UsersRound,
  Collecte: HandHeart,
  Logistique: Package,
};

function FeaturesPage() {
  const routeSearch = Route.useSearch();
  const hydrated = useHydrated();
  // Static HTML has no query; use that same initial state before restoring URL filters.
  const search = hydrated ? routeSearch : {};
  const navigate = Route.useNavigate();
  const origin = catalogOrigins.find((value) => value === search.origin) ?? "Toutes";
  const domain = catalogDomains.find((value) => value === search.domain) ?? "Tous";
  const query = search.q ?? "";
  const visible = filterCatalog(query, origin, domain);
  return (
    <>
      <PageHero
        eyebrow="Catalogue OCNP 19"
        title="Tout un écosystème. Une seule vision associative."
        description="Le socle Odoo Community, les extensions OCA, quelques modules tiers gratuits et les ajouts OCNP se complètent. Découvrez les fonctions par domaine et leur origine, sans confondre présence d’un module et validation d’un parcours."
        aside={<StatusPill>Première sortie prévue · T1 2027</StatusPill>}
      />
      <section className="mx-auto max-w-7xl px-5 py-16 sm:px-8 lg:px-12">
        <SectionHeading
          eyebrow="Les ajouts clés"
          title="Pensé pour les réalités de votre association."
        />
        <div className="mt-9 grid gap-5 md:grid-cols-3">
          {[
            {
              icon: Landmark,
              title: "Comptabilité complète",
              text: "Avec un plan comptable associatif : un ajout annoncé pour OCNP 19.",
              path: "/fonctionnalites/finance-documents" as const,
            },
            {
              icon: FileSignature,
              title: "Signature électronique",
              text: "Des documents à signer, relier et conserver dans vos parcours de gestion.",
              path: "/fonctionnalites/finance-documents" as const,
            },
            {
              icon: UsersRound,
              title: "Ressources humaines plurielles",
              text: "Salariés, bénévoles, stagiaires et réserve civique : un cadre pour chaque engagement.",
              path: "/fonctionnalites/benevolat-stages" as const,
            },
          ].map((item) => (
            <Link
              key={item.title}
              to={item.path}
              className="feature-highlight group rounded-3xl border border-primary/20 bg-secondary/40 p-7"
            >
              <item.icon className="size-9 text-primary" aria-hidden="true" />
              <p className="mt-5 text-xs font-bold text-primary">AJOUT OCNP 19 ANNONCÉ</p>
              <h2 className="mt-2 font-display text-2xl font-semibold">{item.title}</h2>
              <p className="mt-3 text-sm leading-7 text-muted-foreground">{item.text}</p>
              <span className="mt-5 inline-flex items-center gap-2 text-xs font-bold text-primary">
                Explorer le parcours <ArrowRight className="size-4" />
              </span>
            </Link>
          ))}
        </div>
        <p className="mt-6 max-w-4xl text-sm leading-7 text-muted-foreground">
          Ces ajouts sont annoncés par La Famille Maghen pour OCNP 19. Ils ne constituent pas une
          certification comptable ou juridique. Les applications Enterprise ne sont pas incluses ;
          les alternatives et leur niveau de couverture restent à qualifier. Les développements
          propres (préfixe maghen_) qui s’y prêtent sont destinés à être proposés à l’OCA, sans
          garantie d’acceptation.
        </p>
      </section>
      <section className="border-y border-border bg-card" id="catalogue">
        <div className="mx-auto max-w-7xl px-5 py-16 sm:px-8 lg:px-12">
          <div className="flex flex-wrap items-end justify-between gap-6">
            <SectionHeading
              eyebrow="Explorer les fonctions"
              title="Un catalogue lisible, du terrain au module."
            />
            <span className="rounded-2xl bg-secondary px-5 py-3 font-display text-xl font-semibold text-primary">
              {featureCatalog.length} familles fonctionnelles
            </span>
          </div>
          <div className="mt-9 grid gap-4 md:grid-cols-[minmax(0,1fr)_15rem]">
            <div className="relative">
              <Search className="absolute top-4 left-4 size-5 text-primary" aria-hidden="true" />
              <label htmlFor="catalog-search" className="sr-only">
                Rechercher une fonctionnalité ou un module
              </label>
              <input
                id="catalog-search"
                className="form-field pl-12"
                placeholder="Dons, signature, bénévoles, stock, hr…"
                value={query}
                onChange={(event) =>
                  void navigate({
                    search: (prev) => ({ ...prev, q: event.target.value || undefined }),
                    replace: true,
                    resetScroll: false,
                  })
                }
              />
            </div>
            <div>
              <label htmlFor="catalog-domain" className="sr-only">
                Filtrer par domaine
              </label>
              <select
                id="catalog-domain"
                className="form-field"
                value={domain}
                onChange={(event) =>
                  void navigate({
                    search: (prev) => ({
                      ...prev,
                      domain: event.target.value === "Tous" ? undefined : event.target.value,
                    }),
                    resetScroll: false,
                  })
                }
              >
                {catalogDomains.map((value) => (
                  <option key={value}>{value}</option>
                ))}
              </select>
            </div>
          </div>
          <div className="mt-5 flex flex-wrap gap-2" role="group" aria-label="Filtrer par origine">
            {catalogOrigins.map((value) => (
              <button
                type="button"
                key={value}
                aria-pressed={origin === value}
                onClick={() =>
                  void navigate({
                    search: (prev) => ({ ...prev, origin: value === "Toutes" ? undefined : value }),
                    resetScroll: false,
                  })
                }
                className={`rounded-full border px-4 py-2.5 text-xs font-bold transition-colors ${origin === value ? "border-primary bg-primary text-primary-foreground" : "border-border bg-background text-muted-foreground hover:border-primary hover:text-primary"}`}
              >
                {value}
              </button>
            ))}
          </div>
          <p className="mt-6 text-sm text-muted-foreground" aria-live="polite">
            {visible.length} famille{visible.length > 1 ? "s" : ""} affichée
            {visible.length > 1 ? "s" : ""}
          </p>
          <div
            key={`${query}-${origin}-${domain}`}
            className="catalog-results mt-6 grid gap-5 md:grid-cols-2 lg:grid-cols-3"
          >
            {visible.map((item) => {
              const Icon = domainIcons[item.domain] ?? Blocks;
              return (
                <article
                  key={item.title}
                  className="catalog-card flex min-w-0 flex-col rounded-3xl border border-border bg-background p-6"
                >
                  <div className="flex items-center justify-between gap-3">
                    <span className="rounded-2xl bg-secondary p-3 text-primary">
                      <Icon className="size-6" aria-hidden="true" />
                    </span>
                    <span className="rounded-full bg-secondary px-3 py-1.5 text-[0.65rem] font-bold text-primary">
                      {item.origin}
                    </span>
                  </div>
                  <p className="mt-6 text-xs font-bold text-primary">{item.domain}</p>
                  <h2 className="mt-2 font-display text-xl leading-7 font-semibold">
                    {item.title}
                  </h2>
                  <p className="mt-3 text-sm leading-7 text-muted-foreground">{item.description}</p>
                  <p className="mt-5 border-t border-border pt-4 text-xs leading-6 break-words text-muted-foreground">
                    <span className="font-bold text-foreground">
                      {item.origin === "Ajouts OCNP" ? "Approche annoncée" : "Modules de référence"}{" "}
                      :{" "}
                    </span>
                    {item.modules}
                  </p>
                  <span className="mt-3 flex items-start gap-2 text-[0.68rem] leading-5 text-muted-foreground">
                    <Check className="mt-0.5 size-3.5 shrink-0 text-primary" />
                    {item.origin === "Ajouts OCNP"
                      ? "Ajout annoncé · validation avant sortie publique"
                      : item.origin === "Modules tiers gratuits"
                        ? "Éditeur tiers · activation OCNP à vérifier"
                        : "Présence en branche 19.0 · activation OCNP à vérifier"}
                  </span>
                  {item.path ? (
                    <Link
                      to={item.path}
                      className="mt-auto inline-flex items-center gap-2 pt-5 text-xs font-bold text-primary"
                    >
                      Voir le parcours associatif <ArrowRight className="size-4" />
                    </Link>
                  ) : null}
                </article>
              );
            })}
          </div>
          {!visible.length ? (
            <div className="mt-7 rounded-3xl bg-secondary/40 p-8 text-center">
              <SearchX className="mx-auto size-8 text-primary" />
              <h2 className="mt-4 font-display text-2xl font-semibold">
                Aucune famille ne correspond
              </h2>
              <button
                type="button"
                className="button-secondary mt-5"
                onClick={() => void navigate({ search: {}, resetScroll: false })}
              >
                Réinitialiser les filtres
              </button>
            </div>
          ) : null}
        </div>
      </section>
      <section className="mx-auto max-w-7xl px-5 py-16 sm:px-8 lg:px-12">
        <SectionHeading
          eyebrow="Inventaire et sources"
          title="Aller plus loin, sans masquer les limites."
          description="Le catalogue regroupe les fonctions pour faciliter leur compréhension. L’inventaire ci-dessous liste aussi les modules techniques et localisations du code Community, ainsi que les modules des dépôts OCA consultés en branche 19.0."
        />
        <p className="mt-5 max-w-4xl text-sm leading-7 text-muted-foreground">
          Contrôle éditorial du 18 décembre 2026. Les modules de test sont exclus. L’écosystème OCA
          comprend de nombreux autres dépôts : cette sélection n’est pas un inventaire exhaustif de
          toute l’OCA. Le dépôt OCA/donation 19.0 consulté ne contient pas encore de module métier ;
          les fonctionnalités des autres versions ne sont pas présentées comme acquises.
        </p>
        <div className="mt-8 space-y-3">
          {moduleInventories.map((inventory) => (
            <details key={inventory.label} className="rounded-2xl border border-border bg-card p-5">
              <summary className="flex items-center justify-between gap-4 font-semibold">
                <span>{inventory.label}</span>
                <span className="shrink-0 text-xs text-primary">
                  {inventory.modules.length} modules · +
                </span>
              </summary>
              <a
                href={inventory.url}
                target="_blank"
                rel="noreferrer"
                className="mt-4 inline-block text-sm font-bold text-primary underline underline-offset-4"
              >
                Consulter la source en branche 19.0
              </a>
              <div className="mt-5 flex max-h-96 flex-wrap gap-2 overflow-y-auto">
                {inventory.modules.map((name) => (
                  <code
                    key={name}
                    className="max-w-full rounded-lg bg-secondary px-2 py-1 text-[0.68rem] break-all text-primary"
                  >
                    {name}
                  </code>
                ))}
              </div>
            </details>
          ))}
        </div>
        <aside className="mt-10 rounded-3xl border border-footer-line border-l-primary bg-footer p-8 text-footer-foreground">
          <h2 className="font-display text-2xl font-semibold">
            Une fonction présente n’est pas une conformité garantie.
          </h2>
          <p className="mt-4 max-w-3xl text-sm leading-7 text-footer-muted">
            Dons et reçus fiscaux restent distincts. Comptabilité, signature et dossiers RH
            demandent des règles d’accès, des procédures et une validation adaptées à votre
            association. Les noms Planning, Documents et Sign désignent des applications Enterprise,
            pas des fonctionnalités natives Community.
          </p>
          <Link
            to="/architecture"
            className="mt-6 inline-flex items-center gap-2 text-sm font-bold text-footer-foreground"
          >
            Comprendre le socle technique <ArrowRight className="size-4" />
          </Link>
        </aside>
      </section>
    </>
  );
}
