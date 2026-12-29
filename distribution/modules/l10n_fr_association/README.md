# France - Plan comptable des associations

Complète le plan comptable français d'Odoo pour une association (règlement ANC n°
2018-06) :

- 52 comptes propres au secteur non lucratif et 4 comptes existants renommés
  ([liste](data/template/account.account-fr.csv)) ;
- deux catégories d'articles :

| Catégorie   | Compte de produit                        |
| ----------- | ---------------------------------------- |
| Dons        | 754100 « Dons manuels »                  |
| Cotisations | 756100 « Cotisations sans contrepartie » |

Les libellés des comptes sont en français, avec l'anglais comme langue d'origine. Les
noms des deux catégories restent en français : Odoo ne les traduit pas. Les fragments de
[`readme/`](readme/) sont la version anglaise de cette page, au format attendu par
l'OCA.

Il complète aussi les sociétés dont le plan français était déjà chargé. Un compte déjà
présent au même numéro est conservé, et un compte de produit choisi sur une catégorie
n'est pas remplacé.

La liste est celle qu'utilise La Famille Maghen. **Elle n'a pas été validée par un
expert-comptable** et ne vaut pas avis comptable : le choix des comptes reste à la
trésorerie de chaque association, notamment pour la classe 8 (bénévolat, dons en
nature), tenue en « autres charges » et « autres produits », et pour les cotisations
avec contrepartie (756200).

Le bilan et le compte de résultat associatifs ne sont pas fournis.

Licence AGPL-3.
