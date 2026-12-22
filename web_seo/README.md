# Site public OCNP — https://ocnp.maghen.org

Site français de présentation d'OCNP : 21 pages prérendues (TanStack Start, React), sans
serveur applicatif, compte ni stockage de formulaire.

Créé avec Lovable, puis importé ici depuis le dépôt temporaire
`La-Famille-Maghen/ocnp-odoo-community-for-non-profit-3833afa1` (commit `27cd7b1`).

## Développer et contrôler

Avec Bun 1.4.5 (ou `npx bun@1.4.5` s'il n'est pas installé) :

```sh
bun install --frozen-lockfile
bun run dev
bun run lint
bun run test --maxWorkers=2
bun run build:pages    # export statique contrôlé dans dist/pages
```

## Publication

Le workflow [`.github/workflows/deploy.yml`](../.github/workflows/deploy.yml), à la racine du
dépôt, publie `dist/pages` à chaque push sur `main` qui touche `web_seo/`. Les images sont
versionnées dans `public/__l5e/` : la publication ne dépend pas de lovable.app.

DNS : CNAME `ocnp` vers `la-famille-maghen.github.io`, en « DNS only ».

## Réimporter depuis Lovable

Lovable continue d'écrire dans le dépôt temporaire, pas ici. Un réimport écraserait les
adaptations suivantes, à conserver :

- `scripts/prepare-pages.ts` : lit `.output/public` hors Lovable et utilise les images locales ;
- `src/lib/content.ts` et `src/lib/editorial-pages.ts` : liens « code du site » vers ce dépôt,
  texte sur l'hébergement ;
- `public/__l5e/`, `public/.well-known/security.txt`, `.gitattributes`, ce README.
