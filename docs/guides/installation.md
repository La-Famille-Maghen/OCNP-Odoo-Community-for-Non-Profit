# Essayer OCNP sur votre ordinateur

Pour la personne qui veut essayer OCNP pour son association et qui sait installer un logiciel. Aucune
connaissance d'Odoo n'est nécessaire.

> **C'est un essai, pas une installation à utiliser.** OCNP n'est pas encore publié. Les mots de passe
> sont ceux par défaut, il n'y a ni sauvegarde, ni chiffrement, ni procédure de mise à jour. N'y
> saisissez aucune donnée réelle sur vos adhérents, vos bénévoles ou vos donateurs. Pour un
> usage réel : [installation pour un usage réel](installation-reelle.md).

## Ce qu'il faut

- Un ordinateur sous Windows, macOS ou Linux, avec environ 6 Go d'espace disque libre et une
  connexion à internet pour les téléchargements.
- [Docker](https://docs.docker.com/get-docker/) : Docker Desktop sous Windows et macOS, Docker Engine
  avec Compose sous Linux.
- [Git](https://git-scm.com/downloads).
- [Python 3](https://www.python.org/downloads/). Sous Windows, cochez **Add python.exe to PATH**
  pendant son installation.

Les commandes ci-dessous se tapent dans un terminal (sous Windows : PowerShell). Sous macOS et Linux,
remplacez `python` par `python3`.

## Installer

1. Démarrez Docker et attendez qu'il soit prêt.
2. Récupérez le projet :

   ```sh
   git clone https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit.git
   cd OCNP-Odoo-Community-for-Non-Profit
   ```

3. Téléchargez les modules communautaires (OCA), dans les versions retenues par OCNP :

   ```sh
   python distribution/recuperer_modules.py
   ```

4. Créez la base avec l'association d'exemple :

   ```sh
   python distribution/installer_essai.py --demo
   ```

   La première fois, Docker télécharge d'abord Odoo et PostgreSQL, ce qui peut être long. La base est
   ensuite créée en quelques minutes. Sans `--demo`, elle est vide : c'est à vous d'y saisir la fiche
   de votre association.

5. Ouvrez <http://localhost:8169/web?db=ocnp_complet>. Identifiant `admin`, mot de passe `admin`.

Le serveur n'est joignable que depuis votre ordinateur. Ne mettez pas votre ordinateur en veille
pendant l'installation.

## Après la première connexion

Vous arrivez sur la messagerie. L'icône en forme de grille, en haut à gauche, ouvre les autres
applications.

1. Changez le mot de passe : cliquez sur votre initiale, en haut à droite, puis **Mes préférences**,
   onglet **Sécurité**, bouton **Modifier le mot de passe**. Le mot de passe actuel est demandé
   d'abord.
2. Faites les [réglages de départ](README.md#avant-de-commencer--les-réglages-de-départ).
3. Suivez les [guides d'utilisation](README.md).

## Arrêter, reprendre, recommencer

Depuis le dossier du projet :

| Pour | Commande |
|---|---|
| arrêter | `docker compose -f distribution/compose.yaml stop` |
| reprendre | `docker compose -f distribution/compose.yaml up -d` |
| repartir d'une base neuve, **en effaçant ce que vous avez saisi** | `python distribution/installer_essai.py --demo --remplacer` |
| tout supprimer, **bases et documents compris** | `docker compose -f distribution/compose.yaml down -v` |

Il n'y a pas encore de procédure de mise à jour. Pour essayer une version plus récente : `git pull`,
puis de nouveau les étapes 3 et 4, avec `--remplacer`.

## En cas de difficulté

- **Une commande `docker compose` échoue dès le début** : vérifiez que Docker est démarré.
- **« La base ocnp_complet existe déjà »** : le script n'efface rien sans `--remplacer`.
- **Le port 8169 est déjà pris** : choisissez-en un autre avant de lancer les commandes (à refaire
  dans chaque nouveau terminal), puis utilisez ce numéro dans l'adresse. Sous PowerShell : `$env:OCNP_PORT = "8269"`. Sous macOS et Linux :
  `export OCNP_PORT=8269`.

Si le problème persiste, [ouvrez un ticket](https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/issues)
avec le message affiché, sans aucun mot de passe ni donnée personnelle.

---

La création de la base a été jouée le 25 décembre 2026 sous Windows, sur une copie neuve du projet ;
le téléchargement des modules et l'installation sont rejoués sur GitHub, sous Linux. macOS n'a pas été
essayé. Ce texte est sous licence [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt)
([détail](../../LICENSES.md)).
