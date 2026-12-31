# France - Reçus fiscaux des dons en ligne

Établit, pour chaque donateur, le reçu annuel des dons faits sur le site et pour
lesquels un reçu a été demandé.

> **Essai seulement.** La mise en page du reçu porte la mention « Spécimen » : elle
> n'est validée par aucun professionnel et n'a aucune valeur fiscale. Seul un organisme
> qui en a le droit peut émettre des reçus : vérifiez-le avant d'installer ce module.

## Installation

Ce module n'est **pas installé d'office**. L'association qui le veut ouvre
**Applications**, retire le filtre « Applications », cherche « Tax Receipts » et l'active. Il
installe avec lui `donation_base`, de l'OCA, pris d'une
[migration non encore relue](https://github.com/OCA/donation/pull/160).

## Fonctionnement

- Sur la page de don, une case « Je souhaite recevoir un reçu fiscal annuel » fait
  apparaître l'adresse postale, alors obligatoire. Sans elle, aucune adresse n'est
  demandée.
- L'adresse saisie est portée sur la fiche du donateur seulement si celle-ci n'en avait
  aucune.
- **Facturation > Clients > Créer les reçus annuels** fait un reçu par donateur et par
  période, remboursements déduits. **Reçus fiscaux des dons** les liste, les imprime et
  les envoie.
- Un donateur dont l'option de reçu est « Aucun » n'en reçoit pas.

## Limites

- Seuls les dons faits sur le site sont comptés : ni les dons facturés à la main, ni les
  dons réguliers.
- Pour un donateur qui demande son reçu après coup, cochez « Reçu fiscal demandé » sur
  la transaction de paiement et complétez son adresse.
- Un remboursement fait après l'émission ne modifie pas le reçu déjà établi.
- Il manque au reçu des mentions exigées en France, à établir avec un professionnel.
- Le formulaire accepte toute adresse électronique : un don peut être enregistré au nom
  du contact qui possède l'adresse saisie.
