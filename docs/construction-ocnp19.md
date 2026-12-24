# Construire OCNP19 : procédure

> **Projet de procédure (décembre 2026).** La liste blanche ci-dessous reste à valider. Les étapes 1,
> 2 et 4 sont outillées dans [`distribution/`](../distribution/README.md) ; le paramétrage (étape 3)
> reste à faire.

## Principe

OCNP19 est **reconstruit sur une base vierge**. La version de test de l'instance interne de
La Famille Maghen (LFM) sert de **référence à consulter**. Seul ce qui est explicitement autorisé
en sort : ce qui ne figure pas dans la liste blanche est exclu.

On ne copie pas la base pour la nettoyer ensuite, et on ne reprend pas l'historique git interne.
Une donnée oubliée lors d'un nettoyage serait publiée.

## Étapes

1. **Sources verrouillées** : Odoo Community 19.0 et la liste des modules, chacun à un commit précis
   (liste actuelle : [compat.md](compat.md)).
2. **Base vierge** : installation sans interface, à partir du code seul.
3. **Paramétrage autorisé** : chaque élément est réécrit ou exporté sous forme de fichiers de données
   dans un module versionné, puis relu.
4. **Association d'exemple** (facultative) : module `ocnp_demo`.
5. **Contrôles** automatiques, puis **revue humaine** avant toute publication.

## Liste blanche

| Autorisé | Interdit |
|---|---|
| Liste des modules, versions et dépendances | Base de données, sauvegardes, fichiers joints (*filestore*) |
| Étapes, catégories, étiquettes, libellés et menus génériques | Contacts, membres, donateurs, bénévoles, candidats |
| Modèles de produits (« Don », « Cotisation »), sans montant réel | Commandes, paiements, écritures comptables, montants réels |
| Rôles et droits d'accès | Comptes utilisateurs, mots de passe, jetons, clés |
| Modèles d'e-mails et de documents sans adresse ni signature personnelle | Serveurs de messagerie, prestataires de paiement, webhooks, intégrations |
| Thème graphique, après vérification des droits | Paramètres système non listés un par un |
| | Historique des messages, journaux, historique git interne |

Tout ajout à la colonne « Autorisé » est décidé par LFM avant d'être repris.

## Association d'exemple : `ocnp_demo`

L'exemple est **La Famille Maghen elle-même**, limitée à ses données **déjà publiques** :
nom, RNA, SIREN, coordonnées officielles, logo et présentation de ses activités.

Membres, donateurs, bénévoles, opérations et montants sont **inventés et signalés comme tels**.

Le module est **optionnel** : sans lui, une association installe OCNP sans le nom, le logo ni les
coordonnées de LFM. Le nom et le logo de LFM restent les siens et ne doivent pas être réutilisés
pour présenter une autre structure.

## Contrôles avant publication

- recherche de secrets dans les fichiers **et** dans l'historique git (par exemple avec gitleaks) ;
- recherche d'adresses e-mail, de numéros de téléphone et d'IBAN, chaque occurrence devant être justifiée ;
- installation complète sur une base vierge ;
- vérification des licences (voir [LICENSES.md](../LICENSES.md) et [compat.md](compat.md)) ;
- relecture par une personne avant diffusion.

Ces contrôles automatiques ne remplacent pas la liste blanche : ils la complètent.
