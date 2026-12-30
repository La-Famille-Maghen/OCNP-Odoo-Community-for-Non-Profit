# France - Dons en ligne des associations

Sans ce module, Odoo enregistre un don fait avec le formulaire de don du site sur le
compte des clients, au nom du visiteur public : la recette n'apparaît pas et le donateur
n'est pas dans les contacts.

Avec ce module, le don :

- passe sur le compte de produit de la catégorie d'articles « Dons » (754100 « Dons
  manuels »), par une écriture d'opérations diverses qui solde le compte des clients ;
- est enregistré au nom du donateur. Un visiteur non connecté est rattaché au seul
  contact portant la même adresse électronique ; à défaut, un contact est créé ;
- garde l'affectation analytique que porte le paiement (projet, fonds).

Le remboursement d'un don passe en sens inverse.

Il s'installe tout seul avec le plan comptable des associations et les paiements du
site. Pour un autre compte, changez le compte de produit de la catégorie « Dons ».

## Limites

- Ce module n'émet aucun reçu fiscal. Un autre, à l'essai, s'ajoute à la demande :
  [reçus fiscaux des dons en ligne](../l10n_fr_association_donation_tax_receipt/README.md).
- Quand le journal de paiement n'a pas de compte d'attente, le paiement n'a pas
  d'écriture. Le compte se choisit alors au rapprochement bancaire.
- Le formulaire accepte toute adresse : un don peut être rattaché au contact à qui
  appartient l'adresse saisie par le visiteur.
