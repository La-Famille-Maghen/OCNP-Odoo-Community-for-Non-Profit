# Guides d'utilisation

Pour les bénévoles et les membres du bureau qui découvrent OCNP : neuf tâches courantes d'une
association, pas à pas.

> **En préparation.** OCNP n'est pas encore publié. Ces étapes ont été jouées à l'écran le
> 24 décembre 2026, sur la base d'exemple, **avec le compte administrateur**. Les droits des autres
> rôles (trésorier, secrétaire, bénévole) n'ont pas été essayés.

Les captures montrent l'association d'exemple : la fiche publique de La Famille Maghen, avec des
personnes et des montants inventés.

## Les guides

| Je veux… | Guide | Menu |
|---|---|---|
| enregistrer une adhésion et sa cotisation | [Adhésion et cotisation](adhesion.md) | Ventes |
| enregistrer un don | [Don](don.md) | Facturation |
| suivre un don qui revient chaque mois | [Don régulier](don-regulier.md) | Abonnements |
| pointer une ligne du relevé bancaire | [Rapprochement bancaire](rapprochement-bancaire.md) | Facturation |
| organiser une assemblée ou un atelier | [Événement](evenement.md) | Événements |
| répartir des missions entre bénévoles | [Missions bénévoles](missions-benevoles.md) | Projet |
| suivre un dossier de subvention | [Subvention](subvention.md) | CRM |
| suivre les demandes reçues | [Demande d'aide](demande-aide.md) | Assistance |
| tenir un document à jour | [Document](document.md) | Connaissances |

## Avant de commencer : les réglages de départ

À faire une fois, avec le compte administrateur. Après chaque changement dans **Paramètres**, cliquez
sur **Enregistrer**.

### 1. La TVA, si votre association n'y est pas assujettie

Sur une base neuve, chaque nouvel article reçoit une TVA à 20 %.

1. **Paramètres > Facturation**, rubrique **Taxes par défaut**.
2. Videz **Taxe de vente** et **Taxe d'achat**.

Les articles déjà créés gardent leurs taxes : retirez-les sur la fiche de chacun. En cas de doute sur
votre situation, demandez à la personne qui suit vos comptes.

### 2. Les listes de prix, pour les dons réguliers

**Paramètres > Ventes** : cochez **Listes de prix**. Sans liste de prix, un abonnement ne peut pas
être enregistré.

### 3. Le droit « Basique », pour la personne qui tient les comptes

Ce droit est nécessaire pour le rapprochement bancaire. Odoo ne le donne à personne, **pas même à
l'administrateur**.

1. En bas de la page **Paramètres**, cliquez sur **Activer le mode développeur**.
2. **Paramètres > Utilisateurs & Sociétés > Groupes**, puis ouvrez le groupe **Basique**.
3. Onglet **Utilisateurs**, **Ajouter une ligne**, choisissez la personne, puis enregistrez.

### Si les paramètres refusent de s'enregistrer

Le message « Champs obligatoires manquants » peut venir du réglage **Paramètres > Employés > Type de
congé payé de la société** : choisissez **Congés payés**. OCNP le remplit à l'installation ; il reste
à le faire pour une société créée ensuite.

## Libellés encore en anglais

Quelques écrans ne sont pas traduits, par exemple « Invoice address » et « Delivery address »
(abonnements), « Browse Wiki Content » et « Security » (documents) ou « Other Info »
(rapprochement).

Les textes de ces guides sont sous licence [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt) ; les captures d'écran n'en font pas partie ([détail](../../LICENSES.md)).
