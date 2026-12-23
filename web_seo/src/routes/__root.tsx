import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import {
  Outlet,
  Link,
  createRootRouteWithContext,
  useRouter,
  HeadContent,
  Scripts,
  type ErrorComponentProps,
} from "@tanstack/react-router";
import { useEffect, type ReactNode } from "react";

import "@fontsource-variable/manrope";
import "@fontsource-variable/bricolage-grotesque";
import manropeLatin from "@fontsource-variable/manrope/files/manrope-latin-wght-normal.woff2?url";
import bricolageLatin from "@fontsource-variable/bricolage-grotesque/files/bricolage-grotesque-latin-wght-normal.woff2?url";
import appCss from "../styles.css?url";
import { reportLovableError } from "../lib/lovable-error-reporting";
import { SiteHeader } from "@/components/site-header";
import { SiteFooter } from "@/components/site-footer";
import { Toaster } from "@/components/ui/sonner";

// Les deux polices latines sont demandées dès le départ, pour limiter le décalage à l’affichage.
const fontPreload = (href: string) => ({
  rel: "preload",
  as: "font",
  type: "font/woff2",
  href,
  crossOrigin: "anonymous" as const,
});

function NotFoundComponent() {
  return (
    <div className="flex min-h-[65vh] items-center justify-center bg-background px-4 py-20">
      <div className="max-w-md text-center">
        <p className="font-display text-7xl font-semibold text-primary">404</p>
        <h1 className="mt-4 font-display text-3xl font-semibold text-foreground">
          Cette page est introuvable
        </h1>
        <p className="mt-3 leading-7 text-muted-foreground">
          Elle a peut-être été déplacée. Revenez à l’accueil pour poursuivre votre découverte
          d’OCNP.
        </p>
        <Link to="/" className="button-primary mt-7">
          Revenir à l’accueil
        </Link>
      </div>
    </div>
  );
}

function ErrorComponent({ error, reset }: ErrorComponentProps) {
  console.error(error);
  const router = useRouter();
  useEffect(() => {
    reportLovableError(error, { boundary: "tanstack_root_error_component" });
  }, [error]);

  return (
    <div className="flex min-h-[65vh] items-center justify-center bg-background px-4 py-20">
      <div className="max-w-md text-center">
        <h1 className="font-display text-3xl font-semibold tracking-tight text-foreground">
          Cette page n’a pas pu s’afficher
        </h1>
        <p className="mt-3 leading-7 text-muted-foreground">
          Vous pouvez réessayer ou revenir à la page d’accueil.
        </p>
        <div className="mt-7 flex flex-wrap justify-center gap-3">
          <button
            onClick={() => {
              router.invalidate();
              reset();
            }}
            className="button-primary"
          >
            Réessayer
          </button>
          <a href="/" className="button-secondary">
            Revenir à l’accueil
          </a>
        </div>
      </div>
    </div>
  );
}

export const Route = createRootRouteWithContext<{ queryClient: QueryClient }>()({
  staticData: { sitemap: false },
  head: () => ({
    meta: [
      { charSet: "utf-8" },
      { name: "viewport", content: "width=device-width, initial-scale=1" },
      { title: "OCNP — Odoo Community For Non Profit" },
      {
        name: "description",
        content:
          "OCNP réunit la gestion associative dans un environnement intégré, libre et auto-hébergeable fondé sur Odoo Community 19.",
      },
      { name: "author", content: "La Famille Maghen" },
      { property: "og:title", content: "OCNP — Odoo Community For Non Profit" },
      {
        property: "og:description",
        content: "Le projet open source de gestion associative porté par La Famille Maghen.",
      },
      { property: "og:type", content: "website" },
      { property: "og:locale", content: "fr_FR" },
      { name: "twitter:card", content: "summary_large_image" },
      { name: "theme-color", content: "#9A2B6D" },
    ],
    links: [
      fontPreload(manropeLatin),
      fontPreload(bricolageLatin),
      { rel: "stylesheet", href: appCss },
      { rel: "icon", type: "image/png", href: "/favicon.png" },
    ],
  }),
  shellComponent: RootShell,
  component: RootComponent,
  notFoundComponent: NotFoundComponent,
  errorComponent: ErrorComponent,
});

function RootShell({ children }: { children: ReactNode }) {
  return (
    <html lang="fr">
      <head>
        <HeadContent />
      </head>
      <body>
        {children}
        <Scripts />
      </body>
    </html>
  );
}

function RootComponent() {
  const { queryClient } = Route.useRouteContext();
  const router = useRouter();

  // Le routeur gère le défilement (haut de page, ancres, retour). Seul le focus est déplacé ici,
  // après un changement de page sans ancre.
  useEffect(
    () =>
      router.subscribe("onResolved", ({ fromLocation, toLocation, pathChanged }) => {
        if (!fromLocation || !pathChanged || toLocation.hash) return;
        document.getElementById("contenu")?.focus({ preventScroll: true });
      }),
    [router],
  );

  return (
    <QueryClientProvider client={queryClient}>
      <SiteHeader />
      <main id="contenu" tabIndex={-1}>
        <Outlet />
      </main>
      <SiteFooter />
      <Toaster position="bottom-center" />
    </QueryClientProvider>
  );
}
