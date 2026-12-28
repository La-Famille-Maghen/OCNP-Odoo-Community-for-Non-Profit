# Don régulier

Un abonnement prépare à chaque échéance la facture d'un don. **Il ne prélève pas l'argent.**

## Avant de commencer

- [Activez les listes de prix](README.md#2-les-listes-de-prix-pour-les-dons-réguliers).
- Prévoyez un article « Don » de la catégorie « Dons », créé par l'administrateur
  ([voir Don](don.md)). Sans catégorie ni compte
  sur l'article, la facture d'un abonnement échoue.

## Créer le modèle « Don mensuel » (une seule fois)

1. **Abonnements > Configuration > Modèles d'abonnement**, puis **Nouveau**.
2. Donnez un nom, puis réglez **Facture** sur « Tous les 1 Mois ».
3. Laissez **Mode de facturation** sur « Brouillon » : chaque facture attend votre vérification.

![Modèle d'abonnement « Don mensuel » : tous les mois, facture en brouillon](img/don-regulier-modele.webp)

## Enregistrer un donateur régulier

1. **Abonnements**, puis **Nouveau**.
2. Choisissez le **Partenaire** (la personne), la **Liste de prix** et le **Modèle d'abonnement**.
3. **Ajouter une ligne** : l'article « Don » et le montant. Enregistrez.
4. **Créer une facture**, puis **Confirmer** la facture et, à la réception de l'argent, **Payer**.
5. Revenez sur l'abonnement et cliquez sur **En cours** dans la barre d'étapes. La date
   **Prochaine facture** avance d'un mois.

![Abonnement « En cours » avec la date de la prochaine facture](img/don-regulier.webp)

Pour arrêter : **Annuler l'abonnement**.

## Ce que ce guide ne couvre pas

- La facturation automatique à la date prévue : le traitement planifié, lancé à la main sur une
  base d'essai, produit bien la facture. Une échéance réelle n'a pas été attendue, et rien n'a
  été vérifié à l'écran.
- Le prélèvement bancaire automatique.

[Retour aux guides](README.md)
