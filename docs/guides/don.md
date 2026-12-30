# Don

Un don s'enregistre comme une facture, puis son paiement.

## Préparer l'article « Don » (une seule fois)

Avec le compte administrateur, créez un article de type « Service », rangé dans la **Catégorie** « Dons » (la recette ira au compte
754100), sans taxe si votre association n'est pas assujettie à la TVA.

## Enregistrer un don

1. **Facturation > Clients > Factures**, puis **Nouveau**.
2. **Client** : choisissez la personne qui donne, ou créez-la.
3. **Ajouter une ligne** : l'article « Don », puis le montant dans **Prix**.
4. **Confirmer**.
5. **Payer**, puis **Créer un paiement**. La facture porte le bandeau **Payé**.

![Facture d'un don de 40 € marquée « Payé »](img/don-facture-payee.webp)

## Don en ligne depuis le site

Il faut d'abord un prestataire de paiement, que chaque association choisit et règle dans Odoo. Le
formulaire de don est alors à l'adresse de votre site suivie de `/donation/pay` : la personne donne
son nom, son adresse électronique, son pays et le montant, puis paie.

Vous n'avez rien à saisir : le paiement est enregistré au nom de la personne, ajoutée à vos contacts
si elle n'y était pas, et le don passe au compte 754100.

Essayé le 29 décembre 2026 avec le paiement fictif d'Odoo, **sans prestataire réel**.

### Laisser le donateur choisir ce qu'il soutient (facultatif)

Avec un compte administrateur de la facturation :

1. Ouvrez **Facturation > Configuration > Affectations des dons**, puis **Nouveau**.
2. Saisissez le nom que liront les donateurs, par exemple « Jardin partagé », et enregistrez.
3. Recommencez pour chaque projet. **Ordre pour les dons** fixe l'ordre de la liste.

La page de don demande alors « À quoi destinez-vous votre don ? », avec « Toute l'association »
par défaut. La liste des affectations montre ensuite le solde de chacune : les dons reçus, moins
les dépenses que vous y imputez. Tant qu'aucune affectation n'existe, la page ne change pas.

Essayé le 30 décembre 2026 avec le paiement fictif d'Odoo, **sans prestataire réel**. Les dons
réguliers ne sont pas concernés.

## Ce que ce guide ne couvre pas

- **Le reçu fiscal** : OCNP n'en produit pas, ni la facture ni la confirmation du don n'en sont un.
- Le choix et le réglage d'un prestataire de paiement, et l'ajout d'un bouton de don sur vos pages.

[Retour aux guides](README.md)
