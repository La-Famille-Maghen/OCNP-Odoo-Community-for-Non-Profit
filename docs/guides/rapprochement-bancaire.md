# Rapprochement bancaire

Relier une ligne du relevé de banque à la facture qu'elle paie.

## Avant de commencer

- La personne doit avoir [le rôle « Trésorier »](README.md#3-le-rôle--trésorier--pour-la-personne-qui-tient-les-comptes).
- Il faut une facture confirmée et pas encore payée.

## Pas à pas

1. **Facturation > Tableau de bord**.
2. Sur la carte **Banque**, cliquez sur **Transactions**.
3. **Créer** : saisissez le **Libellé**, le **Partenaire** et le **Montant** de la ligne du relevé,
   puis **Sauvegarder**.
4. Cliquez sur la ligne, ouvrez l'onglet **Lettrer** et cliquez sur la facture correspondante.
5. **Valider**. La facture passe à **Payé**.

![Écran de rapprochement : la ligne du relevé à gauche, la facture à relier en bas](img/rapprochement.webp)

## Importer le relevé de la banque

Au lieu de saisir les lignes une à une, vous pouvez importer un fichier de relevé au format CAMT.

Une fois pour toutes, avec le compte administrateur :

1. **Facturation > Configuration > Journaux**, puis ouvrez **Banque**.
2. Onglet **Pièces comptables** : remplissez **Numéro de compte bancaire**. Il doit être celui qui
   figure dans les relevés, sinon l'import est refusé (avec un message en anglais).

Puis, à chaque relevé :

1. **Facturation > Tableau de bord**, carte **Banque**, bouton **Import (OCA)**.
2. Choisissez le fichier, puis **Importer et commencer le rapprochement**.
3. Reprenez à l'étape 4 ci-dessus pour chaque ligne.

Cet import a été essayé avec un fichier fabriqué pour l'occasion, pas avec le relevé d'une vraie
banque. La personne qui payait, présente dans les contacts, a été reconnue d'après son nom.

## Ce que ce guide ne couvre pas

- Les autres formats de fichier (TXT, CSV, XLSX) : non essayés.

[Retour aux guides](README.md)
