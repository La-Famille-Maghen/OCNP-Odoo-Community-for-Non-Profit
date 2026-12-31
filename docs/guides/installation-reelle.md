# Installer OCNP pour un usage réel

Pour la personne qui héberge OCNP pour son association : elle sait se connecter à un serveur Linux et
taper des commandes. Aucune connaissance d'Odoo n'est nécessaire.

> **En préparation.** OCNP n'est pas encore publié, et aucune association ne l'utilise encore. Ces
> étapes ont été essayées sur un seul poste, avec un certificat fabriqué sur place
> ([ce qui a été essayé](#ce-qui-a-été-essayé)). Pour découvrir OCNP sans engagement, faites plutôt
> l'[installation d'essai](installation.md).

Vous obtiendrez : OCNP joignable en HTTPS, une seule base, le gestionnaire de bases fermé,
l'inscription libre désactivée, des sauvegardes chiffrées et copiées ailleurs, une alerte en cas de
problème, et une commande de mise à jour.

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
données tiré au hasard. **Gardez une copie de ce fichier** dans un gestionnaire de mots de passe. Il
crée aussi `distribution/production.services.conf`, pour les services extérieurs
([étape 9](#9-brancher-la-signature-électronique-facultatif)).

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
5. Quand une tâche automatique échoue, l'alerte (en anglais, « Scheduler … FAILED ») part à
   l'adresse donnée à l'installation. Pour en changer, ou sur une installation antérieure au
   28/12/2026 : en mode développeur, **Paramètres > Technique > Modèles d'e-mail > Scheduler Error**,
   champs de l'expéditeur et du destinataire.

### Avant d'encaisser en ligne

- **Le prestataire de paiement** : chaque association choisit le sien et le règle dans Odoo. OCNP
  a été essayé avec Stripe en mode test seulement, jamais avec de l'argent réel. Avec Stripe, créez
  le webhook avec le bouton **Générer votre webhook** d'Odoo, pas à la main dans Stripe.
- **Le compte bancaire de l'association** : sur sa fiche (ouverte depuis le journal « Banque »),
  vérifiez le numéro puis activez **Envoyer de l'argent**, qui le marque comme fiable. Sinon, il
  n'apparaît pas sur les factures des paiements en ligne, et Odoo refuse à votre équipe de valider
  une facture qui le porte.
- **Le compte de produit des articles mis en vente** : sans compte choisi, la recette va au 707000
  « Ventes de marchandises ». Les dons, les cotisations et les billets d'événement ont déjà le leur,
  à faire confirmer par la personne qui suit vos comptes.
- **Au passage des clés d'essai aux clés réelles** (non essayé) : les cartes enregistrées pendant les
  essais ne valent plus ; archivez-les.

## 4. Sauvegarder

```sh
python3 distribution/exploiter.py sauvegarder
```

Un fichier chiffré est écrit, avec la base **et** les pièces jointes. Les 14 derniers sont gardés.

Chaque nuit, avec `crontab -e` :

```
0 3 * * * cd /chemin/vers/OCNP-Odoo-Community-for-Non-Profit && python3 distribution/exploiter.py sauvegarder >> "$HOME/ocnp-sauvegardes.log" 2>&1
```

### Copier chaque sauvegarde ailleurs

Une sauvegarde restée sur le serveur disparaît avec lui. Dans `distribution/production.env`, retirez le
`#` devant `OCNP_COPIE` et indiquez la commande qui envoie un fichier ailleurs (`{fichier}` reçoit son
chemin), par exemple :

```
OCNP_COPIE=rsync -a {fichier} compte@autre-serveur:sauvegardes-ocnp/
```

La commande doit marcher sans rien demander : préparez l'accès à l'autre machine (clé SSH), puis
lancez `sauvegarder` une fois. Choisissez une destination qui garde les anciens fichiers même si le
serveur est compromis, par exemple un espace qui conserve les versions.

## 5. Être prévenu en cas de problème

```sh
python3 distribution/exploiter.py verifier
```

La commande contrôle les trois services, la page de connexion et son certificat, l'âge de la dernière
sauvegarde, sa copie et la place sur le disque. Elle dit ce qui ne va pas.

Pour être averti, il faut un **témoin** hors du serveur : un service qui attend un appel régulier et
vous écrit quand il ne vient plus (par exemple Healthchecks, logiciel libre, proposé en ligne ou à
installer soi-même). Créez-y un contrôle attendu toutes les heures, puis indiquez son adresse dans
`production.env` :

```
OCNP_TEMOIN=https://adresse-donnee-par-le-temoin
```

`verifier` appelle cette adresse seulement quand tout va bien. Ajoutez-le à `crontab -e`, à la
demie de chaque heure :

```
30 * * * * cd /chemin/vers/OCNP-Odoo-Community-for-Non-Profit && python3 distribution/exploiter.py verifier >> "$HOME/ocnp-verifications.log" 2>&1
```

Un serveur éteint, un service arrêté ou une sauvegarde manquante font donc cesser les appels. Essayez-le
une fois : `arreter`, attendez l'alerte, puis `demarrer`.

## 6. Vérifier une sauvegarde (chaque mois)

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

## 7. Revenir à une sauvegarde

Déchiffrez comme ci-dessus, puis :

```sh
python3 distribution/exploiter.py restaurer sauvegarde.zip --remplacer
```

Le serveur est arrêté le temps du chargement. La base d'avant est **gardée** sous un autre nom, envois
coupés ; supprimez-la (`supprimer`) une fois tout vérifié, et effacez `sauvegarde.zip`.

**Serveur perdu** : sur un serveur neuf, importez la clé publique (fin de l'étape 1), refaites
l'étape 2, puis `restaurer … --remplacer`. Terminez par `mettre-a-jour`, qui met la base au niveau du
code installé.

## 8. Mettre à jour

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

## 9. Brancher la signature électronique (facultatif)

OCNP contient la [signature libre](signature.md) `sign_oca`, sans rien à brancher, et des
connecteurs vers eSignatures.com, un service **payant** et extérieur : les documents et les
coordonnées des signataires lui sont transmis. Informez les personnes concernées et inscrivez-le au
registre des traitements.

1. Créez un compte sur eSignatures.com et relevez votre jeton d'API.
2. Dans `distribution/production.services.conf`, retirez les `#` de la section et collez le jeton :

   ```ini
   [sign_esignatures_com]
   api_token = votre-jeton
   webhook_url = https://ocnp.votre-association.org/esignatures/webhook
   test_mode = 1
   ```

3. Lancez `python3 distribution/exploiter.py demarrer`.
4. Dans Odoo, suivez les
   [réglages du module](../../distribution/modules/sign_esignatures_com/readme/CONFIGURE.md) (en
   anglais) : droits, signataire de la société, modèles.
5. Après un essai réussi, mettez `test_mode = 0` et relancez `demarrer`.

Le jeton reste dans ce fichier et dans le serveur en marche, pas dans la base : gardez une copie du
fichier avec celle de `production.env`. Appliquez tout changement avec `demarrer` ; une commande
`docker compose up` lancée à la main retirerait les jetons. Le même fichier accepte la section du
[connecteur SharePoint](../../distribution/modules/sign_esignatures_com_sharepoint/readme/CONFIGURE.md).

## Les commandes

| Pour | `python3 distribution/exploiter.py …` |
|---|---|
| voir les services et la dernière sauvegarde | `etat` |
| arrêter, redémarrer | `arreter`, `demarrer` |
| sauvegarder, recharger | `sauvegarder`, `restaurer FICHIER` |
| contrôler que tout va bien | `verifier` |
| effacer une base d'essai ou l'ancienne base | `supprimer NOM` |
| mettre à jour | `mettre-a-jour` |

Pour lire le journal du serveur :

```sh
docker compose --env-file distribution/production.env -f distribution/compose.production.yaml logs -f odoo
```

## Ce que ce guide ne couvre pas

- La préparation de la machine ou de l'espace qui reçoit les copies, et le choix du témoin.
- La surveillance fine : lenteurs, journaux, mises à jour du système.
- L'hébergement du courrier : il vous faut un fournisseur.
- Le passage des données d'une installation d'essai ou d'un autre logiciel.
- La haute disponibilité.

## Ce qui a été essayé

Les 26 et 27 décembre 2026, sur un poste Windows avec Docker, adresse `localhost` :

- installation, HTTPS, messagerie en direct, gestionnaire de bases refusé ;
- sauvegarde chiffrée, chargement dans une base d'essai, retour en arrière d'une fiche supprimée avec
  sa pièce jointe ;
- mise à jour d'une base à laquelle il manquait un module, **sans** nouveau téléchargement ;
- mise à jour mise en échec exprès : base et pièces jointes retrouvées à l'identique ;
- une copie restée sur le serveur n'exécute aucune tâche planifiée ;
- copie de la sauvegarde dans un autre dossier, et `verifier` avec un témoin factice : copie ratée,
  sauvegarde trop vieille, disque plein, témoin injoignable, services arrêtés ;
- fichier des services, avec un jeton factice : notification signée acceptée, fausse signature
  refusée, tout refusé sans jeton.

Le 29 décembre 2026, sur le même poste, [un script](../../distribution/essayer_exploitation.py) a
rejoué d'une traite l'installation, la connexion, la sauvegarde chiffrée et sa copie, la restauration
(à côté, puis en remplacement), la mise à jour et les alertes de `verifier`, sans erreur. Le même jour,
il a aussi réussi sous Linux, sur une machine de vérification de GitHub ; la vérification le rejoue
quand la distribution change.

**Serveur perdu** (29 décembre 2026, sous Windows, et sous Linux sur GitHub) : le même script retire les conteneurs,
les données, les réglages et les sauvegardes du serveur, réinstalle, puis charge la sauvegarde copiée
ailleurs. Les données, les pièces jointes et le mot de passe de l'administrateur reviennent.

**D'une version à la suivante** (29 décembre 2026, même poste, sans nouveau téléchargement) : une
installation de la version précédente d'OCNP a été mise à jour avec `mettre-a-jour`. Les nouveaux
modules se sont ajoutés, le rôle « Secrétaire » a reçu son droit de signature, une fiche témoin et sa
pièce jointe sont restées lisibles, sans erreur au journal.

**Planification** (29 décembre 2026) : les deux lignes `crontab` ci-dessus ont été jouées par `cron`
dans un conteneur Linux tenant lieu de serveur, avec une ligne de plus pour isoler l'essai. La
sauvegarde chiffrée a été écrite, copiée dans un autre dossier et rouverte avec la clé privée ;
`verifier` a appelé un témoin factice.

**Non essayé** : un serveur Linux sur internet, un certificat délivré pour un vrai domaine, un vrai
fournisseur de courrier, une copie vers une autre machine, un vrai service témoin, un compte
eSignatures.com, une base volumineuse.

---

Texte sous licence [CC BY-SA 4.0](../../LICENSES/CC-BY-SA-4.0.txt) ([détail](../../LICENSES.md)).
