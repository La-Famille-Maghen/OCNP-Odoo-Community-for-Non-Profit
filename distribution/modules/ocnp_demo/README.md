# Association d'exemple (`ocnp_demo`)

Module **facultatif** pour découvrir OCNP avec une base qui n'est pas vide.

| Ce qui est réel (déjà public) | Ce qui est inventé |
|---|---|
| Nom, adresse du siège, contact, RNA, SIREN, devise, logo et projets de La Famille Maghen | Personnes, organisations, adhésions, événements, tâches, dossiers et montants |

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

## Retirer

La désinstallation supprime les données d'exemple, mais **ne rétablit pas** la fiche de la société ni
le nom du site web. Pour repartir de zéro, créez une autre base.

## Nom et logo

Le nom et le logo de La Famille Maghen restent les siens : la licence AGPL-3 du module couvre ses
fichiers de données, pas le droit d'utiliser ce nom ou ce logo pour présenter une autre structure.
