# Adhésion et cotisation

La commande d'une cotisation fait de la personne un membre ; la facture garde la trace du paiement.

## Préparer l'article « Cotisation » (une seule fois)

Avec le compte administrateur :

1. **Ventes > Produits > Produits**, puis **Nouveau**.
2. Donnez un nom, par exemple « Cotisation annuelle ».
3. **Type de produit** : « Service ».
4. **Créer à la commande** : « Adhésion / Partenariat ».
5. **Niveau assigné** : choisissez le niveau de vos membres, ou créez-le (« Adhérent »).
6. Indiquez le **Prix de vente**.
7. **Catégorie** : « Cotisations ». La recette ira au compte 756100.
8. Si votre association n'est pas assujettie à la TVA, videz **Taxes de vente** et **Taxes
   d'achat**.

![Fiche de l'article « Cotisation annuelle » : service, niveau assigné, prix et catégorie](img/adhesion-article.webp)

## Enregistrer une adhésion

1. **Ventes**, puis **Nouveau**.
2. **Client** : choisissez la personne, ou créez-la.
3. **Ajouter un produit** : la cotisation.
4. **Confirmer**. La fiche de la personne porte désormais son **Niveau de partenariat**.

![Fiche d'une personne avec le niveau « Adhérent »](img/adhesion-membre.webp)

## Encaisser

1. Sur la commande, **Créer une facture**, puis **Créer brouillon**.
2. **Confirmer** la facture.
3. **Payer**, choisissez le journal « Banque », puis **Créer un paiement**. La facture porte le
   bandeau **Payé**.

![Facture de cotisation marquée « Payé »](img/adhesion-facture-payee.webp)

## Cotisation payée en ligne

Une personne peut acheter la cotisation dans la boutique du site, si l'article y est publié et qu'un
prestataire de paiement est réglé. Elle devient membre dès le paiement, et vous n'avez rien à
saisir : la facture est créée, marquée payée et envoyée par courriel, si l'envoi de courriels est
configuré.

Essayé le 29 décembre 2026 avec le paiement fictif d'Odoo, puis le 30 avec Stripe en mode test,
**sans argent réel**.

## Ce que ce guide ne couvre pas

- **Le niveau n'expire pas tout seul.** Aucune date de fin n'est gérée : au renouvellement, c'est à
  vous de retirer le niveau des personnes qui n'ont pas renouvelé.
- La publication de l'article dans la boutique et le réglage d'un prestataire de paiement.

[Retour aux guides](README.md)
