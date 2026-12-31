# Préparer les modules `maghen_*` pour l'OCA

Objectif fixé le 23/12/2026 : développer les modules `maghen_*` pour les proposer à l'Odoo
Community Association (OCA). L'acceptation relève de l'OCA et n'est pas acquise.

Le développement se fait dans le dépôt de l'instance interne, pas dans celui-ci.

## Exigences

Relevées dans le [guide de contribution OCA](https://github.com/OCA/odoo-community.org/blob/master/website/Contribution/CONTRIBUTING.rst)
(document ancien, à recouper avec le gabarit du dépôt visé) et la [page CLA](https://odoo-community.org/page/cla) :

- auteur complété par « Odoo Community Association (OCA) », `website` pointant vers le dépôt OCA ;
- pas de logo ni d'identité commerciale dans le module ;
- nom fonctionnel, préfixé par le module Odoo étendu (le préfixe `maghen_` ne suit pas cette règle) ;
- version `19.0.x.y.z`, fragments `readme/` ;
- code, commentaires et chaînes en anglais, traduction française par le système de traduction ;
- tests des fonctions du module ; relecture dont au moins un membre ayant les droits d'écriture ;
- CLA individuel signé par chaque développeur : le
  [robot de l'OCA](https://www.odoo-community.org/blog/news-updates-1/oca-updates-cla-bot-252) compare
  l'adresse de l'auteur de chaque commit aux accords signés, et propose la signature sur la demande de
  fusion. Le CLA d'entité ne le remplace pas ; l'OCA a confirmé le 31/12/2026 la réception de celui de
  La Famille Maghen ;
- [politique de l'OCA sur l'IA](https://github.com/OCA/.github/blob/master/AI_POLICY.md) (juillet
  2026) : toute aide d'une IA se déclare par une ligne `Assisted-by:` dans le commit et se montre dans
  la description, jamais par `Co-authored-by:` ; la personne qui propose doit pouvoir expliquer chaque
  ligne ; les demandes s'envoient à un rythme qu'un relecteur peut suivre ; au-delà de 500 lignes, un
  accord préalable évite un examen de rigueur.

**Licence :** ces pages ne listent pas les licences acceptées. L'AGPL-3 est l'usage courant à l'OCA.
Passer vos modules de LGPL-3 à AGPL-3 réglerait aussi l'incohérence avec leurs dépendances AGPL.
OCNP retient l'AGPL-3.0 ou ultérieure pour ses modules ([LICENSES.md](../LICENSES.md)).

## Déjà généralisés

Cinq modules de recrutement, issus d'un module de LFM, sont dans
[`distribution/modules/`](../distribution/modules/) depuis le 25/12/2026 : en AGPL-3.0 ou ultérieure,
en anglais, avec leurs fragments `readme/`, leurs tests et, quand ils affichent du texte, leur
traduction française.

| Module | Dépôt pressenti (à confirmer) |
|---|---|
| `mail_gateway_no_echo` | `OCA/social` |
| `hr_recruitment_mail_reference` | `OCA/hr` |
| `hr_recruitment_mail_triage` | `OCA/hr` |
| `hr_recruitment_ai_screening` | `OCA/hr` |
| `hr_recruitment_helpdesk_mgmt` | `OCA/helpdesk` |

Cinq connecteurs de signature eSignatures.com (`sign_esignatures_com` et ses extensions `crm`, `hr`,
`hr_recruitment` et `sharepoint`), repris de LFM le 25/12/2026, remplacent l'ancien
`maghen_esignatures_light` ; dépôt pressenti : `OCA/sign`, l'accueil d'un connecteur à un service
propriétaire restant à évaluer.

Deux modules écrits pour OCNP :

| Module | Dépôt pressenti (à confirmer) |
|---|---|
| `account_statement_import_xlsx_cells` (correctif, à intégrer au module qu'il corrige) | `OCA/bank-statement-import` |
| `l10n_fr_association_mis_report_instance` | `OCA/l10n-france`, avec les modèles d'états |

## Restent à préparer

Aucun des quatre n'a de dossier `readme/` ni de fichier de traduction, et tous sont en LGPL-3.

| Module | Tests | Ce qui reste à faire | Nom et dépôt pressentis (à confirmer) |
|---|---|---|---|
| `maghen_donation_recurring` | 11 | Généraliser au-delà de l'usage LFM | `subscription_oca_…` dans `OCA/contract` |
| `maghen_sentry_feedback` | 0 | Écrire les tests | `sentry_feedback`, à côté de `sentry` |
| `maghen_hr_career_menu` | 0 | Module réduit à un menu : vérifier son intérêt pour d'autres | `OCA/hr` |
| `maghen_website_livret_accueil` | 0 | Contenu propre à LFM : **pas proposable en l'état** | plutôt dans `ocnp_demo` |

Plusieurs fichiers de ces modules citent les domaines `maghen.*` : à paramétrer ou retirer. OCNP
n’en reprend aucun tant qu’il suppose un service propre à La Famille Maghen : chaque association
configure les siens.

## Ordre proposé

1. Signer le CLA individuel, sur la première demande de fusion.
2. `maghen_donation_recurring` en premier : besoin très partagé par les associations et périmètre réduit.
3. Ouvrir une discussion avec le dépôt visé avant de développer les généralisations.
4. Les modules de recrutement, `mail_gateway_no_echo` d'abord : les autres en dépendent ou s'en
   servent. Puis `maghen_sentry_feedback`, puis la signature.
