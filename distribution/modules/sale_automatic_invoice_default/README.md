# Ventes - Facture créée au paiement en ligne

Odoo sait créer la facture d'une commande en ligne dès son paiement, mais le réglage est
désactivé sur une base neuve : chaque commande payée attend alors d'être facturée à la
main.

L'installation de ce module active le réglage. La facture est créée, marquée payée et
envoyée par courriel à la personne qui a payé, si l'envoi de courriels est configuré.

Le réglage reste le vôtre : pour le désactiver, décochez **Facture automatique** dans
**Site Web > Configuration > Paramètres**, rubrique **eCommerce**. Une mise à jour ne le
réactive pas.

Il corrige aussi un blocage d'Odoo : quand une personne de l'équipe, connectée avec son
compte, paie en ligne et que le compte bancaire de l'association n'est pas marqué comme
fiable, Odoo refuse de valider la facture et le paiement s'arrête sur une erreur. La
facture est alors validée sans ce compte, qui n'est pas marqué fiable pour autant.

Il concerne les commandes payées en ligne (cotisation, billet, boutique). Un don fait
avec le formulaire de don n'est pas une commande : il ne produit pas de facture.
