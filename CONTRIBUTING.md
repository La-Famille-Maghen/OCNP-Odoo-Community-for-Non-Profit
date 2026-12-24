# Contribuer à OCNP

> [!IMPORTANT]
> **Le dépôt est en cours de préparation.** Les règles de contribution détaillées, les lots de travail ouverts et les consignes de soumission seront publiés avant l'ouverture aux contributions externes. Ce fichier pose le cadre général.

## Avant de contribuer

Lisez le [README](./README.md) et la [présentation complète du projet](./docs/OCNP_presentation_publique_complete.md) pour comprendre l'état du projet, ses principes et ce qu'il ne promet pas.

## Ce que vous pouvez faire dès maintenant

- Lire la documentation disponible et signaler les imprécisions par une issue.
- Manifester votre intérêt par email : [contact@maghen.org](mailto:contact@maghen.org) en indiquant votre domaine de compétence, le type de contribution souhaité et vos disponibilités.

## Modifier le site

Le code de [ocnp.maghen.org](https://ocnp.maghen.org) a [son propre dépôt](https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit_web_seo) : les demandes de fusion qui touchent le site s'ouvrent là-bas. Les tickets restent dans le dépôt principal.

## Profils recherchés

Développeurs Python / Odoo, spécialistes OCA, administrateurs systèmes et DevOps, testeurs QA, designers UI/UX, rédacteurs techniques, juristes, comptables associatifs, responsables associatifs et associations pilotes.

Contribuer sans programmer est possible et utile : tests fonctionnels, retours d'usage, documentation, accessibilité, validation de parcours associatifs.

## Règles fondamentales

- Ne pas modifier le cœur Odoo Community.
- Ne pas utiliser ni redistribuer de code Odoo Enterprise.
- Rester générique : aucune dépendance à un service propre à une association (identité, messagerie, connecteurs), ni son adresse, même comme valeur par défaut. Chaque association choisit et configure les siens. `python scripts/verifier_generique.py` le contrôle en partie.
- Ne pas publier de secret, de donnée personnelle réelle ou d'information confidentielle dans les issues, commits ou pull requests.
- Utiliser uniquement des données synthétiques dans les tests et les environnements de démonstration. Seule exception : les données publiques de La Famille Maghen dans le module d'exemple `ocnp_demo`.
- Respecter la licence du projet et les licences de chaque composant tiers.
- Toute contribution est relue avant intégration.

## Licence des contributions

La licence exacte du projet sera précisée avant l'ouverture aux contributions externes. En soumettant une contribution, vous attestez avoir le droit de la proposer sous les conditions applicables au projet.

## Engagement bénévole

La participation est bénévole et libre. Elle ne constitue aucune promesse d'emploi, de stage, de mission rémunérée ou de résultat professionnel. Une attestation décrivant les contributions réellement effectuées pourra être délivrée selon les modalités de La Famille Maghen.

## Contact

[contact@maghen.org](mailto:contact@maghen.org) — [https://maghen.org](https://maghen.org)
