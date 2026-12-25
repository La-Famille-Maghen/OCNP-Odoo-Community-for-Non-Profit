# Rôles « Secrétaire » et « Bénévole » : proposition

> **À valider avant toute mise en place.** Rien de ce qui suit n'est encore créé dans OCNP.

Aujourd'hui, seul le rôle [« Trésorier »](../distribution/modules/account_group_treasurer/) existe.
Les [guides](guides/README.md) ont été joués avec le compte administrateur : un bénévole ou un
secrétaire ne doit pas avoir besoin de ce compte.

## Secrétaire

Tient le registre des membres, organise les événements, suit les demandes et les documents.

| Application | Droit proposé |
|---|---|
| Contacts | Création |
| Ventes (adhésions) | Utilisateur : tous les documents |
| Comptabilité | Facturation : pour émettre l'appel de cotisation |
| Événements | Utilisateur |
| Assistance | Utilisateur |
| Connaissances et pages | Utilisateur de connaissances, Contributeur |
| E-mail Marketing | Utilisateur |
| Banque, Recrutement, Employés | aucun |

## Bénévole

Voit ses missions et les documents utiles, aide à l'accueil lors des événements.

| Application | Droit proposé |
|---|---|
| Projet | Utilisateur |
| Événements | Bureau d'inscription (pointer les arrivées) |
| Connaissances | Utilisateur de connaissances |
| Tout le reste | aucun |

## Un point à trancher avant : les coordonnées

Dans Odoo, **tout utilisateur interne peut lire l'ensemble des contacts**, donc les adresses et les
numéros des donateurs et des adhérents (vérifié le 25 décembre 2026). Donner un compte interne à un
bénévole lui ouvre ce fichier.

| Option | Ce que voit le bénévole | Effort |
|---|---|---|
| **Compte « portail »** (recommandé pour la plupart des bénévoles) | ses missions partagées avec lui, ni les contacts ni les menus internes | à essayer à l'écran |
| Compte interne, comme ci-dessus | tous les contacts | simple |
| Compte interne avec des contacts restreints | à définir | module à écrire, plus fragile |

## Mise en place envisagée

Avec le module OCA `base_user_role`, déjà installé : chaque rôle est une fiche qui regroupe des droits,
et que l'on attribue à une personne. Aucun module à écrire pour les deux tableaux ci-dessus.

## Questions

1. Les deux tableaux conviennent-ils ? Le secrétaire doit-il voir les candidatures ?
2. Pour les bénévoles : compte portail ou compte interne ?
3. Faut-il prévoir d'autres rôles (président, responsable de projet) ?
