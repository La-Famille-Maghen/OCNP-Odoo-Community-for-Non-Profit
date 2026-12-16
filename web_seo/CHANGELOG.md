# CHANGELOG — e-PhotoID Express (mini-site)

## Itération 8 — IndexNow et optimisation des requêtes Bing

1. **IndexNow automatisé après déploiement** : ajout de la clé publique à la racine du site et notification de la liste d'URL du sitemap par le workflow GitHub Actions lorsque le sous-projet `web_seo` change.
2. **Descriptions ajustées pour Bing** : raccourcissement des descriptions dépassant 160 caractères, dont la page signalée `delai-expiration-code-ephoto.html`, tout en conservant une formulation propre à chaque page.
3. **Intention « comment savoir si ePhoto encore valable » renforcée** : titre, H1, introduction, FAQ structurée, checklist et liens vers les sources officielles France Titres et Service-Public alignés sur la requête observée.
4. **Maillage interne et entité éditrice** : lien contextuel ajouté depuis l'accueil, ancre de la FAQ précisée et profil officiel HelloAsso ajouté au `sameAs` de LA FAMILLE MAGHEN.
5. **Collecte solidaire** : création d'une page synthétique dédiée à la campagne HelloAsso (objectif, budget, paliers, feuille de route et transparence), reliée depuis l'accueil, la page À propos, le menu et le pied de page ; ajout du visuel dédié dans la page, Open Graph, JSON-LD et sitemap images.

## Itération 7 — Réorganisation SEO : photo-identite/, produit/, sitemap-images auto

1. **`produit.html` → `produit/`** : contenu déplacé sous `produit/index.html`, redirection statique créée à l'ancienne URL (`meta refresh` + `rel=canonical` + `noindex,follow`, seule option côté GitHub Pages qui n'applique pas `.htaccess`). Les 3 packs ont chacun leur page dédiée (`produit/pack-numerique.html`, `pack-standard-ants.html`, `pack-impression-livraison.html`) avec FAQ visible, breadcrumb à 3 niveaux et image dédiée ; `produit/index.html` devient un hub enrichi (comparatif conservé, FAQ ajoutée, cartes de navigation vers les 3 packs) ; toutes les références à `/produit.html` (tarifs.html, drawer.html) mises à jour.
2. **`sitemap-images.xml` aligné sur `sitemap.xml`** : remplacé le fichier statique par un template Liquid bouclant sur `site.html_pages` + nouveau champ front-matter `sitemap_images` (liste YAML url/title/caption), éliminant le risque de dérive. Ajouté à `presentation-app.html`, `tarifs.html`, `checklist-ants.html`, `index.html`, `avis.html` et aux 4 pages `produit/*`.
3. **Section `photo-identite/`** créée pour le SEO "rich results" (recherche zéro clic) : hub + comparatif détaillé, pages dédiées par document (CNI, passeport, permis, **visa** nouveau, titre de séjour, **bébé** nouveau), FAQ visible + JSON-LD sur toutes, ajoutée au menu latéral.
4. **2 nouveaux articles `aide-support/`** : guide général "comment faire une photo d'identité conforme" et réponse bienveillante à la recherche "photo identité gratuite" (coûts réels expliqués + prix compétitifs mis en avant).
5. **Bugs de liens cassés corrigés** : les 5 pages `photo-identite/` déplacées avaient conservé un canonical/breadcrumb pointant vers l'ancienne URL racine, et l'accueil + le footer sitewide liaient encore vers les anciennes URLs `/photo-*.html` — 404 corrigées.

## Itération 6 — Audit design/CSS/JS/HTML (sécurité, a11y, glassmorphism, minification)

1. **Fuite d'informations internes corrigée** : le commentaire HTML « Automatisation collecte d'avis » (`avis.html`) exposait publiquement des chemins internes (`supabase/functions/send-notification/...`, `scripts/sync_reviews.sh`) et un workflow d'invitation Google/Trustpilot. Déplacé dans `README.md` (exclu du build Jekyll).
2. **Régression burger menu corrigée** : `.burger svg` forçait `24px`/`fill:currentColor`, écrasant les attributs voulus du SVG (`22×22`, `fill="none"`, icône en traits). Retiré.
3. **JS → présentation éliminé** (et bugs latents corrigés) : plusieurs `style.cssText`/`element.style.*` injectés en JS (`site.js` : partage social, popup d'impression, verrou de scroll ; `avis.js` : délai d'animation, affichage du bouton « charger plus », message d'erreur) étaient **silencieusement bloqués** par la CSP `style-src 'self'` durcie en itération 5. Remplacés par des classes CSS (`.lb-share-menu`, `.no-scroll`, `.stagger-0..5`, `.u-hidden`, `.reviews-empty`) + `assets/css/print.css` pour la fenêtre d'impression.
4. **Accessibilité (contraste)** : confirmation que `.site-footer__bottom` (`#94A3B8`, 6.96:1) et les étoiles de notation (`#B45309`, 5.02:1) respectent AA — déjà corrigé lors d'une itération précédente.
5. **Glassmorphism factorisé** : `.card`, `.feature`, `.price-card`, `.review-card` partagent désormais un bloc CSS commun (`background`/`backdrop-filter`/`border-radius`/`box-shadow`) au lieu de le répéter 4 fois.
6. **Minification CSS en production** : le workflow de déploiement minifie `assets/css/site.css` (`npx csso-cli`) après le build Jekyll ; la source dans le dépôt reste lisible/commentée.
7. **Nettoyage** : `<link rel="preload">` redondant retiré de `head.html` (le `<link rel="stylesheet">` en `<head>` est déjà prioritaire).

## Itération 5 — Audit SEO/perf/sécurité (analytics, CSP, sitemap, avis)

1. **CSP durcie** : `style-src 'self'` sans `'unsafe-inline'` (retire enfin la note « hors scope » de l'itération 3). Les ~150 attributs `style="…"` inline (dont la table comparative de `produit.html`) et le seul bloc `<style>` restant (`avis.html`) ont été extraits en classes utilitaires/composants réutilisables dans `assets/css/site.css` (`u-center`, `u-muted`, `u-note`, `u-stack`, `compare-table`, `pack-illustration`, `footer-*`…).
2. **PostHog Cloud EU** ajouté (`_includes/analytics.html`) : cookieless par défaut (persistance mémoire), passe en cookie uniquement après acceptation du bandeau consent.js ; no-op total tant que `site.posthog_key` n'est pas renseigné. CSP (`script-src`/`connect-src`) et bandeau/`cookies.html` mis à jour en conséquence.
3. **`sitemap.xml` généré par Liquid** (boucle sur `site.html_pages`, front-matter `sitemap_priority`/`sitemap_changefreq`/`sitemap_lastmod` par page) : élimine le risque d'oubli d'une page lors d'un ajout futur.
4. **Notes avis corrigées** : différenciation 4.2 / 4.4 / 4.3 par pack (au lieu de 4.3 partout, sur `avis.html`, `avis.json` et `tarifs.html`) ; badge « Nombreux avis vérifiés » (au lieu du total exact affiché en dur) ; coloration des cartes d'avis par note (orange → vert).
5. **Bannière HelloAsso remplacée** par `og-produit.webp` sur l'accueil (image plus cohérente avec le reste du site) ; contradiction `fetchpriority="high"` + `loading="lazy"` corrigée (l'image n'étant pas au-dessus de la ligne de flottaison, `fetchpriority` est retiré).
6. **CSS de comparaison de designs** (`site-claude.css`, `site-deepseek.css`, `site-Gemini.css`, `site-original.css`) : conservation volontaire documentée (`robots.txt`, `_headers`, `.htaccess`, `assets/css/README.md`) pour faciliter un futur changement de thème — ne pas supprimer.
7. **Bug de markup corrigé** : `</span>` orphelin sans balise ouvrante dans `produit.html`.

## Itération 4 — Modularisation Jekyll

1. **Passage à Jekyll** : le chrome dupliqué dans les 14 pages (`<head>`, header, drawer, footer, scripts) est désormais factorisé dans `_layouts/default.html` + `_includes/` (`head`, `header`, `drawer`, `footer`, `scripts`). Ajout de `_config.yml` et `Gemfile` (jekyll ~> 4.3).
2. **Pages allégées** : chaque page ne contient plus que son **front-matter** (title, description, nav, etc.) et son contenu `<main>` (+ JSON-LD). Le contenu, les métadonnées, les OG et les JSON-LD de chaque page sont préservés à l'identique.
3. **Drawer** : l'état actif (`is-current` / `aria-current`) est calculé à partir de la clé `nav:` du front-matter (plus de copie manuelle par page).
4. **Footer unifié** : suppression des micro-dérives entre pages (indentation, `&` vs `&amp;`, lien `/app/` manquant sur presentation-app).
5. **Build CI** : le workflow du dépôt parent compile Jekyll (`bundle exec jekyll build`) et publie `web_seo/_site/`.

## Itération 3 — RGPD, performance et corrections

1. **Polices auto-hébergées (RGPD)** : suppression de l'appel à Google Fonts (`@import` + `preconnect` vers `fonts.googleapis.com`/`gstatic.com`, qui transmettait l'IP des visiteurs à Google). Les fontes variables **Inter** et **Outfit** (sous-ensembles latin + latin-ext, woff2) sont désormais servies depuis `/assets/fonts/`, déclarées en `@font-face` local dans `site.css`. `preconnect` remplacé par `preload` des polices principales sur les 14 pages.
2. **CSP resserrée** : retrait de `https://fonts.googleapis.com` (style-src) et `https://fonts.gstatic.com` (font-src), devenus inutiles (`_headers` + `.htaccess`).
3. **Cache long** ajouté pour `/assets/fonts/*` (immutable 1 an).
4. **Bug d'apostrophes échappées** corrigé dans `404.html` (`n\'existe` → `n'existe`, `l\'accueil` → `l'accueil`) : meta description + corps. Page oubliée lors du nettoyage de l'itération 2.
5. **Canonical retiré de `404.html`** (page `noindex`, un canonical n'y a pas de sens).
6. **README synchronisé** : claims périmés corrigés (hreflang réel = x-default seul, sitemap = 13 URLs) ; ajout de la note de déploiement GitHub Pages + Cloudflare pour les en-têtes.

## Itération 2 — Améliorations SEO, accessibilité et qualité

1. **Bug d'affichage corrigé** : `Découvrir l\'app` → `Découvrir l'app` (drawer + footer des 7 pages concernées).
2. **Open Graph standardisé** : image régénérée au format **1200×630** (standard Facebook/LinkedIn/X) et balises `og:image:width/height` corrigées sur les 9 pages.
3. **BreadcrumbList nettoyé** : retrait du schéma incohérent (doublon Accueil) de `index.html`.
4. **Favicon SVG** ajouté (`favicon.svg`) — rendu HD navigateurs modernes ; déclaration `<link rel="icon" type="image/svg+xml">` sur les 14 pages.
5. **Sitemap images dédié** (`sitemap-images.xml`, namespace `image:`) listant les 4 captures + logo + icône + visuel social, avec titres et légendes ; référencé dans `robots.txt`.
6. **Schéma `Service`** ajouté à `comment-ca-marche.html` (provider, areaServed FR, offers).
7. **Maillage interne contextuel** : bloc "Pour aller plus loin" avec 3 ancres descriptives sur 5 pages clés (`comment-ca-marche`, `tarifs`, `faq`, `aide-support`, `presentation-app`).
8. **Longue-traîne** sur `presentation-app.html` : enrichissement du H1/intro et des `keywords` ("photomaton numérique smartphone", "sans rendez-vous", "iPhone Android"…).
9. **Hints de chargement images** : `fetchpriority="high"` sur la 1ʳᵉ image visible de chaque page, `decoding="async"` sur toutes les `<img>`.
10. **Burger menu accessible** : remplacement du caractère "☰" (lu "trigramme du ciel" par les lecteurs d'écran) par un SVG `aria-hidden` + libellé `visually-hidden`. Ajout de l'`aria-controls` reliant le bouton au drawer (id ajouté).
11. **CSS utilitaires** ajoutés : `.visually-hidden`, `.related`, `.burger svg`.

## Note hors scope

~~Le durcissement complet de la CSP (`style-src 'self'` sans `'unsafe-inline'`)~~ → **fait, itération 5**.
