# Base OCNP vierge

Pour installer, à partir du code seul, les modules OCA retenus par OCNP sur une base Odoo 19 neuve.

> **En préparation.** Ce n'est ni une version publiée d'OCNP ni une installation de production :
> mots de passe par défaut, pas de sauvegarde, pas de chiffrement. Elle sert à tester et à essayer
> sur votre propre machine.

## Ce qui est installé

- Odoo Community 19.0, image officielle figée par son empreinte ([`Dockerfile`](Dockerfile)) ;
- les modules OCA de [`modules.lock.csv`](modules.lock.csv), chacun à un commit précis ;
- les applications d'Odoo Community de [`applications.txt`](applications.txt) (comptabilité, site web,
  événements, adhésions, ressources humaines…), dans la base qui réunit tout ;
- les modules Odoo dont les uns et les autres dépendent ;
- les [dons en ligne](modules/l10n_fr_association_website_donation/README.md), enregistrés au
  compte des dons et au nom du donateur ;
- le [choix de ce que soutient un don en ligne](modules/website_payment_donation_designation/README.md) :
  un projet, un programme ou toute l'association ;
- la [facture créée au paiement en ligne](modules/sale_automatic_invoice_default/README.md), réglage
  d'Odoo activé à l'installation ;
- la [recette des billets d'événement](modules/l10n_fr_association_event/README.md) au compte des
  prestations de services (**non validé par un expert-comptable**) ;
- le [plan comptable des associations](modules/l10n_fr_association/README.md), ajouté au plan
  français (**non validé par un expert-comptable**) ;
- le [type de congé payé par défaut](modules/l10n_fr_hr_holidays_default_leave_type/README.md), sans
  lequel aucun réglage ne s'enregistre sur une base française neuve ;
- les rôles [« Secrétaire », « Bénévole » et « Trésorier »](../docs/roles.md), ce dernier avec ses
  [droits de trésorerie](modules/account_group_treasurer/) ;
- la [fiche d'un contact ouverte à tous les comptes internes](modules/subscription_oca_partner_access/readme/DESCRIPTION.md),
  que le bouton des abonnements bloquait à qui n'a pas de droit de vente ;
- les modèles de
  [bilan et de compte de résultat associatifs](modules/l10n_fr_association_mis_report/) (**non validés
  par un expert-comptable**), [tout préparés](modules/l10n_fr_association_mis_report_instance/readme/DESCRIPTION.md)
  pour l'année en cours et la précédente ;
- la [lecture des relevés XLSX corrigée](modules/account_statement_import_xlsx_cells/readme/DESCRIPTION.md) ;
- des correctifs provisoires de modules de l'OCA, ajoutés d'office avec eux :
  [signature](modules/sign_oca_fixes/readme/DESCRIPTION.md) (page du téléphone, document envoyé,
  français), [abonnements](modules/subscription_oca_fixes/readme/DESCRIPTION.md) (don régulier sans
  compte de produit), [rapports comptables](modules/account_financial_report_fixes/readme/DESCRIPTION.md)
  (libellés français) et [bilan](modules/mis_builder_fixes/readme/DESCRIPTION.md) (nom des fichiers) ;
- la [signature électronique par eSignatures.com](modules/sign_esignatures_com/readme/DESCRIPTION.md),
  service payant à [brancher](../docs/guides/installation-reelle.md#9-brancher-la-signature-électronique-facultatif),
  en plus de la signature libre `sign_oca` ;
- un [journal des connexions et des changements de droits](modules/auditlog_security_rules/readme/DESCRIPTION.md),
  [rôles compris](modules/base_user_role_auditlog/readme/DESCRIPTION.md), purgé après 180 jours. Si
  l'association installe les règles d'automatisation d'Odoo, un
  [correctif](modules/auditlog_base_automation/readme/DESCRIPTION.md) s'ajoute seul pour que le journal
  continue d'écrire ;
- trois modules de messagerie écrits par La Famille Maghen, dont la
  [conservation des courriels que le traitement rejette](modules/fetchmail_keep_failed/readme/DESCRIPTION.md) ;
- cinq modules de recrutement : une [référence sur chaque offre](modules/hr_recruitment_mail_reference/readme/DESCRIPTION.md),
  le [tri des candidatures reçues par courriel](modules/hr_recruitment_mail_triage/readme/DESCRIPTION.md),
  le [relais depuis l'assistance](modules/hr_recruitment_helpdesk_mgmt/readme/DESCRIPTION.md), l'[arrêt
  des copies en écho](modules/mail_gateway_no_echo/readme/DESCRIPTION.md) et une
  [évaluation des CV par IA](modules/hr_recruitment_ai_screening/readme/DESCRIPTION.md), **désactivée
  par défaut** ;
- sur demande, l'association d'exemple [`ocnp_demo`](modules/ocnp_demo/README.md) (dossier
  [`modules/`](modules/), où vivent les modules propres à OCNP).

Deux modules sont téléchargés **sans être installés** ; l'association les ajoute depuis
**Applications** si elle les veut : les
[reçus fiscaux des dons en ligne](modules/l10n_fr_association_donation_tax_receipt/README.md)
(**à l'essai** : un spécimen sans valeur fiscale) et `donation_base`, de l'OCA, dont ils dépendent.

La base qui réunit tout est réglée sur la **France** : euros, plan comptable français complété pour
les associations.
`--pays` permet d'en choisir un autre (code à deux lettres).

La [matrice des modules](../docs/compat.md) donne la liste complète, avec les versions et les licences.
Les modules `maghen_*` de La Famille Maghen et les modules tiers gratuits n'en font pas partie pour
l'instant.

## Essayer

Pour simplement découvrir OCNP, suivez le [guide d'installation d'essai](../docs/guides/installation.md) :
[`installer_essai.py`](installer_essai.py) crée la base sans jouer les tests, et n'efface jamais une
base existante sans qu'on le lui demande. Ce qui suit sert à **tester** les modules.

Pour un usage réel (HTTPS, sauvegardes chiffrées, mises à jour), [`exploiter.py`](exploiter.py) pilote
[`compose.production.yaml`](compose.production.yaml) : voir le
[guide d'installation réelle](../docs/guides/installation-reelle.md).
[`essayer_exploitation.py`](essayer_exploitation.py) rejoue ce guide de l'installation à la mise à
jour, sur `localhost`, avec des réglages jetables et dans un projet Docker à part.

Il faut Docker avec Compose, Git et Python 3.

Avant de proposer un changement de la distribution, tout vérifier sur son poste, sans toucher à sa
base d'essai :

```sh
python distribution/verifier_installation.py         # tout ; « base » ou « reel » pour une partie
```

GitHub joue la même vérification pour les demandes de fusion et à la demande, pas à chaque envoi sur
la branche principale.

Pour tester seulement les installations :

```sh
python distribution/recuperer_modules.py      # télécharge les modules dans distribution/addons/
python distribution/tester_installation.py    # un module à la fois, puis tous ensemble
```

Pour découvrir OCNP avec une base qui n'est pas vide, ajoutez `--demo` à la seconde commande.

Le test laisse une base `ocnp_complet`, en français, avec tous les modules. **Le relancer efface
cette base sans prévenir**, avec tout ce qui y a été saisi. Pour l'ouvrir :

```sh
docker compose -f distribution/compose.yaml up -d
```

Si le serveur tournait déjà pendant l'essai, redémarrez-le, sans quoi des tâches planifiées peuvent
échouer : `docker compose -f distribution/compose.yaml restart odoo`.

Puis <http://localhost:8169/web?db=ocnp_complet>. Le premier compte d'une base neuve est
`admin` / `admin` : changez ce mot de passe si d'autres personnes accèdent à votre machine.
Le port n'est ouvert qu'à la machine elle-même ; `OCNP_PORT` permet d'en choisir un autre.

Pour tout effacer, bases comprises :

```sh
docker compose -f distribution/compose.yaml down -v
```

## Ce que le test prouve

Un module « installé » est un module qu'Odoo charge sur une base vierge sans erreur. Cela ne prouve
pas que ses écrans et ses traitements fonctionnent. La [matrice des modules](../docs/compat.md)
reprend le résultat de chaque installation.

Des **scénarios d'usage** ([`scenarios.py`](scenarios.py)) sont ensuite joués sur la base qui réunit
tout, avec le compte administrateur, puis annulés : adhésion, don, don régulier, relevé bancaire,
événement, mission bénévole (dont son ouverture depuis un compte portail), subvention, demande d'aide
et document. Ils prouvent qu'un enchaînement
aboutit depuis le code, **pas** que les écrans sont commodes ni que les droits de chaque rôle sont
justes.

Au 25/12/2026, tous aboutissent, un seul avec une réserve : pour le relevé bancaire, il faut d'abord
donner à l'administrateur le rôle « Trésorier ».

Sur GitHub, les **tests de tous les modules du dossier [`modules/`](modules/)** sont enfin joués sur
une autre base neuve.

Des [guides pas à pas](../docs/guides/README.md) reprennent ces mêmes enchaînements à l'écran.

Les dons et les cotisations vont sur les comptes 754100 et 756100 dès que l'article est rangé dans
les catégories « Dons » ou « Cotisations ». Sans cela, ou sans compte sur l'article, un don régulier
échoue (défaut de `subscription_oca`, correction proposée chez l'OCA : contract n° 1511).

Les commits du verrou se reprennent depuis un dépôt Odoo avec
`python scripts/inventaire_modules.py --verrou CHEMIN` : cette reprise remplace **tous** les commits,
y compris ceux qui ont été avancés ici. Après un essai,
`python scripts/inventaire_modules.py` régénère la matrice.

Un commit verrouillé ne reçoit aucun correctif. `python scripts/veille_verrou.py` liste les modules
dont le code a changé chez l'OCA depuis leur verrouillage, sans rien télécharger ni modifier.
