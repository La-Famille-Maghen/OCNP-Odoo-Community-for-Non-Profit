# TODO — OCNP

Dernière mise à jour : 23/12/2026. Suivi des bugs et leçons : [docs/SUIVI.md](docs/SUIVI.md).

## À faire par Rostant (débloque le reste)

- [ ] Valider la liste blanche de [docs/construction-ocnp19.md](docs/construction-ocnp19.md).
- [x] Relire puis commiter le site : étape 1 du [plan SEO](docs/plan-seo.md) et corrections de contenu.
- [x] Lire l’[audit du site](docs/audit-site-web.md) : lots A à E retenus, un à la fois.
- [x] Lot A de l’audit publié et vérifié en ligne (23/12/2026).
- [x] Correction du décalage (B9) et pages légales publiées et vérifiées en ligne (23/12/2026).
- [x] Fiche GitHub renseignée et quatre premiers tickets créés (#1 à #4, 23/12/2026).
- [x] Nom du projet décidé (23/12/2026) : nom conservé, avec le second nom « Outil Collaboratif Numérique Partagé »,
      basé sur Odoo Community 19.
- [x] Animations du site publiées et vérifiées en ligne (23/12/2026). Leur rythme reste à juger à l’œil,
      et Safari, Firefox et un vrai téléphone n’ont pas été essayés.
- [ ] Relire puis commiter le lot C de l’audit (catalogue, bandeau mobile), puis le vérifier en ligne.
- [ ] Valider l’exemple de texte « le bénéfice d’abord » (`docs/prive/ocnp-lot-c-textes.md`).
- [ ] Corriger les 33 erreurs de type du site (liens sans `/` final), puis faire jouer `tsc` par la
      vérification du dépôt `web_seo`. Elles datent d’avant les animations.
- [ ] Déclarer le site à la Search Console (Lighthouse refait après publication le 23/12/2026).
- [x] Surtitres en prune (contraste) : fait dans le lot A.
- [ ] Corriger le téléphone sur maghen.org et dans les données structurées de maghen.fr
      (le bon numéro est celui du site OCNP).
- [ ] Modules OCA : trancher la licence et signer le CLA, voir [docs/modules-oca.md](docs/modules-oca.md).
- [x] Site déplacé dans son propre dépôt, monté en sous-module dans `web_seo/` ; plus de réimport Lovable.
- [ ] Débrancher Lovable, dépublier la version `lovable.app`, puis supprimer le dépôt temporaire
      `…-3833afa1` (sauvegarde locale faite).
- [ ] Valider la publication de `docs/compat.md` (liste des modules de l'instance interne).
- [ ] Valider les mentions légales du site (directeur de la publication, siège).
- [ ] Faire trancher la licence : le dépôt est en GPL-3.0, beaucoup de modules sont en AGPL-3.
- [ ] Confirmer les droits sur le code LFM avant publication.
- [x] Bannière du README remplacée par l’illustration du site, sans texte : les informations à jour sont
      écrites dessous, en Markdown (23/12/2026).
- [ ] Supprimer les secrets GitHub `CLOUDFLARE_*` du dépôt, devenus inutiles.

## Prochaines étapes

### 1. Inventaire et vérification
- [x] Inventaire des modules, versions, licences (`scripts/inventaire_modules.py`)
- [ ] Ajouter les 4 modules `maghen_*` manquants à `addons.lock.csv` (dépôt `maghen.org`)
- [ ] Tester chaque module sur une base vierge et remplir la colonne « Test »
- [ ] Inventorier le paramétrage fait en base (absent de git) : c'est le cœur d'OCNP
- [ ] Dériver OCNP19 de la version de test de `maghen.org`, sans aucun secret ni donnée sensible
      (méthode approuvée : reconstruction sur base vierge, seul le paramétrage autorisé est repris, voir
      [docs/construction-ocnp19.md](docs/construction-ocnp19.md))

### 2. Distribution reproductible
- [ ] `docker compose` public : Odoo 19 + PostgreSQL + modules au commit verrouillé
- [ ] Installation sans interface : `odoo -i <liste> --stop-after-init`, jouée en CI
- [ ] Module optionnel `ocnp_demo` : La Famille Maghen, avec ses seules données publiques
- [ ] Détection de secrets (gitleaks) en CI

### 3. Ouverture
- [x] Issues GitHub pour les quatre lots (présentation, § 15) : #1 à #4
- [ ] Guide d'installation et guides utilisateurs

## Idées proposées (à arbitrer)

- **Diagnostic « Vos besoins »** : la page écrite avant l'import Lovable (commit `b05cad0`) peut
  être réécrite en route React.
- **« OCNP en une commande »** : démo jetable avec les données publiques de LFM, pour essayer sans risque.
- **Profils d'installation** (`sportive`, `culturelle`, `solidaire`) : une page « Vos besoins »
  produirait la liste exacte des modules à installer.
- **Badge de preuve** : la CI installe chaque module chaque semaine et met à jour la matrice.
  Le site n'afficherait « fonctionne » que sur preuve datée.
- **Passeport de sortie** : procédure d'export complet des données, argument contre l'enfermement.
- **Calendrier associatif prêt à l'emploi** : AG, comptes annuels, renouvellement des cotisations.
