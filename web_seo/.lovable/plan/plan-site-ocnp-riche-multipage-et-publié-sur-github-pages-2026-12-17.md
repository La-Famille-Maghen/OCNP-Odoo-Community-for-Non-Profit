# Plan — Site OCNP riche, multipage et publié sur GitHub Pages

## Objectif

Faire évoluer les 7 pages actuelles vers un site éditorial complet de 20 pages, en français, tout en conservant le logo cœur, la palette magenta-prune et la règle essentielle : **première version en test interne, sans téléchargement stable ni date de publication annoncée**.

Cible de publication : `https://ocnp.maghen.org/`, depuis le dépôt dédié indiqué : `La-Famille-Maghen/ocnp-odoo-community-for-non-profit-3833afa1`. Son contenu peut être adapté ou remplacé librement pour mener le projet à bien. Le dépôt OCNP historique, son dossier `web_seo` et ses deux workflows existants ne seront pas modifiés.

## 1. Architecture éditoriale et navigation

Créer de vraies pages accessibles par URL, avec navigation groupée, fil d’Ariane, liens contextuels et menu mobile adapté aux contenus longs.

### Découvrir

- `/` — accueil enrichi : proposition de valeur, publics, besoins traités, méthode, état réel du projet, porteur et appels à l’action.
- `/projet` — genèse, mission, vision, principes, bénéfices attendus, limites et critères de réussite.
- `/association` — La Famille Maghen, ses trois piliers, le Laboratoire d’Innovation Familiale, les cinq divisions, les identifiants RNA/SIREN, les implantations et les liens vers ses autres projets.
- `/feuille-de-route` — les sept étapes, leurs livrables, leurs critères de validation et la place des associations pilotes.

### Fonctionnalités

- `/fonctionnalites` — vue d’ensemble filtrable des neuf domaines et de leur état de vérification.
- `/fonctionnalites/dons-adhesions` — dons ponctuels et réguliers, cotisations, renouvellements, relations donateurs et distinction avec les reçus fiscaux.
- `/fonctionnalites/benevolat-stages` — missions, disponibilités, projets, conventions, documents et bilans.
- `/fonctionnalites/subventions-partenariats` — demandes, échéances, financements, justificatifs et suivi des partenaires.
- `/fonctionnalites/evenements-boutique` — inscriptions, billetterie, ventes associatives et dépendances à contrôler.
- `/fonctionnalites/finance-documents` — organisation comptable, analytique, pièces, documents et signature électronique.

Chaque page détaillée suivra une trame utile et non promotionnelle : besoins terrain, utilisateurs concernés, scénario de bout en bout, données et documents manipulés, piste Odoo/OCA, limites, points à vérifier et état réel.

### Comprendre et utiliser

- `/architecture` — ordre de priorité natif Community → OCA → tiers vérifié → spécifique, absence de patch du cœur, Community versus Enterprise, dépendances, licences et distribution reproductible.
- `/securite` — auto-hébergement, responsabilités partagées, moindre privilège, mises à jour, sauvegardes/restaurations, données fictives, RGPD et signalement privé des vulnérabilités.
- `/documentation` — état de la documentation, prérequis attendus, glossaire, futurs guides d’installation et liens officiels ; aucune commande d’installation tant que la distribution n’est pas validée.
- `/ressources` — bibliothèque de sources : dépôt et documents OCNP, Odoo 19, OCA, registres associatifs et études sectorielles.

### Participer et échanger

- `/contribuer` — profils, lots de travail, parcours d’accueil, méthode de revue, données autorisées, code de conduite, attribution facultative et absence de promesse d’emploi.
- `/gouvernance` — rôle de La Famille Maghen, examen des propositions, priorisation, licences, marques et traçabilité des décisions.
- `/faq` — recherche conservée, réponses regroupées par disponibilité, usages, technique, coûts, sécurité, gouvernance et contribution.
- `/contact` — parcours différenciés pour question, contribution, partenariat, association pilote et sécurité ; préparation d’e-mail sans stockage, compatible avec un site statique.
- `/mentions-legales` et `/confidentialite` — informations propres au site OCNP, à son hébergement GitHub Pages et au contact par messagerie, sans reprendre des textes propres à e-PhotoID Express.

## 2. Enrichissement et fiabilité des contenus

- Exploiter le dossier `context.md`, la présentation publique, le README et les documents de gouvernance du dépôt OCNP.
- Recouper les informations avec [maghen.fr](https://maghen.fr/), sa [page OCNP](https://maghen.fr/projets/ocnp-odoo-community-for-non-profit/), le [dépôt OCNP](https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/) et [e-PhotoID Express](https://e-photo-id-express.maghen.org/) pour situer le projet dans l’écosystème Maghen sans importer des contenus hors sujet.
- Ajouter des tableaux, scénarios, checklists, schémas de responsabilités, encadrés « vérifié / à confirmer / hors périmètre » et liens de sources directement dans les sections concernées.
- Documenter les modules comme **pistes à examiner**, jamais comme fonctions acquises : la documentation Odoo en ligne peut mélanger des fonctions Community et des intégrations Enterprise, et une branche OCA doit être vérifiée individuellement.
- Rattacher les chiffres sectoriels à leur source et à leur millésime, notamment [1](https://recherches-solidarites.org/wp-content/uploads/2025/10/La_France_associative_CP_16-10-2025.pdf) et [5](https://www.solidatech.fr/ressources/etude-la-place-du-numerique-dans-le-projet-associatif-en-2025/). Remplacer le chiffre actuel « 70 % » s’il ne peut pas être relié précisément à son indicateur.
- Ne pas reprendre comme établis les chiffres de dépôt, effectifs, offres d’emploi, calendriers de pilotes ou projets annexes lorsqu’ils sont variables ou non nécessaires à OCNP.

## 3. Présentation et expérience de lecture

- Conserver strictement le logo choisi, le favicon cœur, les couleurs `#C44DAA`, `#96296D` et `#9A2B6D`, ainsi que la direction éditoriale actuelle.
- Privilégier des compositions sobres : sommaires de page, tableaux lisibles, chronologies, cartes de processus, encadrés d’avertissement et navigation précédente/suivante.
- Adapter les longues pages au mobile, avec tableaux transformés en blocs lisibles, menu refermable, ancres de section et navigation clavier.
- Auto-héberger les polices si leurs licences le permettent afin de réduire les appels à des services tiers.

## 4. Référencement et partage

- Donner à chaque page un titre, une description, des métadonnées Open Graph/Twitter et une URL canonique propres, fondés sur `https://ocnp.maghen.org`.
- Ajouter des données structurées seulement lorsqu’elles correspondent au contenu visible : organisation, site, logiciel, fil d’Ariane et FAQ.
- Générer `sitemap.xml` avec les 20 pages, compléter `robots.txt`, prévoir une page 404 cohérente et vérifier tous les liens internes.
- Préparer une image de partage OCNP aux dimensions adaptées si elle est également utilisée comme visuel de couverture du site.

## 5. Réalisation technique

- Garder TanStack Start, les routes fichiers, les composants partagés et les données éditoriales typées ; créer une trame commune pour les cinq pages fonctionnelles détaillées.
- Activer le prérendu statique de chaque URL concrète afin que GitHub Pages serve directement le HTML de chaque page, y compris lors d’un rechargement ou d’un lien profond.
- Conserver le contact par `mailto:` et les interactions locales : aucun serveur applicatif, compte utilisateur ou base de données n’est nécessaire.
- Ajouter un unique workflow GitHub Actions dans le dépôt dédié : installation reproductible avec Bun, tests, construction, vérification des pages générées, envoi du seul artefact statique puis déploiement avec les permissions minimales.
- Inclure `CNAME` avec `ocnp.maghen.org` et `.nojekyll`. Les mécanismes retenus suivent les procédures officielles de [domaine personnalisé](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) et de [workflow GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages).

### Mise en ligne et actions Maghen

Le domaine `ocnp.maghen.org` répond déjà par une page GitHub 404 : la zone DNS semble orientée vers GitHub, mais le site n’est pas encore rattaché. Il faudra :

1. Pousser la version validée sur la branche principale du dépôt dédié.
2. Choisir **GitHub Actions** comme source de GitHub Pages et renseigner le domaine personnalisé.
3. Vérifier que le CNAME DNS pointe vers `La-Famille-Maghen.github.io`, puis activer l’HTTPS forcé après émission du certificat.
4. Contrôler le site public et les URL profondes après propagation.

Le dépôt dédié n’est pas lisible publiquement via l’API au moment du cadrage. S’il est privé, GitHub Pages nécessitera soit son passage en public, soit un plan GitHub compatible avec la publication depuis un dépôt privé. Les réglages Pages, la visibilité et le DNS demandent les droits d’administration de Maghen.

## 6. Vérifications avant livraison

- Étendre les tests de routage aux 20 pages et conserver les tests des interactions existantes.
- Contrôler la construction, le lint et le prérendu : un fichier HTML attendu par page, aucune route manquante, aucune métadonnée dupliquée.
- Parcourir le site sur ordinateur et mobile : menus, fil d’Ariane, filtres, recherche FAQ, liens externes, préparation des e-mails, page 404 et absence de débordement ou d’erreur navigateur.
- Vérifier les URL directes dans l’artefact statique, le sitemap, les canonicales, les images, les polices et l’absence de contenu e-PhotoID importé par erreur.
- Après configuration par Maghen, vérifier `https://ocnp.maghen.org/`, plusieurs pages profondes, le certificat HTTPS et le bon fonctionnement des partages.

## Ordre d’exécution

1. Socle éditorial, navigation et modèle de contenus.
2. Enrichissement des pages existantes et création des pages de fond.
3. Cinq pages fonctionnelles détaillées, FAQ, ressources et mentions propres au site.
4. Métadonnées, sitemap, accessibilité et contrôles navigateur.
5. Export statique, workflow GitHub Pages, documentation de mise en ligne et vérification du domaine dès que les accès nécessaires sont confirmés.
