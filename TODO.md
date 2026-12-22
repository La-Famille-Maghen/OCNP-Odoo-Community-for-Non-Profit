# TODO — OCNP

Dernière mise à jour : 22/12/2026. Suivi des bugs et leçons : [docs/SUIVI.md](docs/SUIVI.md).

## À faire par Rostant (débloque le reste)

- [ ] Relire puis commiter et pousser le site importé de Lovable (il remplace le site en ligne).
- [ ] Après le push : vérifier `gh run watch`, puis https://ocnp.maghen.org.
- [ ] Choisir où modifier le site : ici, ou dans Lovable avec réimport (voir `web_seo/README.md`).
- [ ] Une fois le site vérifié, archiver le dépôt temporaire `…-3833afa1` (son workflow échoue).
- [ ] Valider la publication de `docs/compat.md` (liste des modules de l'instance interne).
- [ ] Valider les mentions légales du site (directeur de la publication, siège).
- [ ] Faire trancher la licence : le dépôt est en GPL-3.0, beaucoup de modules sont en AGPL-3.
- [ ] Confirmer les droits sur le code LFM avant publication.
- [ ] Refaire la bannière du README avec `contact@maghen.org` (il affiche `contact@maghen.eu`).
- [ ] Supprimer les secrets GitHub `CLOUDFLARE_*` du dépôt, devenus inutiles.

## Prochaines étapes

### 1. Inventaire et vérification
- [x] Inventaire des modules, versions, licences (`scripts/inventaire_modules.py`)
- [ ] Ajouter les 4 modules `maghen_*` manquants à `addons.lock.csv` (dépôt `maghen.org`)
- [ ] Tester chaque module sur une base vierge et remplir la colonne « Test »
- [ ] Inventorier le paramétrage fait en base (absent de git) : c'est le cœur d'OCNP

### 2. Distribution reproductible
- [ ] `docker compose` public : Odoo 19 + PostgreSQL + modules au commit verrouillé
- [ ] Installation sans interface : `odoo -i <liste> --stop-after-init`, jouée en CI
- [ ] Module `ocnp_demo` : association fictive
- [ ] Détection de secrets (gitleaks) en CI

### 3. Ouverture
- [ ] Issues GitHub pour les quatre lots (présentation, § 15)
- [ ] Guide d'installation et guides utilisateurs

## Idées proposées (à arbitrer)

- **Diagnostic « Vos besoins »** : la page écrite avant l'import Lovable (commit `b05cad0`) peut
  être réécrite en route React.
- **Image de partage** : le site n'a pas de balise `og:image`, les liens partagés n'ont pas de visuel.

- **« OCNP en une commande »** : démo jetable avec association fictive, pour essayer sans risque.
- **Profils d'installation** (`sportive`, `culturelle`, `solidaire`) : une page « Vos besoins »
  produirait la liste exacte des modules à installer.
- **Badge de preuve** : la CI installe chaque module chaque semaine et met à jour la matrice.
  Le site n'afficherait « fonctionne » que sur preuve datée.
- **Passeport de sortie** : procédure d'export complet des données, argument contre l'enfermement.
- **Calendrier associatif prêt à l'emploi** : AG, comptes annuels, renouvellement des cotisations.
