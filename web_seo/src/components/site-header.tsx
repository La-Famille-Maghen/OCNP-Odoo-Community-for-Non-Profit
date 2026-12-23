import { useEffect, useRef, useState } from "react";
import { Link, useLocation } from "@tanstack/react-router";
import { ArrowUpRight, ChevronDown, Menu, Pause, Sparkles, X } from "lucide-react";

const navigationGroups = [
  {
    id: "decouvrir",
    label: "Découvrir",
    items: [
      { to: "/projet", label: "Le projet OCNP", description: "Vision, genèse et publics" },
      {
        to: "/autres-projets",
        label: "Autres Projets",
        description: "Innovation solidaire et initiatives Maghen",
      },
      {
        to: "/association",
        label: "La Famille Maghen",
        description: "Mission, organisation et autres projets",
      },
      {
        to: "/feuille-de-route",
        label: "Feuille de route",
        description: "Étapes et critères de publication",
      },
      { to: "/gouvernance", label: "Gouvernance", description: "Décisions, licences et marques" },
    ],
  },
  {
    id: "fonctionnalites",
    label: "Fonctionnalités",
    items: [
      {
        to: "/fonctionnalites",
        label: "Vue d’ensemble",
        description: "Catalogue Community, OCA et ajouts OCNP",
      },
      {
        to: "/fonctionnalites/dons-adhesions",
        label: "Dons et adhésions",
        description: "Engagements, cotisations et donateurs",
      },
      {
        to: "/fonctionnalites/benevolat-stages",
        label: "Bénévolat et stages",
        description: "Missions, projets et conventions",
      },
      {
        to: "/fonctionnalites/subventions-partenariats",
        label: "Subventions et partenariats",
        description: "Financeurs, échéances et justificatifs",
      },
      {
        to: "/fonctionnalites/evenements-boutique",
        label: "Événements et boutique",
        description: "Inscriptions, billetterie et ventes",
      },
      {
        to: "/fonctionnalites/finance-documents",
        label: "Finance et documents",
        description: "Écritures, pièces et signature",
      },
    ],
  },
  {
    id: "ressources",
    label: "Ressources",
    items: [
      { to: "/architecture", label: "Architecture", description: "Community, OCA et extensions" },
      {
        to: "/documentation",
        label: "Documentation",
        description: "Guides attendus, prérequis et glossaire",
      },
      {
        to: "/securite",
        label: "Sécurité et données",
        description: "Responsabilités, sauvegardes et signalement",
      },
      {
        to: "/ressources",
        label: "Sources et liens",
        description: "Documents OCNP, Odoo, OCA et études",
      },
      {
        to: "/faq",
        label: "Questions fréquentes",
        description: "Disponibilité, coûts, usages et contribution",
      },
    ],
  },
] as const;

export function SiteHeader() {
  const [motionPaused, setMotionPaused] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const [openMenu, setOpenMenu] = useState<string | null>(null);
  const location = useLocation();
  const headerRef = useRef<HTMLElement>(null);
  const menuButtonRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    document.documentElement.classList.toggle("motion-paused", motionPaused);
    return () => document.documentElement.classList.remove("motion-paused");
  }, [motionPaused]);

  useEffect(() => {
    setMobileOpen(false);
    setOpenMenu(null);
  }, [location.pathname]);

  useEffect(() => {
    function closeOnEscape(event: KeyboardEvent) {
      if (event.key !== "Escape") return;
      // Le focus revient au bouton qui avait ouvert le menu refermé.
      const active = document.activeElement;
      if (active?.closest("#menu-mobile")) menuButtonRef.current?.focus();
      else active?.closest("[data-menu-group]")?.querySelector("button")?.focus();
      setOpenMenu(null);
      setMobileOpen(false);
    }
    function closeOnOutsideClick(event: PointerEvent) {
      if (headerRef.current && !headerRef.current.contains(event.target as Node)) setOpenMenu(null);
    }
    document.addEventListener("keydown", closeOnEscape);
    document.addEventListener("pointerdown", closeOnOutsideClick);
    return () => {
      document.removeEventListener("keydown", closeOnEscape);
      document.removeEventListener("pointerdown", closeOnOutsideClick);
    };
  }, []);

  return (
    <>
      <a href="#contenu" className="skip-link">
        Aller au contenu principal
      </a>
      <aside
        aria-label="Prochaine sortie"
        className="release-banner mx-4 mt-3 rounded-2xl border border-primary/15 bg-background px-5 py-2.5 text-center text-xs font-medium text-primary sm:mx-auto sm:w-fit sm:rounded-full sm:text-sm"
      >
        OCNP 19 · Première sortie prévue au premier trimestre 2027 · Tests internes en cours
      </aside>
      <header
        ref={headerRef}
        className="site-header sticky top-3 z-50 mx-4 mt-3 rounded-3xl border border-border/80 bg-background sm:mx-8 lg:mx-12"
      >
        <span className="header-aura" aria-hidden="true" />
        <span className="header-liseré" aria-hidden="true" />
        <div className="relative mx-auto flex h-[82px] max-w-7xl items-center justify-between gap-3 px-4 sm:gap-5 sm:px-6 lg:px-8">
          <Link
            to="/"
            aria-label="OCNP — Accueil"
            className="shrink-0 rounded-md focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
          >
            <img
              src="/img/ocnp-logo.webp"
              width={410}
              height={140}
              alt="OCNP — Odoo Community For Non Profit"
              className="h-auto w-[180px] mix-blend-multiply sm:w-[205px]"
            />
          </Link>
          <nav aria-label="Navigation principale" className="hidden items-center gap-1 xl:flex">
            {navigationGroups.map((group) => (
              <div
                key={group.id}
                data-menu-group
                className="relative"
                onBlur={(event) => {
                  const next = event.relatedTarget;
                  if (next && !event.currentTarget.contains(next)) setOpenMenu(null);
                }}
              >
                <button
                  type="button"
                  aria-expanded={openMenu === group.id}
                  aria-controls={`menu-${group.id}`}
                  onClick={() => setOpenMenu((current) => (current === group.id ? null : group.id))}
                  className="inline-flex items-center gap-1.5 rounded-full px-4 py-3 text-sm font-semibold text-muted-foreground transition-colors hover:bg-secondary hover:text-primary"
                >
                  {group.label}
                  <ChevronDown
                    className={`size-4 transition-transform ${openMenu === group.id ? "rotate-180" : ""}`}
                    aria-hidden="true"
                  />
                </button>
                {openMenu === group.id ? (
                  <div
                    id={`menu-${group.id}`}
                    className="absolute top-full left-1/2 w-[25rem] -translate-x-1/2 rounded-3xl border border-border bg-popover p-3 shadow-2xl shadow-secondary/70"
                  >
                    {group.items.map((item) => (
                      <Link
                        key={item.to}
                        to={item.to}
                        className="block rounded-2xl px-4 py-3 transition-colors hover:bg-secondary [&.active]:bg-secondary"
                      >
                        <span className="block text-sm font-bold text-foreground">
                          {item.label}
                        </span>
                        <span className="mt-1 block text-xs leading-5 text-muted-foreground">
                          {item.description}
                        </span>
                      </Link>
                    ))}
                  </div>
                ) : null}
              </div>
            ))}
            <Link
              to="/contribuer"
              className="rounded-full px-4 py-3 text-sm font-semibold text-muted-foreground hover:bg-secondary hover:text-primary [&.active]:text-primary"
            >
              Contribuer
            </Link>
          </nav>
          <div className="hidden xl:block">
            <Link to="/contact" className="button-primary">
              Nous écrire <ArrowUpRight className="size-4" aria-hidden="true" />
            </Link>
          </div>
          <button
            type="button"
            aria-label="Mettre les animations en pause"
            aria-pressed={motionPaused}
            title={motionPaused ? "Reprendre les animations" : "Mettre les animations en pause"}
            onClick={() => setMotionPaused((value) => !value)}
            className="motion-control inline-flex size-10 shrink-0 items-center justify-center rounded-full border border-border bg-card text-primary hover:bg-secondary focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-ring"
          >
            {motionPaused ? <Pause className="size-4" /> : <Sparkles className="size-4" />}
          </button>
          <button
            ref={menuButtonRef}
            type="button"
            className="inline-flex size-11 items-center justify-center rounded-full border border-border bg-card text-foreground xl:hidden"
            aria-label={mobileOpen ? "Fermer le menu" : "Ouvrir le menu"}
            aria-expanded={mobileOpen}
            aria-controls="menu-mobile"
            onClick={() => setMobileOpen((value) => !value)}
          >
            {mobileOpen ? <X className="size-5" /> : <Menu className="size-5" />}
          </button>
        </div>
        {mobileOpen ? (
          <nav
            id="menu-mobile"
            aria-label="Navigation mobile"
            className="mobile-panel relative max-h-[calc(100dvh-8rem)] overflow-y-auto rounded-b-3xl border-t border-border bg-background px-5 py-5 xl:hidden"
          >
            <div className="mx-auto max-w-7xl">
              <Link to="/" className="mobile-nav-link block">
                Accueil
              </Link>
              {navigationGroups.map((group) => (
                <details key={group.id} className="border-b border-border">
                  <summary className="flex items-center justify-between py-4 text-sm font-bold text-foreground">
                    {group.label}
                    <ChevronDown className="faq-chevron size-4 text-primary" aria-hidden="true" />
                  </summary>
                  <div className="pb-3 pl-3">
                    {group.items.map((item) => (
                      <Link
                        key={item.to}
                        to={item.to}
                        className="block rounded-xl px-3 py-3 text-sm font-medium text-muted-foreground hover:bg-secondary hover:text-primary"
                      >
                        {item.label}
                      </Link>
                    ))}
                  </div>
                </details>
              ))}
              <Link to="/contribuer" className="mobile-nav-link block">
                Contribuer au projet
              </Link>
              <Link to="/contact" className="button-primary mt-5 w-full">
                Nous écrire <ArrowUpRight className="size-4" />
              </Link>
            </div>
          </nav>
        ) : null}
      </header>
    </>
  );
}
