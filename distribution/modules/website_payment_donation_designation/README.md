# Affectation des dons en ligne

Sur la page de don du site, le donateur choisit ce que son don soutient : un projet, un
programme ou toute l'association.

Une affectation est un compte analytique coché « Proposé aux donateurs », à créer dans
**Facturation > Configuration > Affectations des dons**. Son nom est montré aux
donateurs. Tant que la liste est vide, la page de don ne change pas. Le plan analytique
est rempli d'office : il n'y a rien à y choisir.

Le choix du donateur est :

- gardé sur la transaction et sur le paiement, qu'on peut filtrer et regrouper par
  affectation ;
- écrit dans le courriel de confirmation et dans la notification à l'équipe ;
- posé en répartition analytique sur l'écriture du paiement : le compte analytique
  montre ce qui a été reçu, en face des dépenses qui lui sont imputées. Un remboursement
  l'en retire.

Avec `l10n_fr_association_website_donation`, la répartition suit le don jusqu'au
compte 754100.

## Limites

- Le choix n'est pas proposé pour les dons réguliers.
- L'éditeur du site n'a pas d'option pour présélectionner une affectation sur un bouton
  de don : voir [readme/CONFIGURE.md](readme/CONFIGURE.md).
