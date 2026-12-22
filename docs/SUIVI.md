# Suivi des bugs connus et leçons apprises

## Bugs ouverts

| N° | Constat (22/12/2026) | Impact | Piste |
|---|---|---|---|
| B1 | Site importé de Lovable non commité ; son build en CI n'a encore jamais tourné sur ce dépôt | Ancien site toujours en ligne | Commit, push, `gh run watch` |
| B2 | `maghen.org` sert un défi JavaScript (`/aes.js`) aux clients non navigateurs, et 520 à `curl` | Images liées cassées (GitHub, e-mails, réseaux), robots et intégrations gênés | Projet `maghen.org` : revoir l'hébergement ou le proxy |
| B3 | Le visuel OCNP affiche `contact@maghen.eu` | Incohérence de domaine | Régénérer l'image |
| B4 | Licence du dépôt (GPL-3.0) non alignée avec les modules AGPL-3 ; 3 modules LGPL dépendent d'AGPL | Bloquant avant publication | Avis juridique, voir [compat.md](compat.md) |
| B5 | La présentation annonce des modules « à identifier » alors que l'instance interne en utilise | Documentation en retard | Réaligner le § 5.1 après validation des états |

## Bugs corrigés (en attente de revue)

| Constat | Cause | Correction |
|---|---|---|
| Build Jekyll en échec : `command not found: jekyll` | `setup-ruby` cherchait le `Gemfile` à la racine | `working-directory: web_seo` |
| Tout le dépôt publié comme site | Second workflow `static.yml` (`path: '.'`) concurrent | Workflow supprimé |
| `ocnp.maghen.org` destiné à afficher e-PhotoID Express | `web_seo/` copié tel quel, seul le domaine remplacé | Vrai site OCNP |
| Build Lovable jamais réussi (`ENOENT dist/client`) | Hors Lovable, Nitro écrit dans `.output/public` | `scripts/prepare-pages.ts` accepte les deux |
| Build dépendant de lovable.app pour les images | Images non versionnées | Copiées dans `web_seo/public/__l5e/` |
| Liens « code du site » vers un dépôt privé | Dépôt temporaire non public | Liens vers `web_seo/` de ce dépôt |
| Image du README cassée | Liée sur `maghen.eu` (voir B2) | Image versionnée dans le dépôt |

## Leçons apprises

- Sous Windows, `git archive` applique `core.autocrlf` : extraire en LF, sinon Prettier rejette tout.

- « Reprendre le système » d'un autre site ne veut pas dire copier son contenu : relire le rendu.
- Un seul workflow de déploiement GitHub Pages par dépôt.
- GitHub Pages ignore `_headers` et `.htaccess`.
- Vérifier un site avec plusieurs `User-Agent` : un navigateur qui répond 200 ne prouve rien pour les robots.
- Une affirmation de succès dans un message de commit se vérifie avec `gh run list` et une requête sur le site.
