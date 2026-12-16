# OCNP — mini-site (Jekyll)

Site de présentation du projet **OCNP — Odoo Community For Non Profit**, édité par l'association **LA FAMILLE MAGHEN** (loi 1901).

Ce dépôt contient le mini-site multipage destiné au référencement, généré par **Jekyll** : layout + includes partagés pour éviter toute duplication du header / drawer / footer / `<head>`.

## Structure

```
/
├── _config.yml                      Config Jekyll (url, valeurs SEO par défaut)
├── Gemfile                          Dépendance : jekyll ~> 4.3
├── _layouts/
│   └── default.html                 Squelette HTML commun
├── _includes/
│   ├── head.html                    <head> (meta/OG/canonical depuis le front-matter)
│   ├── header.html                  Barre + bouton burger
│   ├── drawer.html                  Menu latéral (état actif via `nav:`)
│   ├── footer.html                  Pied de page (unique, partagé)
│   └── scripts.html                 consent.js + site.js
├── index.html                       Landing — front-matter + contenu <main>
├── a-propos.html · comment-ca-marche.html · tarifs.html · faq.html
├── aide-support.html · presentation-app.html · 404.html
├── informations-legales/            Hub juridique + CGU/CGV/confidentialité/mentions/cookies
├── robots.txt · sitemap.xml (13 URLs) · sitemap-images.xml · humans.txt
└── assets/
    ├── css/site.css                 Feuille unique (variables CSS, mobile-first)
    ├── js/{site,consent}.js          Drawer + bandeau cookies (vanilla)
    ├── fonts/                        Inter & Outfit auto-hébergés (woff2, RGPD)
    └── img/                         Logo, captures, OG image (WebP)
```

Chaque page = un **front-matter** (`title`, `description`, `nav`, éventuels `keywords`,
`robots`, `og_image`, `twitter_image`, `no_canonical`) suivi de son contenu `<main>`
(et de ses blocs JSON-LD). Tout le reste (head, chrome) vient du layout.

## Build & déploiement

```bash
bundle install
bundle exec jekyll serve     # aperçu local sur http://localhost:4000
bundle exec jekyll build     # génère _site/
```

> Déploiement : le workflow GitHub Actions (`.github/workflows/deploy.yml`) lance `jekyll build`, puis publie `web_seo/_site/` sur **GitHub Pages** (branche `gh-pages`). 
> 
> **Configuration du domaine Cloudflare :**
> 1. Créez un domaine `ocnp.maghen.org` dans Cloudflare
> 2. Configurez les enregistrements DNS A vers les IPs de GitHub Pages (185.186.155.150 et 185.186.155.151)
> 3. Configurez GitHub Pages pour utiliser le domaine `ocnp.maghen.org` dans les paramètres du dépôt
> 4. Vérifiez que le site est accessible à l'adresse https://ocnp.maghen.org

## Gestion des secrets

Ce dépôt est public. Aucun secret (clé API, mot de passe, jeton, clé privée) ne doit être commité dans le code.

Les secrets nécessaires sont gérés via **GitHub Secrets** (Settings > Secrets and variables > Actions) :

| Secret | Description | Exemple |
|--------|-------------|---------|
| `POSTHOG_KEY` | Clé d'ingestion PostHog (publique par design) | `phc_XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX` |
| `POSTHOG_HOST` | Hôte PostHog Cloud EU | `https://eu.i.posthog.com` |

Ces secrets sont injectés dans le build via les variables d'environnement GitHub Actions et ne sont jamais écrits dans le dépôt.

## SEO

- Title + description uniques par page
- `<link rel="canonical">` auto-référent
- `<link rel="alternate" hreflang="x-default">` (site monolingue FR)
- Open Graph + Twitter Card
- JSON-LD : Organization, SoftwareApplication, FAQPage, HowTo, OfferCatalog, BreadcrumbList, ContactPage, WebPage
- Back-link dofollow vers `maghen.org/projets/e-photo-id-express/`

## Langues supportées (par l'app)

Français · العربية · Українська · English · Русский · 中文 · Español · Deutsch

