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
5. Cliquez sur le bouton **Lettrer**, en haut. La facture passe à **Payé**.

> **Cliquez bien sur la facture avant le bouton.** Le bouton est actif dès que la personne est
> connue : sans ce clic, la ligne est mise sur son compte et la facture reste à payer. Pour corriger :
> **Délettrer**, **Ok**, puis reprenez à l'étape 4.

![Écran de rapprochement : la ligne du relevé à gauche, la facture à relier en bas](img/rapprochement.webp)

## Importer le relevé de la banque

Au lieu de saisir les lignes une à une, importez le fichier de relevé de la banque, au format
**CAMT**, **CSV**, **TXT** ou **XLSX** (tableur).

### Une fois pour toutes, avec le compte administrateur

**Pour un fichier CAMT :**

1. **Facturation > Configuration > Journaux**, puis ouvrez **Banque**.
2. Onglet **Pièces comptables** : remplissez **Numéro de compte bancaire**. Il doit être celui qui
   figure dans les relevés, sinon l'import est refusé (avec un message en anglais).

**Pour un fichier CSV, TXT ou XLSX**, décrivez les colonnes du fichier de votre banque :

1. **Facturation > Configuration > Comptabilité > Statement Sheet Mappings > Nouveau** (ces écrans
   sont en anglais).
2. Pour un relevé français courant :

   | Champ | Valeur |
   |---|---|
   | Name | un nom, par exemple « Ma banque » |
   | Thousands Separator | none |
   | Decimals Separator | comma (,) |
   | Encoding | Western (Windows-1252), ou UTF-8 si les accents s'affichent mal |
   | Delimiter | semicolon (;), ou tab pour un fichier à tabulations |
   | Timestamp Format | `%d/%m/%Y` |
   | Timestamp Column | le titre de la colonne des dates, par exemple `Date` |
   | Description Column | le titre de la colonne des libellés, par exemple `Libellé` |
   | Unique transaction ID column | le titre de la colonne qui numérote les opérations, s'il y en a une |

3. Pour les montants, selon votre fichier :
   - **une colonne**, négative pour les sorties : **Amount type** « Simple value », **Amount column**
     `Montant` ;
   - **deux colonnes** « Débit » et « Crédit » : **Amount type** « Distinct Credit/debit Column »,
     **Debit amount column** `Débit`, **Credit amount column** `Crédit`, et **cochez Inverse sign of
     amount**. Sans cette case, les sorties d'argent sont comptées comme des entrées.
4. Pour que cette description soit proposée d'office : **Journaux > Banque**, onglet **Paramètres
   avancés**, champ **Default Sheet Mapping**.

Les titres de colonnes doivent être écrits exactement comme dans le fichier.

Pour un **XLSX**, les champs **Encoding** et **Delimiter** ne servent pas. Si la première ligne de la
feuille porte les titres, laissez **Header lines skip count** à 0 : la même description sert alors au
CSV et au XLSX. Seule la feuille active du classeur est lue.

### À chaque relevé

1. **Facturation > Tableau de bord**, carte **Banque**, bouton **Import (OCA)**.
2. Choisissez le fichier et, pour un CSV, un TXT ou un XLSX, sa description dans **TXT/CSV/XLSX
   mapping**.
3. **Importer et commencer le rapprochement**, puis reprenez à l'étape 4 ci-dessus pour chaque ligne.

> **Attention aux périodes qui se chevauchent.** Si le fichier CSV, TXT ou XLSX numérote les
> opérations et que cette colonne est indiquée dans **Unique transaction ID column**, les lignes déjà importées
> sont reconnues et ne sont pas ajoutées de nouveau. **Sinon elles sont doublées** : n'importez alors
> jamais deux fois la même période.

Ces imports ont été essayés avec des fichiers fabriqués pour l'occasion, pas avec le relevé d'une
vraie banque. Avec le fichier CAMT, la personne qui payait, présente dans les contacts, a été
reconnue d'après son nom.

## Ce que ce guide ne couvre pas

- Les anciens fichiers XLS : enregistrez-les en XLSX ou en CSV.

[Retour aux guides](README.md)
