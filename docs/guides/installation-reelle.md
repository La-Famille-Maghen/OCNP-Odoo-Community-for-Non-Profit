# Installer OCNP pour un usage réel

Pour la personne qui héberge OCNP pour son association : elle sait se connecter à un serveur Linux et
taper des commandes. Aucune connaissance d'Odoo n'est nécessaire.

> **En préparation.** OCNP n'est pas encore publié, et aucune association ne l'utilise encore. Ces
> étapes ont été essayées sur un seul poste, avec un certificat fabriqué sur place
> ([ce qui a été essayé](#ce-qui-a-été-essayé)). Pour découvrir OCNP sans engagement, faites plutôt
> l'[installation d'essai](installation.md).

Vous obtiendrez : OCNP joignable en HTTPS, une seule base, le gestionnaire de bases fermé,
l'inscription libre désactivée, des sauvegardes chiffrées, et une commande de mise à jour.

## Avant de commencer

- Un serveur Linux (Debian ou Ubuntu), de préférence à disque chiffré. Sur une base neuve au repos,
  OCNP occupait environ 900 Mo de mémoire : prévoyez 4 Go, et 40 Go de disque.
- Un nom de domaine, par exemple `ocnp.votre-association.org`, qui pointe vers ce serveur.
- Les ports 80 et 443 ouverts, les autres fermés (sauf votre accès d'administration).
- [Docker Engine](https://docs.docker.com/engine/install/) avec Compose, Git, Python 3 et GnuPG.
- Pensez aux données personnelles : lieu d'hébergement, registre des traitements, information des
  personnes.

Les commandes `docker` demandent les droits correspondants sur le serveur ; un compte qui les a peut
tout y faire. Réservez-le à la personne qui héberge.

## 1. La clé des sauvegardes (sur un autre ordinateur)

Les sauvegardes sont chiffrées avec une clé **publique**, posée sur le serveur. La clé **privée**, qui
seule les ouvre, reste ailleurs : un vol du serveur ne livre pas les sauvegardes déjà copiées.

Sur votre ordinateur :

```sh
gpg --quick-gen-key "Sauvegardes OCNP" default default never
gpg --export --armor "Sauvegardes OCNP" > cle-sauvegardes.asc
```

Choisissez une phrase de passe et gardez-la avec la clé privée, dans un lieu sûr, connu d'au moins
deux personnes. **Sans elles, les sauvegardes sont illisibles.**

Copiez `cle-sauvegardes.asc` sur le serveur, puis, sur le serveur :

```sh
gpg --import cle-sauvegardes.asc
```

## 2. Installer (sur le serveur)

```sh
git clone https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit.git
cd OCNP-Odoo-Community-for-Non-Profit
python3 distribution/recuperer_modules.py
sudo install -d -m 700 -o "$USER" /var/backups/ocnp
python3 distribution/exploiter.py preparer \
  --domaine ocnp.votre-association.org \
  --courriel vous@votre-association.org \
  --cle "Sauvegardes OCNP" \
  --sauvegardes /var/backups/ocnp
python3 distribution/exploiter.py installer
```

`preparer` écrit les réglages dans `distribution/production.env`, avec un mot de passe de base de
données tiré au hasard. **Gardez une copie de ce fichier** dans un gestionnaire de mots de passe.

`installer` demande le mot de passe de l'administrateur (12 caractères au moins), crée la base en
quelques minutes, puis démarre. Ouvrez ensuite `https://ocnp.votre-association.org` : le certificat
est obtenu et renouvelé tout seul. Votre identifiant est l'adresse de courriel donnée.

## 3. Après la première connexion

1. Activez la double authentification : votre initiale, en haut à droite, **Mes préférences**, onglet
   **Sécurité**, **Activer la 2FA**.
2. Réglez l'[envoi et la réception des courriels](candidatures.md#faire-arriver-et-partir-les-courriels),
   et demandez à votre fournisseur de domaine les réglages SPF et DKIM.
3. Faites les [réglages de départ](README.md#avant-de-commencer--les-réglages-de-départ), puis donnez
   à chacun son [rôle](../roles.md).
4. Regardez le **site public** : il est en ligne dès l'installation (accueil, événements, boutique,
   postes…), avec des pages par défaut. Personnalisez-les ou dépubliez celles que vous n'utilisez pas.

## 4. Sauvegarder

```sh
python3 distribution/exploiter.py sauvegarder
```

Un fichier chiffré est écrit, avec la base **et** les pièces jointes. Les 14 derniers sont gardés.

Chaque nuit, avec `crontab -e` :

```
0 3 * * * cd /chemin/vers/OCNP-Odoo-Community-for-Non-Profit && python3 distribution/exploiter.py sauvegarder >> "$HOME/ocnp-sauvegardes.log" 2>&1
```

**Copiez ces fichiers ailleurs** que sur le serveur (autre machine, espace de stockage) : une
sauvegarde restée sur le serveur disparaît avec lui. Cette copie n'est pas faite par OCNP. Vérifiez de
temps en temps le journal et la date du dernier fichier (`python3 distribution/exploiter.py etat`) :
rien ne vous prévient d'un échec.

## 5. Vérifier une sauvegarde (chaque mois)

Sur votre ordinateur, déchiffrez le dernier fichier, puis copiez le résultat sur le serveur :

```sh
gpg --output sauvegarde.zip --decrypt ocnp-ocnp-AAAAMMJJ-HHMMSS.zip.gpg
```

Sur le serveur :

```sh
python3 distribution/exploiter.py restaurer sauvegarde.zip --base essai_restauration
python3 distribution/exploiter.py supprimer essai_restauration
rm sauvegarde.zip
```

La première commande charge la sauvegarde **à côté** de la base en service et annonce le nombre de
fiches, de comptes et de pièces jointes. La copie est neutralisée : aucun courriel n'en part. Elle
n'est pas visible dans le navigateur.

## 6. Revenir à une sauvegarde

Déchiffrez comme ci-dessus, puis :

```sh
python3 distribution/exploiter.py restaurer sauvegarde.zip --remplacer
```

Le serveur est arrêté le temps du chargement. La base d'avant est **gardée** sous un autre nom, envois
coupés ; supprimez-la (`supprimer`) une fois tout vérifié, et effacez `sauvegarde.zip`.

**Serveur perdu** : sur un serveur neuf, importez la clé publique (fin de l'étape 1), refaites
l'étape 2, puis `restaurer … --remplacer`. Terminez par `mettre-a-jour`, qui met la base au niveau du
code installé.

## 7. Mettre à jour

Essayez d'abord la nouvelle version sur votre ordinateur, puis, sur le serveur :

```sh
git pull
python3 distribution/exploiter.py mettre-a-jour
```

La commande sauvegarde, arrête le serveur, télécharge les modules, met la base à jour et redémarre :
comptez quelques minutes d'interruption. Elle garde pendant ce temps une copie de la base sur le
serveur : prévoyez la place.

En cas d'échec, la base d'avant est remise en place, le serveur reste arrêté et les commandes pour
repartir avec la version précédente sont affichées. La tentative est gardée sous un autre nom,
envois coupés, pour comprendre la panne (`supprimer` une fois terminé). Après un tel retour, revenez
sur la branche principale (`git switch main`) avant le prochain `git pull`.

Tenez également le serveur à jour (`sudo apt update && sudo apt upgrade`).

## Les commandes

| Pour | `python3 distribution/exploiter.py …` |
|---|---|
| voir les services et la dernière sauvegarde | `etat` |
| arrêter, redémarrer | `arreter`, `demarrer` |
| sauvegarder, recharger | `sauvegarder`, `restaurer FICHIER` |
| effacer une base d'essai ou l'ancienne base | `supprimer NOM` |
| mettre à jour | `mettre-a-jour` |

Pour lire le journal du serveur :

```sh
docker compose --env-file distribution/production.env -f distribution/compose.production.yaml logs -f odoo
```

## Ce que ce guide ne couvre pas

- La surveillance et les alertes (serveur arrêté, disque plein, sauvegarde en échec).
- La copie des sauvegardes hors du serveur.
- L'hébergement du courrier : il vous faut un fournisseur.
- Le passage des données d'une installation d'essai ou d'un autre logiciel.
- La haute disponibilité.

## Ce qui a été essayé

Le 26 décembre 2026, sur un poste Windows avec Docker, adresse `localhost` :

- installation, HTTPS, messagerie en direct, gestionnaire de bases refusé ;
- sauvegarde chiffrée, chargement dans une base d'essai, retour en arrière d'une fiche supprimée avec
  sa pièce jointe ;
- mise à jour d'une base à laquelle il manquait un module, **sans** nouveau téléchargement ;
- mise à jour mise en échec exprès : base et pièces jointes retrouvées à l'identique ;
- une copie restée sur le serveur n'exécute aucune tâche planifiée.

**Non essayé** : un serveur Linux sur internet, un certificat délivré pour un vrai domaine, un vrai
fournisseur de courrier, la sauvegarde planifiée, une mise à jour entre deux versions d'OCNP, la
reconstruction d'un serveur perdu, une base volumineuse.

---

Texte sous licence [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt) ([détail](../../LICENSES.md)).
