# Association d'exemple (`ocnp_demo`)

Module **facultatif** pour découvrir OCNP avec une base qui n'est pas vide.

| Ce qui est réel (déjà public) | Ce qui est inventé |
|---|---|
| Nom, adresse du siège, contact, RNA, SIREN, devise, logo et projets de La Famille Maghen | Personnes, organisations, adhésions, dons, événements, missions, tâches, dossiers et montants |

Tout ce qui est inventé porte le mot « exemple » dans son nom, et les adresses électroniques
inventées sont en `example.org`, un domaine qui ne reçoit pas de courrier. L'installation n'envoie
aucun message.

## Installer

Sur une base **neuve**, jamais sur celle d'une autre association : le module remplace le nom, les
coordonnées et le logo de la société principale.

```sh
python distribution/tester_installation.py --demo
```

La base `ocnp_complet` contient alors l'exemple.

Le formulaire de contact du site d'exemple écrit à `contact@example.org` : les messages des
visiteurs ne parviennent pas à La Famille Maghen. La fiche de la société garde en revanche
`contact@maghen.org` : remplacez cette adresse avant de brancher un serveur d'envoi sur cette base.

## Retirer

La désinstallation supprime les données d'exemple et les textes ajoutés au site, mais **ne rétablit
pas** la fiche de la société, le nom et le logo du site, ni le bloc de l'en-tête qu'elle retire. Pour
repartir de zéro, créez une autre base.

## Nom et logo

Le nom et le logo de La Famille Maghen restent les siens : la licence AGPL-3 du module couvre ses
fichiers de données, pas le droit d'utiliser ce nom ou ce logo pour présenter une autre structure.
