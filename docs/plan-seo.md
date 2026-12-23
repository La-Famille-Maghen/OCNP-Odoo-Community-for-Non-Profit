# Plan SEO — ocnp.maghen.org

Établi le 23/12/2026. **Étape 1 publiée le 23/12/2026** (sauf l'allègement de `/fonctionnalites/`). Étapes 2 et 3 à faire.

Mesure de départ Lighthouse (mobile) : performances 85 (accueil), 84 (`/fonctionnalites`), 94 (`/projet`) ; SEO 100 sur les trois.

Après publication (23/12/2026, un passage par page) : performances 93, 95 et 94 ; SEO 100 ; aucune
redirection sur les 21 adresses du sitemap, image de partage sur chacune. Reste : contraste des
surtitres magenta (accueil et `/projet`, accessibilité 96).

## Constat (mesuré sur le site en ligne)

Le site est déjà un site GitHub Pages : 21 pages prérendues en HTML, titres uniques, un seul `h1`
par page, URL canoniques, données structurées, sitemap, `robots.txt` et vraie page 404.

| Constat | Portée |
|---|---|
| 20 des 21 adresses du sitemap (toutes sauf l'accueil) répondent **301** vers la version avec `/` final, alors que la canonique est sans `/` | Signaux contradictoires pour les moteurs |
| Aucune image de partage (`og:image`) | Liens sans visuel sur les réseaux et messageries |
| Logo de 277 Ko et icône de 100 Ko, affichés en petit, sans dimensions déclarées | Chargement plus lent, décalages de mise en page |
| `/fonctionnalites/` pèse 197 Ko de HTML | Chargement plus lent |
| Descriptions de 187 et 169 caractères (`/feuille-de-route`, `/confidentialite`) | Extraits probablement tronqués |

Les performances (Core Web Vitals) n'ont **pas** été mesurées.

## Choix technique

Conserver TanStack Start (React) avec prérendu. Réécrire en Jekyll ou Astro allégerait le
JavaScript, mais ne corrigerait aucun des constats ci-dessus à lui seul.

## Étapes

### 0. Mesure de départ
Lighthouse sur l'accueil, `/fonctionnalites/` et une page éditoriale, pour comparer ensuite.

### 1. Technique
- Adresses avec `/` final partout : `src/lib/seo.ts`, sitemap, liens internes (`src/router.tsx`,
  `trailingSlash`), `scripts/check-pages.ts`.
- `og:image` et `twitter:image` (1200 × 630) dans `src/lib/seo.ts`.
- Logo et icône redimensionnés et convertis, avec `width` et `height`.
- Descriptions trop longues raccourcies.
- `check-pages.ts` fait échouer la publication si l'un de ces points régresse.

### 2. Référencement hors du site (actions de LFM)
- Google Search Console et Bing Webmaster Tools : validation par enregistrement DNS, envoi du sitemap.
- Liens vers ocnp.maghen.org depuis maghen.org, maghen.fr et la fiche du dépôt GitHub.
- Traiter le défi JavaScript de maghen.org, qui gêne une partie des robots (bug B2).

### 3. Contenu
Quelques pages répondant à des recherches réelles, par exemple « logiciel libre de gestion
d'association », « gérer les cotisations et les dons », « comptabilité associative ». À rédiger
à partir de fonctions vérifiées uniquement.

## Critères de réussite

Aucune redirection pour les adresses du sitemap, image de partage présente sur les 21 pages,
score SEO Lighthouse au moins égal à la mesure de départ, pages indexées visibles dans la
Search Console.
