# Rôles : Secrétaire, Bénévole, Trésorier

Pour la personne qui gère les comptes d'accès d'une association. Un bénévole ou un secrétaire n'a pas
besoin du compte administrateur : on lui crée son compte et on lui donne un **rôle**, qui regroupe ses
droits.

> **En préparation.** OCNP n'est pas encore publié. Ces rôles viennent du module
> [`base_user_role_association`](../distribution/modules/base_user_role_association/), essayé le
> 25 et le 26 décembre 2026 ([ce qui a été essayé](#ce-qui-a-été-essayé)).

## Les trois rôles

| Rôle | Pour | N'ouvre pas |
|---|---|---|
| **Secrétaire** | tenir le registre, les adhésions et les cotisations, les missions, les événements, les demandes, les documents, les envois de courriels, les documents à faire signer | la banque, le recrutement |
| **Bénévole** | suivre des missions, pointer les arrivées à un événement, lire les documents | les ventes, la comptabilité, l'assistance |
| **Trésorier** | la banque (saisie, import, rapprochement) et la comptabilité complète | |

Le détail des droits :

| Application | Secrétaire | Bénévole |
|---|---|---|
| Contacts | Création | lecture |
| Ventes (adhésions) | Utilisateur : tous les documents | |
| Comptabilité | Facturation | |
| Projet | Utilisateur | Utilisateur |
| Événements | Utilisateur | Bureau d'inscription |
| Assistance | Utilisateur | |
| Connaissances et pages | Utilisateur de connaissances, Contributeur | Utilisateur de connaissances |
| E-mail Marketing | Utilisateur | |
| Signature | Administrateur | |

« Signature / Administrateur » est le seul droit qui permette de préparer un document à faire signer ;
il permet aussi de supprimer des demandes et leur journal ([guide](guides/signature.md)).

La création des articles, des listes de prix et des tableaux de missions reste à l'administrateur. Le
secrétaire peut en revanche créer les niveaux de membre et les modèles d'abonnement, et **modifier
ceux qui existent**.

Odoo laisse par défaut tout utilisateur de **Projet** lire **tous les bons de vente**, donc les
adhésions et leurs montants, même sans le menu Ventes. OCNP retire cette lecture au rôle « Bénévole » ;
elle revient dès qu'un autre droit ouvre les ventes (rôle « Secrétaire » ou « Trésorier », par
exemple). Si vous créez vos propres rôles avec **Projet**, ce droit d'Odoo s'y applique.

## Quel compte pour un bénévole ?

**Tout compte interne peut lire l'ensemble des contacts**, donc les adresses et les numéros des
donateurs et des adhérents, quel que soit son rôle.

- **Pour la plupart des bénévoles : un compte portail, sans rôle.** La personne voit les missions que
  vous lui confiez, pas le fichier des contacts. Voir
  [Confier une mission à un bénévole sans compte interne](guides/missions-benevoles.md#confier-une-mission-à-un-bénévole-sans-compte-interne).
- **Le rôle « Bénévole »** est pour les personnes de confiance qui peuvent voir ce fichier.

## Donner un rôle

1. **Paramètres > Utilisateurs & Sociétés > Utilisateurs**, puis ouvrez la fiche de la personne ou
   créez-la.
2. Onglet **User Roles** (non traduit) **> Ajouter une ligne** : choisissez le rôle.
3. Enregistrez (l'icône en forme de nuage, en haut).

Plusieurs rôles s'ajoutent : une personne à la fois secrétaire et trésorière reçoit les deux.

## À savoir avant

- **Dès qu'une personne a un rôle, ses droits viennent de ses seuls rôles.** Ce que vous cochez dans
  l'onglet **Droits d'accès** est remplacé ; Odoo l'annonce en anglais (« The access rights of this
  user are managed by roles »).
- **Retirer le dernier rôle d'une personne lui retire tous ses droits**, même l'accès ordinaire. Pour
  quelqu'un qui part, archivez son compte ; pour lui rendre un accès, redonnez-lui un rôle.
- Une date **Jusqu'au** dépassée retire aussi les droits du rôle (contrôle toutes les trois heures).
- **Ne donnez pas de rôle au compte administrateur.** S'il tient aussi les comptes, passez par
  **Droits d'accès > Comptabilité > Trésorerie : Trésorier**.
- **Ne donnez pas de rôle à un compte portail** : il deviendrait un compte interne et lirait tous les
  contacts.

## Ajuster les rôles

**Paramètres > Utilisateurs & Sociétés > User Roles** : chaque rôle est une fiche, que vous pouvez
modifier, ou dont vous pouvez créer d'autres (président, responsable de projet…). Vos changements
sont conservés quand le module est mis à jour.

## Savoir qui a fait quoi

OCNP garde une trace :

- des connexions réussies, des changements de mot de passe et de la double authentification, sans
  jamais aucune valeur secrète ;
- des comptes, groupes et droits d'accès créés, modifiés ou supprimés ;
- des rôles donnés, retirés ou modifiés, avec leurs dates, depuis la fiche du compte comme depuis
  celle du rôle.

Seul l'administrateur la consulte, dans **Paramètres > Technique > Audit > Logs**. Le menu
**Technique** apparaît après **Paramètres > Paramètres généraux > Activer le mode développeur**, tout
en bas de la page.

Les connexions refusées n'y sont pas, et un rôle arrivé à sa date **Jusqu'au** n'y ajoute pas de
ligne (la date est tracée quand on la saisit). Les entrées sont purgées après 180 jours.

Ce journal contient des données personnelles : prévenez les personnes qui ont un compte, et
mentionnez-le dans le registre des traitements de l'association.

## Ce qui a été essayé

| Compte | Essai |
|---|---|
| Secrétaire | adhésion, don, don régulier, événement, mission, subvention, demande d'aide et document aboutissent **à l'écran** (26 décembre 2026), après préparation par l'administrateur ; le relevé bancaire est refusé (vérifié depuis le code). Document à faire signer (29 décembre 2026) : modèles et placement des champs ouverts à l'écran ; modèle préparé et envoyé avec ce compte depuis le code |
| Bénévole (compte interne) | à l'écran (26 décembre 2026) : mission ouverte et passée à « Terminée », arrivées pointées à un événement (billet payant compris), document lu, fiches de contact consultées sans pouvoir en créer, aucun bon de vente visible |
| Bénévole (compte portail) | à l'écran : voit ses seules missions, les ouvre et les fait avancer ; ne peut pas en créer |
| Trésorier | la banque et les états [à l'écran](guides/README.md) ; l'attribution par le rôle est couverte par les tests du module |
| Journal (26 décembre 2026) | à l'écran : la liste des connexions et des changements ; rôle donné, daté puis retiré depuis sa fiche : **vérifié depuis le code** |

---

Texte sous licence [CC BY-SA 4.0](../LICENSES/CC-BY-SA-4.0.txt) ([détail](../LICENSES.md)).
