# TODO — OCNP

Dernière mise à jour : 29/12/2026. Suivi des bugs et leçons : [docs/SUIVI.md](docs/SUIVI.md).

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
- [x] Lot C de l’audit (catalogue, bandeau mobile) : publié et vérifié en ligne le 23/12/2026.
- [ ] Valider l’exemple de texte « le bénéfice d’abord » (`docs/prive/ocnp-lot-c-textes.md`).
- [x] Lot E de l’audit (entretien du site) : publié et vérifié en ligne le 23/12/2026.
- [ ] Déclarer le site à la Search Console (Lighthouse refait après publication le 23/12/2026).
- [x] Surtitres en prune (contraste) : fait dans le lot A.
- [ ] Corriger le téléphone sur maghen.org et dans les données structurées de maghen.fr
      (le bon numéro est celui du site OCNP).
- [ ] OCA : signer l’accord de contribution individuel (ICLA), proposé par le robot de l’OCA sur la
      première demande de fusion, voir [docs/modules-oca.md](docs/modules-oca.md).
- [x] Site déplacé dans son propre dépôt, monté en sous-module dans `web_seo/`.
- [ ] Dépublier l’ancienne copie du site, encore en ligne sur `lovable.app`, depuis le compte Lovable.
- [x] `docs/compat.md` décrit les 35 modules distribués (24/12/2026).
- [ ] Valider les mentions légales du site (directeur de la publication, siège).
- [x] Licences arrêtées par partie du projet, voir [LICENSES.md](LICENSES.md) (24/12/2026).
- [ ] Avant la première version stable : faire relire la politique de licences par un juriste.
- [x] Droits sur le code LFM confirmés : La Famille Maghen les détient (24/12/2026).
- [x] Bannière du README remplacée par l’illustration du site, sans texte : les informations à jour sont
      écrites dessous, en Markdown (23/12/2026).
- [x] Secrets GitHub `CLOUDFLARE_*` supprimés du dépôt, aucune publication ne s’en servant plus (24/12/2026).

## Prochaines étapes

### 1. Inventaire et vérification
- [x] Inventaire des modules, versions, licences (`scripts/inventaire_modules.py`)
- [x] Installation des modules OCA sur base vierge : 28 sur 28, un à un puis ensemble (essai local du
      23/12/2026), colonne « Test » de [docs/compat.md](docs/compat.md) remplie
- [x] Neuf scénarios d'usage sur base vierge ([distribution/scenarios.py](distribution/scenarios.py)),
      rejoués en CI : tous aboutissent, un avec réserve (24/12/2026)
- [x] Plan comptable des associations ([distribution/modules/l10n_fr_association](distribution/modules/l10n_fr_association/README.md)),
      repris de l'instance de LFM : 52 comptes, 4 renommés, catégories « Dons » et « Cotisations » (24/12/2026)
- [ ] Faire valider ce plan par la trésorerie et un expert-comptable
- [x] Bilan et compte de résultat associatifs (`mis_builder`) et rôle « Trésorier » : copiés depuis
      l'instance de LFM, tests joués sur base neuve (24/12/2026)
- [x] Essayer à l'écran le rôle « Trésorier », l'import d'un relevé CAMT, le bilan et le compte de
      résultat (25/12/2026)
- [ ] Faire valider le bilan et le compte de résultat par un expert-comptable
- [x] Bilan et compte de résultat fournis tout préparés (année en cours et précédente), module
      `l10n_fr_association_mis_report_instance` (25/12/2026)
- [x] Import de relevés CSV et TXT essayé avec des fichiers fabriqués (25/12/2026)
- [ ] Essayer l'import avec le relevé d'une vraie banque
- [x] Import des relevés XLSX : module OCA ajouté, et lecture corrigée par
      `account_statement_import_xlsx_cells` (montants multipliés par 10 avec la virgule) (25/12/2026)
- [ ] Envoyer à l'OCA les [correctifs prêts](docs/oca/README.md), un par un et avec votre accord ;
      premier envoyé le 31/12/2026 : [OCA/contract#1664](https://github.com/OCA/contract/pull/1664)
- [x] Connecteurs de signature électronique eSignatures.com de LFM copiés : cinq modules (25/12/2026)
- [x] Signature : le jeton se saisit dans l'installation réelle (`production.services.conf`), avec la
      marche à suivre dans le guide ; essayé avec un jeton factice (27/12/2026)
- [ ] Signature : essayer avec un compte eSignatures.com
- [x] Signature libre `sign_oca` : verrou avancé à la version OCA du 26/12, écrans essayés du modèle
      au document signé, [guide](docs/guides/signature.md) (28/12/2026)
- [x] Signature libre, page sur téléphone, document envoyé et français : module
      [`sign_oca_fixes`](distribution/modules/sign_oca_fixes/readme/DESCRIPTION.md) (29/12/2026)
- [x] Correctifs de ce que corrigent les modules `*_fixes`, du relevé XLSX, du bouton « Abonnements »
      et des missions (B15), préparés et essayés sur les sources à jour de l'OCA (29/12/2026)
- [ ] Retirer chaque module de correction quand la version de l'OCA contient le correctif
- [x] Signature libre : le rôle « Secrétaire » la prépare, installations existantes reprises à la mise à
      jour (29/12/2026)
- [x] Verrou : dix-neuf autres modules OCA avancés à leurs versions du 28/12/2026
- [ ] Avancer `project_task_description_template` quand sa correction (B15 du
      [suivi](docs/SUIVI.md)) est acceptée
- [x] Journal d'audit et règles d'automatisation : module de liaison `auditlog_base_automation` repris de
      LFM, ajouté seul quand l'association installe ces règles (28/12/2026)
- [x] [Rôles](docs/roles.md) « Secrétaire », « Bénévole » et « Trésorier » : proposition validée, module
      `base_user_role_association`, compte portail pour les bénévoles essayé à l'écran (25/12/2026)
- [x] `project_hr` mis à jour : la fiche d'une mission ne s'ouvrait pas depuis un compte portail
      (25/12/2026)
- [x] Guides rejoués à l'écran avec un compte « Secrétaire », et invitation au portail essayée avec
      un serveur de courrier d'essai (26/12/2026)
- [x] Courriels rejetés au traitement : conservés et rejouables (`fetchmail_keep_failed`), essayé avec
      une relève POP sur le serveur d'essai (25/12/2026)
- [x] Modules repris de LFM mis à niveau : mise en forme conforme aux contrôles de l'OCA, CV illisible
      sans alerte, troisième signataire et contrats « démo » pour la signature (25/12/2026)
- [x] Journal des connexions, des droits et des rôles : `auditlog_security_rules` (repris de LFM) et
      `base_user_role_auditlog` (écrit ici), liste vue à l'écran (26/12/2026)
- [ ] Proposer `base_user_role_auditlog` à l'OCA, après le module de règles dont il dépend
- [x] Contrôles de style de l'OCA (`pre-commit`) passés sur les modules d'OCNP (29/12/2026) ; les
      fichiers `README.rst` se produiront au moment d'une proposition
- [x] Deux modules de messagerie de LFM copiés dans [distribution/modules](distribution/modules/), tels
      quels, leurs tests joués sur base neuve (24/12/2026)
- [x] Cinq modules de recrutement copiés de LFM : candidatures reçues par courriel et par
      l'assistance, évaluation des CV par IA désactivée par défaut (25/12/2026)
- [x] Essayer ces modules à l'écran et écrire le
      [guide des candidatures](docs/guides/candidatures.md) (25/12/2026)
- [x] Candidatures : réception et envoi des courriels essayés avec un serveur de courrier local
      (25/12/2026)
- [ ] Candidatures : essayer avec un vrai fournisseur de courrier, puis les deux étiquettes liées
      aux intermédiaires
- [x] Candidatures, confort : étiquettes et mots de candidature dans la langue de la société,
      libellé du champ de référence, adresse seule dans le champ « E-mail » (25/12/2026)
- [ ] Avant la première version stable : faire relire par un juriste l'évaluation des CV par IA
      (information des candidats, service d'IA choisi, règlement européen sur l'IA), et choisir si
      OCNP propose un service par défaut
- [x] Paramètres impossibles à enregistrer sur une base française neuve : module
      [`l10n_fr_hr_holidays_default_leave_type`](distribution/modules/l10n_fr_hr_holidays_default_leave_type/README.md)
      (24/12/2026)
- [x] `l10n_fr_association` aux conventions OCA : code et libellés en anglais avec leur français,
      fragments `readme/`, statut « Alpha » (24/12/2026)
- [x] OCA : accord d'entité de l'association envoyé, réception confirmée par l'OCA (31/12/2026)
- [ ] Au moment de le proposer à `OCA/l10n-france`, en disant que les comptes ne sont pas validés par
      un expert-comptable : mettre `website`
      sur ce dépôt, retirer `README.md` (généré par l'OCA depuis `readme/`), passer les contrôles de
      style de l'OCA et signer le CLA individuel
- [ ] Don régulier : suivre la correction OCA/contract n° 1511, puis mettre à jour le verrou et retirer
      `subscription_oca_fixes`
- [ ] Prélèvement des dons réguliers : suivre OCA/contract n° 1586 (`subscription_oca_payment`, ouverte),
      puis l'essayer sur base vierge avec un scénario
- [ ] Tester le reste : modules `maghen_*`, modules tiers gratuits, écrans
- [x] Parcours en ligne d'un visiteur (cotisation en boutique, billet payant, don) joués avec le
      paiement fictif ; don enregistré au compte des dons et au nom du donateur grâce à
      [`l10n_fr_association_website_donation`](distribution/modules/l10n_fr_association_website_donation/README.md)
      (29/12/2026)
- [x] Le donateur choisit ce qu'il soutient
      ([`website_payment_donation_designation`](distribution/modules/website_payment_donation_designation/README.md),
      30/12/2026)
- [x] Reçu fiscal annuel des dons en ligne, à l'essai et installé à la demande
      ([`l10n_fr_association_donation_tax_receipt`](distribution/modules/l10n_fr_association_donation_tax_receipt/README.md),
      30/12/2026)
- [ ] Reçu fiscal : faire établir avec un professionnel les mentions exigées et les conditions
      d'émission, avant tout usage réel ; suivre OCA/donation n° 160 (`donation_base` en 19.0), puis
      mettre à jour le verrou
- [x] Don, remboursement, cotisation et billet joués avec Stripe en mode test, écritures aux bons
      comptes (30/12/2026)
- [ ] Paiement en ligne avant l'usage réel : webhook créé depuis Odoo sur une adresse publique,
      journal dédié et frais de Stripe au rapprochement, carte demandant une authentification
- [x] Comptes des dons (754100), des cotisations (756100) et des billets (706000) retenus par la
      trésorerie de La Famille Maghen (30/12/2026), sans validation d'un expert-comptable : la
      documentation le dit
- [x] Recette des billets d'événement au compte 706000
      ([`l10n_fr_association_event`](distribution/modules/l10n_fr_association_event/README.md),
      30/12/2026)
- [ ] Chaque autre article mis en vente doit avoir son compte de produit (707000 par défaut)
- [ ] Réglages à arbitrer pour la distribution : envoi des courriels en attente toutes les 5 minutes
      (une heure d'origine), durée de conservation du choix des cookies, polices du site hébergées
      localement
- [x] Facture créée au paiement en ligne (cotisation, billet, boutique) :
      [`sale_automatic_invoice_default`](distribution/modules/sale_automatic_invoice_default/README.md)
      active le réglage d'Odoo à l'installation (29/12/2026)
- [ ] Valider [distribution/applications.txt](distribution/applications.txt) : 21 applications Odoo
      Community et 3 fonctions, installées avec les modules OCA sans erreur ; connecteurs et paiement écartés
- [ ] Inventorier le paramétrage fait en base (absent de git) : c'est le cœur d'OCNP
- [ ] Dériver OCNP19 de la version de test de `maghen.org`, sans aucun secret ni donnée sensible
      (méthode approuvée : reconstruction sur base vierge, seul le paramétrage autorisé est repris, voir
      [docs/construction-ocnp19.md](docs/construction-ocnp19.md))

### 2. Distribution reproductible
- [x] `docker compose` : Odoo 19 + PostgreSQL + modules au commit verrouillé, dans
      [distribution/](distribution/README.md) (essai local du 23/12/2026)
- [x] Installation sans interface jouée en CI : au vert le 23/12/2026 (28 modules sur 28, puis
      l’ensemble)
- [x] Module optionnel [`ocnp_demo`](distribution/modules/ocnp_demo/README.md) : La Famille Maghen avec
      ses seules données publiques, le reste inventé (23/12/2026)
- [ ] Valider le contenu et le logo de `ocnp_demo`, visibles sur les captures du site
- [x] Captures d'écran sur la page d'accueil (lot D de l'audit) : publiées et vérifiées en ligne le
      24/12/2026
- [x] Page [« Où en est chaque fonction »](https://ocnp.maghen.org/etat-des-fonctions/) publiée et
      vérifiée en ligne le 24/12/2026. Après chaque nouvelle campagne : `python scripts/preuves_site.py`
- [x] Détection de secrets (24/12/2026), à la place de gitleaks : détection et protection au push
      de GitHub sur les deux dépôts publics, contrôle en CI et
      [crochet de commit](CONTRIBUTING.md#contrôle-des-secrets-avant-commit)

### 3. Ouverture
- [x] Site : liens croisés avec les autres sites de l’association, données structurées sur
      `maghen.org`, nom du site dans l’aperçu de partage (30/12/2026)
- [x] Image de partage du dépôt GitHub : celle du site (30/12/2026)
- [x] Issues GitHub pour les quatre lots (présentation, § 15) : #1 à #4
- [x] [Guides utilisateurs](docs/guides/README.md) des neuf parcours, joués à l'écran avec le compte
      administrateur (24/12/2026), et un dixième sur le bilan et le compte de résultat (25/12/2026)
- [x] Rejouer les guides avec un compte par rôle : trésorier (banque et comptes), secrétaire, bénévole
      en compte portail (missions) et bénévole interne (26/12/2026)
- [x] Workflows GitHub : actions passées à des versions sur Node.js 24, sans avertissement, et
      `security.txt` toujours publié (26/12/2026)
- [x] [Guide d'installation d'essai](docs/guides/installation.md) (25/12/2026)
- [x] [Guide d'installation pour un usage réel](docs/guides/installation-reelle.md) : HTTPS, une seule
      base, sauvegardes chiffrées, restauration et mise à jour, essayés sur un poste (26/12/2026)
- [x] Mise à jour d'une version à la suivante, et reconstruction d'un serveur perdu (rejouée sur GitHub)
      (29/12/2026)
- [x] Vérification complète sur le poste en une commande (`distribution/verifier_installation.py`) ;
      GitHub ne la rejoue que pour les demandes de fusion et à la demande (29/12/2026)
- [x] Sauvegarde et vérification planifiées : les deux lignes `crontab` du guide jouées par `cron`
      dans un conteneur Linux (29/12/2026)
- [ ] Éprouver ce guide sur un serveur Linux en ligne : certificat d'un vrai domaine, courrier
- [x] Installation réelle : copie des sauvegardes hors du serveur et commande `verifier` avec témoin
      extérieur, essayées sur un poste (26/12/2026)

## Idées proposées (à arbitrer)

- **Diagnostic « Vos besoins »** : réalisé le 24/12/2026 sous la forme « Votre association en trois
  questions » ([`/par-ou-commencer/`](https://ocnp.maghen.org/par-ou-commencer/)), en ligne et
  vérifiée le 24/12/2026.
- **« OCNP en une commande »** : démo jetable avec les données publiques de LFM, pour essayer sans risque.
- **Profils d'installation** (`sportive`, `culturelle`, `solidaire`) : une page « Vos besoins »
  produirait la liste exacte des modules à installer.
- **Badge de preuve** : la CI installe chaque module chaque semaine et met à jour la matrice.
  Le site n'afficherait « fonctionne » que sur preuve datée.
- **Passeport de sortie** : procédure d'export complet des données, argument contre l'enfermement.
- **Calendrier associatif prêt à l'emploi** : AG, comptes annuels, renouvellement des cotisations.
