# Guides d'utilisation

Pour les bénévoles et les membres du bureau qui découvrent OCNP : douze tâches courantes d'une
association, pas à pas.

> **En préparation.** OCNP n'est pas encore publié. Ces étapes ont été jouées à l'écran du 24 au
> 26 décembre 2026, sur la base d'exemple :
>
> - avec un compte qui n'a que le rôle « Secrétaire » : adhésion, don, don régulier, événement,
>   missions, subvention, demande d'aide et document, une fois les réglages de départ faits ;
> - avec un compte qui n'a que le rôle « Trésorier » : rapprochement bancaire, import d'un relevé,
>   bilan et compte de résultat ;
> - les candidatures, avec le compte administrateur ;
> - la signature d'un document, avec l'administrateur et un compte portail (28 décembre 2026, sur une
>   base sans l'exemple).
>
> Les parties « une seule fois » (articles, tableau de missions) demandent l'administrateur. Pour un
> « Bénévole » en compte interne, les guides n'ont pas été rejoués
> ([ce qui a été essayé](../roles.md#ce-qui-a-été-essayé)).

Les captures montrent l'association d'exemple : la fiche publique de La Famille Maghen, avec des
personnes et des montants inventés.

Pas encore installé ? [Essayer OCNP sur votre ordinateur](installation.md). Pour l'héberger pour de bon :
[installation pour un usage réel](installation-reelle.md).

## Les guides

| Je veux… | Guide | Menu |
|---|---|---|
| enregistrer une adhésion et sa cotisation | [Adhésion et cotisation](adhesion.md) | Ventes |
| enregistrer un don | [Don](don.md) | Facturation |
| suivre un don qui revient chaque mois | [Don régulier](don-regulier.md) | Abonnements |
| pointer une ligne du relevé bancaire | [Rapprochement bancaire](rapprochement-bancaire.md) | Facturation |
| sortir le bilan et le compte de résultat | [Bilan et compte de résultat](bilan-compte-de-resultat.md) | Facturation |
| organiser une assemblée ou un atelier | [Événement](evenement.md) | Événements |
| répartir des missions entre bénévoles | [Missions bénévoles](missions-benevoles.md) | Projet |
| suivre un dossier de subvention | [Subvention](subvention.md) | CRM |
| suivre les demandes reçues | [Demande d'aide](demande-aide.md) | Assistance |
| tenir un document à jour | [Document](document.md) | Connaissances |
| recevoir et trier des candidatures | [Candidatures](candidatures.md) | Recrutement |
| faire signer un document | [Signature](signature.md) | Signature |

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

### 3. Le rôle « Trésorier », pour la personne qui tient les comptes

Ce rôle ouvre la banque (saisie, import et rapprochement des relevés) et la comptabilité complète.
Personne ne le reçoit d'office, **pas même l'administrateur**.

1. **Paramètres > Utilisateurs & Sociétés > Utilisateurs**, puis ouvrez la fiche de la personne.
2. Onglet **User Roles** (non traduit) **> Ajouter une ligne** : choisissez **Trésorier**. Pour le
   compte administrateur, prenez plutôt l'onglet **Droits d'accès**, rubrique **Comptabilité**, ligne
   **Trésorerie** : **Trésorier**.
3. Enregistrez (l'icône en forme de nuage, en haut).

Les autres personnes reçoivent de la même façon le rôle « Secrétaire » ou « Bénévole ». Avant de
donner un rôle, lisez [Rôles](../roles.md) : il remplace les droits cochés à la main.

### Si les paramètres refusent de s'enregistrer

Le message « Champs obligatoires manquants » peut venir du réglage **Paramètres > Employés > Type de
congé payé de la société** : choisissez **Congés payés**. OCNP le remplit à l'installation ; il reste
à le faire pour une société créée ensuite.

## Libellés encore en anglais

Quelques écrans ne sont pas traduits, par exemple la description des colonnes d'un relevé
(« Statement Sheet Mappings »), « Invoice address » et « Delivery address »
(abonnements), « Browse Wiki Content » et « Security » (documents), « Other Info »
(rapprochement), « Default » (colonne d'un état que vous préparez vous-même), « User Roles »
(rôles d'une personne), « No » (droits d'accès, pour « aucun ») ou « Signature Requests »
(signature, côté signataire). Certains messages d'erreur s'affichent aussi en anglais, par
exemple à l'import d'un relevé.

---

Les textes de ces guides sont sous licence [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt) ; les captures d'écran n'en font pas partie ([détail](../../LICENSES.md)).
