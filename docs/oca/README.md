# Correctifs à proposer à l'OCA

Préparés le 29 décembre 2026. **Un seul est envoyé** : `subscription_partner_button.patch`, le
31 décembre ([OCA/contract#1664](https://github.com/OCA/contract/pull/1664)). Les autres partiront un
à un.
L'OCA a confirmé le 31 décembre la réception de l'accord de contribution de La Famille Maghen.
L'auteur des commits signera en plus l'accord individuel, à l'invitation de l'OCA sur la première
demande.

La [politique de l'OCA sur l'IA](https://github.com/OCA/.github/blob/master/AI_POLICY.md) s'applique,
ces correctifs ayant été préparés avec l'aide d'une IA : une demande à la fois, en attendant une
réponse avant la suivante, et une ligne `Assisted-by:` dans le commit comme dans la description,
jamais de `Co-authored-by:` au nom d'une IA.

Chaque fichier s'applique à la branche `19.0` du dépôt indiqué avec `git apply`, et passe les
contrôles de style de ce dépôt. Pour les six correctifs de code : le défaut existe encore au commit
indiqué, et les tests des modules touchés ont les mêmes résultats qu'avant, plus les nouveaux (sept
tests de l'OCA échouent sur une base neuve sans pays, avec ou sans eux). Pour les traductions : les
libellés ont été chargés en français et relus.

| Fichier | Dépôt OCA et commit | Défaut | Module d'OCNP à retirer ensuite |
|---|---|---|---|
| [`sign_signed_document_name.patch`](sign_signed_document_name.patch) | `sign` 924cb20 | le document signé arrive par courriel sous le nom « data » | `sign_oca_fixes` |
| [`sign_signed_page.patch`](sign_signed_page.patch) | `sign` 924cb20 | page de remerciement illisible sur téléphone, courriel annoncé à tort | `sign_oca_fixes` |
| [`sign_french.patch`](sign_french.patch) | `sign` 924cb20 | 149 textes sans français | `sign_oca_fixes` |
| [`subscription_partner_button.patch`](subscription_partner_button.patch) | `contract` e42aebe | la fiche d'un contact ne s'ouvre pas sans droit de vente | `subscription_oca_partner_access` |
| [`subscription_french.patch`](subscription_french.patch) | `contract` e42aebe | « Ready to start » traduit « Raison » | `subscription_oca_fixes`, avec OCA/contract#1511 |
| [`financial_report_french.patch`](financial_report_french.patch) | `account-financial-reporting` 5c89598 | caractères perdus et textes sans français | `account_financial_report_fixes` |
| [`mis_builder_file_names.patch`](mis_builder_file_names.patch) | `mis-builder` ed6414a | tous les états se téléchargent sous le même nom | `mis_builder_fixes` |
| [`statement_xlsx_cells.patch`](statement_xlsx_cells.patch) | `bank-statement-import` 07eb946 | ligne de titres lue comme une opération, cellules vides lues « None » | `account_statement_import_xlsx_cells` |
| [`task_template_portal.patch`](task_template_portal.patch) | `project` 952aef7 | un bénévole à accès limité ne peut plus ouvrir sa mission | aucun : permet d'avancer le verrou |

Les trois traductions peuvent aussi être déposées sur la
[plateforme de traduction de l'OCA](https://translation.odoo-community.org), qui est la voie habituelle.
C'est la voie à prendre pour `sign_french.patch`, qui dépasse 500 lignes.

Demandes déjà ouvertes par d'autres, à suivre plutôt qu'à refaire :

- [OCA/contract#1511](https://github.com/OCA/contract/pull/1511) : facture d'abonnement sans compte
  de produit ;
- [OCA/bank-statement-import#997](https://github.com/OCA/bank-statement-import/pull/997) : montants
  des relevés XLSX multipliés par dix. Notre `statement_xlsx_cells.patch` la complète et touche la
  même fonction : la seconde arrivée devra être réajustée ;
- [OCA/sign#181](https://github.com/OCA/sign/pull/181) : taille du logo sur téléphone.

## Textes des demandes (en anglais, à coller)

### `[19.0][FIX] sign_oca: name the signed document sent to signers`

The signed document emailed to signers is attached as a file called `data` (the name of the binary
field), without extension, so most devices cannot open it. The attachment is now named after the
request, with a `.pdf` extension. A test checks the attachment names of the outgoing email.

### `[19.0][FIX] sign_oca: signed page on phones and announced email`

- The page shown after signing had no viewport meta tag and rendered as a desktop page on phones.
- It announced an email with the final document even when the company option is disabled. It now
  follows the option of the request's company, which is also the one used to send the email.
- The title was split in two translatable pieces around the document name.

### `[19.0][FIX] subscription_oca: open the contact form without sales rights`

The *Subscriptions* button on the contact form reads `subscription_ids`, which only salespeople can
read: any other internal user gets an access error when opening a contact. The button is now limited
to `sales_team.group_sale_salesman`. A test opens the form as a plain internal user.

### `[19.0][FIX] mis_builder: name downloaded reports after the report instance`

PDF and XLSX exports all get the same file name, so a balance sheet and an income statement cannot be
told apart. The report download controller now names the file after the report instance.

### `[19.0][FIX] account_statement_import_sheet_file_xlsx: title line and empty cells`

- With a header line and no line declared to skip, the title line was parsed as a transaction and the
  import failed.
- Empty cells were turned into the text `None`, which could end up as a transaction label.

Complementary to #997, which keeps numeric cells as numbers.

### `[19.0][FIX] project_task_description_template: tasks of limited portal collaborators`

A portal collaborator with limited access cannot read the project, so computing
`has_description_templates` raises an access error and their own task no longer opens. The field is
now computed with `compute_sudo`; it only exposes whether templates exist.

### Traductions

- `[19.0][FIX] account_financial_report: restore French characters and translations`
- `[19.0][IMP] sign_oca: French translation`
- `[19.0][FIX] subscription_oca: French name of the "Ready to start" stage`

## Modules entiers à proposer plus tard

`base_user_role_auditlog` et `l10n_fr_association` sont des modules nouveaux : ils suivront, avec
leurs fichiers `README.rst` et `pyproject.toml` produits par les outils de l'OCA au moment de la
proposition.
