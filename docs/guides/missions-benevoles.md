# Missions bénévoles

Un tableau où chaque mission avance de « À pourvoir » à « Terminée ».

## Préparer le tableau (une seule fois)

Avec le compte administrateur :

1. **Projet**, puis **Nouveau**.
2. Donnez un **Nom** (« Missions bénévoles »), puis **Créer un projet**.
3. Dans la case **Étape…**, tapez « À pourvoir » puis Entrée, « Pourvue » puis Entrée,
   « Terminée » puis Entrée.

## Ajouter et suivre une mission

1. **Nouveau**, tapez le titre de la mission, puis Entrée.
2. Ouvrez la carte et choisissez la personne dans **Assignés**. Seules les personnes qui ont un
   compte interne sont proposées ; pour les autres bénévoles, voir
   [plus bas](#confier-une-mission-à-un-bénévole-sans-compte-interne).
3. Cliquez sur l'étape **Pourvue**, puis plus tard sur **Terminée**.

![Tableau des missions en trois colonnes : À pourvoir, Pourvue, Terminée](img/missions.webp)

Chaque mission a aussi un **état**. Quand vous le passez de « En cours » à « Terminé », la carte
**disparaît du tableau** : rien n'est effacé, le filtre « Ouvert » la masque. Retirez ce filtre pour
la revoir.

## Confier une mission à un bénévole sans compte interne

Un compte interne permet de lire **tous les contacts**, donateurs et adhérents compris. Pour la
plupart des bénévoles, préférez un compte **portail** : la personne voit les missions que vous lui
confiez, pas le fichier des contacts. Aucun [rôle](../roles.md) n'est à lui donner.

Ces étapes se font avec le compte administrateur. Renseignez d'abord une adresse e-mail sur la fiche
contact de ce compte : sans elle, Odoo refuse d'ajouter un abonné.

1. **Créer son accès** : **Contacts**, ouvrez la fiche de la personne (avec son adresse e-mail), roue
   dentée **Actions > Donner accès au portail**, puis **Donner l'accès**.
2. **Son mot de passe** :
   - avec un serveur de courrier, Odoo lui envoie une invitation : la personne clique sur **Activer
     le compte**, choisit son mot de passe, clique sur **S'inscrire** et arrive sur **Mon compte**.
     Essayé avec un serveur de courrier d'essai sur la même machine, pas avec un fournisseur ;
   - sans serveur de courrier : **Paramètres > Utilisateurs & Sociétés > Utilisateurs**, retirez le
     filtre « Utilisateurs internes », ouvrez sa fiche, onglet **Sécurité > Modifier le mot de
     passe**.

   Si le serveur héberge plusieurs bases, le lien de l'invitation répond « Not Found ». Une
   installation d'essai n'en a qu'une.
3. **Partager le tableau** : **Projet**, menu **⋮** de la carte « Missions bénévoles » **> Partager >
   Ajouter une ligne** : la personne, mode d'accès **Modifier avec un accès limité**, puis **Partager
   le projet**.
4. **Lui confier la mission** : ouvrez la mission, cliquez sur l'icône des abonnés (la silhouette,
   sous le formulaire), **Ajouter des abonnés**, et choisissez la personne.

La personne se connecte à la même adresse que vous et arrive sur **Mon compte > Projets**. Elle voit
les seules missions auxquelles elle est abonnée, les ouvre et les fait avancer. Elle ne peut pas en
créer, même si un bouton **Nouveau** s'affiche.

![Ce que voit le bénévole : deux missions, à pourvoir et pourvue](img/missions-benevole-portail.webp)

> Ne diffusez pas le **Lien public** de la fenêtre de partage : il affiche le tableau **sans mot de
> passe** à quiconque possède l'adresse.

[Retour aux guides](README.md)
