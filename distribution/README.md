# Base OCNP vierge

Pour installer, à partir du code seul, les modules OCA retenus par OCNP sur une base Odoo 19 neuve.

> **En préparation.** Ce n'est ni une version publiée d'OCNP ni une installation de production :
> mots de passe par défaut, pas de sauvegarde, pas de chiffrement. Elle sert à tester et à essayer
> sur votre propre machine.

## Ce qui est installé

- Odoo Community 19.0, image officielle figée par son empreinte ([`Dockerfile`](Dockerfile)) ;
- les modules OCA de [`modules.lock.csv`](modules.lock.csv), chacun à un commit précis ;
- les applications d'Odoo Community de [`applications.txt`](applications.txt) (comptabilité, site web,
  événements, adhésions, ressources humaines…), dans la base qui réunit tout ;
- les modules Odoo dont les uns et les autres dépendent ;
- sur demande, l'association d'exemple [`ocnp_demo`](modules/ocnp_demo/README.md) (dossier
  [`modules/`](modules/), où vivent les modules propres à OCNP).

La base qui réunit tout est réglée sur la **France** : euros, plan comptable français.
`--pays` permet d'en choisir un autre (code à deux lettres).

Les modules `maghen_*` de La Famille Maghen et les modules tiers gratuits de la
[matrice](../docs/compat.md) n'en font pas partie pour l'instant.

## Essayer

Il faut Docker avec Compose, Git et Python 3.

```sh
python distribution/recuperer_modules.py      # télécharge les modules dans distribution/addons/
python distribution/tester_installation.py    # un module à la fois, puis tous ensemble
```

Pour découvrir OCNP avec une base qui n'est pas vide, ajoutez `--demo` à la seconde commande.

Le test laisse une base `ocnp_complet`, en français, avec tous les modules. Pour l'ouvrir :

```sh
docker compose -f distribution/compose.yaml up -d
```

Puis <http://localhost:8169/web?db=ocnp_complet>. Le premier compte d'une base neuve est
`admin` / `admin` : changez ce mot de passe si d'autres personnes accèdent à votre machine.
Le port n'est ouvert qu'à la machine elle-même ; `OCNP_PORT` permet d'en choisir un autre.

Pour tout effacer, bases comprises :

```sh
docker compose -f distribution/compose.yaml down -v
```

## Ce que le test prouve

Un module « installé » est un module qu'Odoo charge sur une base vierge sans erreur. Cela ne prouve
pas que ses écrans et ses traitements fonctionnent. La [matrice des modules](../docs/compat.md)
reprend le résultat de chaque installation.

Des **scénarios d'usage** ([`scenarios.py`](scenarios.py)) sont ensuite joués sur la base qui réunit
tout, avec le compte administrateur, puis annulés : adhésion, don, don régulier, relevé bancaire,
événement, mission bénévole, subvention, demande d'aide et document. Ils prouvent qu'un enchaînement
aboutit depuis le code, **pas** que les écrans sont commodes ni que les droits de chaque rôle sont
justes.

Au 24/12/2026, tous aboutissent, quatre avec une réserve :

- les dons et les cotisations sont enregistrés en « ventes de marchandises » : la base applique le
  plan comptable des entreprises, pas celui des associations ;
- le don régulier demande de renseigner le compte de produit sur l'article (défaut de
  `subscription_oca`, correction proposée chez l'OCA : contract n° 1511) ;
- le relevé bancaire demande d'ajouter à l'administrateur le groupe comptable « Basique ».

Le verrou est produit par `scripts/inventaire_modules.py` : ne pas le modifier à la main.
