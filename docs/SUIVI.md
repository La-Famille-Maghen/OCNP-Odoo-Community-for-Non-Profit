# Suivi des bugs connus et leçons apprises

## Bugs ouverts

| N° | Constat (22/12/2026) | Impact | Piste |
|---|---|---|---|
| B7 | Numéro de téléphone différent entre maghen.org et le site OCNP | Contact erroné | Corriger maghen.org et maghen.fr |
| B2 | `maghen.org` sert un défi JavaScript (`/aes.js`) aux clients non navigateurs, et 520 à `curl` | Images liées cassées (GitHub, e-mails, réseaux), robots et intégrations gênés | Projet `maghen.org` : revoir l'hébergement ou le proxy |
| B15 | La version récente de `project_task_description_template` (19.0.1.1.0) empêche un compte portail à accès limité d'ouvrir sa mission (28/12/2026) | Partage des missions avec les bénévoles bloqué | Module gardé à la version 19.0.1.0.2 ; proposer à OCA/project de calculer le champ avec les droits du système |
| B20 | Quelques textes restent en anglais, que seul le module d’origine peut traduire : messages d’erreur de signature, « Generated on » au pied du tableur des états (29/12/2026) | Gêne limitée | Proposer ces traductions à l’OCA, sur sa plateforme de traduction |

## Bugs corrigés

| Constat | Cause | Correction |
|---|---|---|
| La signature libre distribuée précédait des correctifs publiés par l'OCA | Commit verrouillé jamais comparé à l'amont | Verrou de `sign_oca` avancé et écrans rejoués ; `scripts/veille_verrou.py` pour les suivants (28/12/2026) |
| Licence du dépôt (GPL-3.0) sans lien clair avec les modules en AGPL-3 (B4) | Une seule licence affichée pour des composants qui en ont plusieurs | Une licence par partie du projet, décrite dans [LICENSES.md](../LICENSES.md) (24/12/2026) |
| Même l'administrateur ne pouvait pas saisir de ligne de relevé bancaire (B11) | La fiche d'un utilisateur ne propose pas les droits comptables nécessaires | Module `account_group_treasurer` : un rôle « Trésorier », attribué à personne, qui comprend toutes les fonctions comptables (24/12/2026) |
| Sur une base française neuve, aucun paramètre ne s'enregistrait, avec le seul message « Champs obligatoires manquants » | `l10n_fr_hr_holidays` rend le « Type de congé payé de la société » obligatoire mais le laisse vide | Module `l10n_fr_hr_holidays_default_leave_type`, avec un test qui reproduit le blocage (24/12/2026) |
| Sur la base vierge, dons et cotisations enregistrés au compte 707000 « Ventes de marchandises » (B10) | Plan comptable des entreprises | Module `l10n_fr_association`, vérifié par les scénarios (24/12/2026) |
| Build Jekyll en échec : `command not found: jekyll` | `setup-ruby` cherchait le `Gemfile` à la racine | `working-directory: web_seo` |
| Tout le dépôt publié comme site | Second workflow `static.yml` (`path: '.'`) concurrent | Workflow supprimé |
| `ocnp.maghen.org` destiné à afficher e-PhotoID Express | `web_seo/` copié tel quel, seul le domaine remplacé | Vrai site OCNP |
| Liens « code du site » vers un dépôt privé | Dépôt temporaire non public | Liens vers `web_seo/` de ce dépôt |
| 20 adresses du sitemap sur 21 répondaient 301 | Canoniques sans `/` final | Corrigé, contrôlé par `check-pages.ts`, publié le 23/12/2026 |
| Image du README cassée | Liée sur `maghen.eu` (voir B2) | Image versionnée dans le dépôt |
| Lien direct vers une section resté en haut de page (B8) | Défilement forcé dans `__root.tsx`, en plus de celui du routeur | Effet supprimé, vérifié en ligne le 23/12/2026 |
| Accueil qui bougeait au chargement (décalage 0,160) | Polices arrivées après le premier affichage | Polices latines préchargées (Lighthouse en ligne : 0,000 ; suite en B9) |
| Sur connexion lente, l’accueil bougeait à l’arrivée des polices (B9, 0,156) | Police de repli plus étroite : le titre gagnait une ligne | Polices de repli tirées d’Arial et réglées sur la largeur des polices du site (pire cas mesuré : 0,094), vérifié en ligne le 23/12/2026 |
| La bannière du README affichait `contact@maghen.eu` et « Aucune date de publication annoncée » (B3) | Informations écrites dans une image, donc oubliées à chaque mise à jour | Illustration sans texte, informations en Markdown (23/12/2026) |
| 33 erreurs de type dans le site, sans que rien ne le signale | La vérification ne jouait pas `tsc` ; liens écrits sans le `/` final attendu | Liens corrigés, étape `typecheck` dans la vérification (23/12/2026) |
| La base vierge était réglée sur les États-Unis : dollars, plan comptable générique | Aucun pays choisi à la création | Base créée avec `odoo db init --country FR` avant d’installer les applications (23/12/2026) |
| `sentry` ne s’installait pas sur la base vierge (27 modules sur 28) | Bibliothèque `packaging` absente de l’image officielle | Ajoutée au `Dockerfile` ; 28 sur 28 en local le 23/12/2026 |
| Les pages du site d’exemple gardaient les coordonnées de LFM après remplacement de la fiche de la société | Coordonnées écrites en dur dans les gabarits | Lues dans la fiche de la société et de son contact ; test `ocnp_demo` sur base neuve (24/12/2026) |
| Un courriel rejeté au traitement disparaissait : lu (IMAP) ou supprimé (POP), avec une seule ligne de journal | Comportement de la relève d’Odoo | Module `fetchmail_keep_failed` : le message est conservé et rejouable (25/12/2026) |
| Depuis un compte portail, la fiche d’une mission partagée ne s’ouvrait pas, sans message | `project_hr` ajoutait aux vues un champ fermé au portail | Verrou mis à jour sur la version corrigée par l’OCA (OCA/project n° 1876), et contrôle ajouté au parcours « Mission bénévole » (25/12/2026) |
| Un rôle donné ou retiré depuis la fiche du rôle ne laissait aucune trace dans le journal d’audit | `base_user_role` applique les groupes sans repasser par la méthode que le journal surveille | Module `base_user_role_auditlog` : les rôles et leurs attributions sont tracés (26/12/2026) |
| Sous Windows, « Afficher » échouait sur les rapports comptables | Cinq fichiers au chemin de plus de 260 caractères n’étaient pas écrits, et Git finissait sans erreur | `recuperer_modules.py` autorise les chemins longs et refuse un module incomplet (28/12/2026) |
| Le journal d’audit cessait d’écrire, sans message, après l’enregistrement d’une règle d’automatisation ou l’ajout d’un champ personnalisé, `base_automation` installé (B16) | Les règles d’automatisation retirent les méthodes surveillées, qu’`auditlog` croit toujours en place | Module `auditlog_base_automation` (repris de LFM), installé seul ; ses deux essais échouent sans lui (28/12/2026) |
| L’alerte d’une tâche planifiée en échec partait à l’adresse fictive d’OdooBot (`example.com`) : personne n’était prévenu | Le modèle de `scheduler_error_mailer` écrit à l’utilisateur de la tâche | `exploiter.py installer` l’adresse à l’administrateur ; à faire une fois à la main sur une installation antérieure ([guide](guides/installation-reelle.md#3-après-la-première-connexion)) (28/12/2026) |
| Un don régulier ne produisait pas de facture quand ni l’article ni sa catégorie n’avaient de compte de produit (B12) | `subscription_oca` impose alors un compte vide à la ligne de facture | Module `subscription_oca_fixes`, même changement qu’OCA/contract n° 1511 (29/12/2026) |
| Le document signé arrivait sous le nom « data », et le courriel annoncé au signataire n’était envoyé que si une option était cochée (B13) | La pièce jointe porte le nom du champ ; option décochée d’office | `sign_oca_fixes` : PDF au nom de la demande, option cochée, sociétés existantes comprises (29/12/2026) |
| Sur téléphone, page de remerciement illisible et logo sur une grande partie de l’écran (B19) | Page sans réglage d’affichage mobile, logo sans hauteur maximale | `sign_oca_fixes` (hauteur du logo reprise d’OCA/sign n° 181), signature rejouée sur écran simulé (29/12/2026) |
| Signature et rapports comptables en partie en anglais, deux libellés avec des « ?? », étape d’abonnement « Raison » (B14, B17) | Traductions absentes ou fausses chez l’OCA | `sign_oca_fixes`, `account_financial_report_fixes` et `subscription_oca_fixes` (29/12/2026) |
| Bilan et compte de résultat téléchargés sous le même nom (B18) | `mis_builder` nomme le fichier d’après le type d’export | `mis_builder_fixes` : le fichier porte le nom de l’état (29/12/2026) |
| La présentation publique annonçait « à vérifier » des fonctions déjà essayées (B5) | Tableau du § 5.1 jamais réaligné | Tableau aligné sur les essais, avec le lien vers la page « Où en est chaque fonction » (29/12/2026) |
| Filtres et tri de la liste des signatures du portail en anglais (B20, en partie) | Libellés écrits dans le code de `sign_oca`, sans traduction | `sign_oca_fixes` les réécrit avec ses propres traductions (29/12/2026) |
| Un don fait sur le site arrivait au nom du visiteur public, sur le compte des clients : ni recette, ni donateur dans les contacts (B21) | Odoo traite le don comme le règlement d’une facture qui n’existe pas | Module `l10n_fr_association_website_donation` : compte des dons et contact du donateur (29/12/2026) |
| Avec la facture automatique, une personne de l’équipe payant en ligne tombait sur une erreur si le compte bancaire de l’association n’était pas marqué fiable (B22) | Odoo n’écarte ce compte d’office que pour un visiteur ou un compte portail | `sale_automatic_invoice_default` écrit la facture sans ce compte ; test qui reproduit l’erreur (30/12/2026) |
| L’affectation analytique d’un don en ligne (projet, fonds) restait sur le compte des clients : absente de la recette (B23) | L’écriture qui passe le don au 754100 ne la reprenait pas | `l10n_fr_association_website_donation` la reprend quand le paiement en porte une ; deux tests (30/12/2026) |

## Leçons apprises

- Certains essais de l’OCA supposent l’anglais actif : sur une base en français seul, ils s’arrêtent sur
  un format de date vide (`account_reconcile_oca`). Activer l’anglais dans la base d’essai avant de juger.
- Les tests de l’OCA lancés sur la base vierge française échouent en partie à cause de la base (texte attendu
  en anglais, pas de journal de vente) : comparer avant et après mise à jour, sur la même sorte de base.
- Un test qui imite l’arrivée d’un courriel remplit les mêmes champs que le lecteur d’Odoo, ou passe par
  `message_process` : une imitation incomplète a cassé à la mise à jour d’un module voisin.
- Odoo n’installe pas de lui-même un module de liaison (`auto_install`) arrivé après les modules qu’il relie :
  la mise à jour doit le demander (`exploiter.py`).
- Ouvrir chaque menu ne suffit pas : le parcours ne voyait pas un rapport comptable qui échouait au clic sur
  « Afficher ».
- Un module qui en surveille un autre se vérifie avec lui : les tests de chacun passaient, et le rôle
  donné depuis sa fiche n’était pas tracé.
- Avec plusieurs bases sur un même serveur, les liens envoyés par courriel (invitation, mot de passe)
  répondent « Not Found » : essayer ces liens sur un serveur limité à une base.
- Une base neuve avec le site web laisse n'importe qui créer un compte : le réglage du site l'emporte
  sur le réglage général, il faut fermer les deux (`distribution/exploiter.py`).
- Caddy applique les blocs `handle` avant `respond` : un chemin à refuser va dans son propre `handle`.
- Odoo exécute les tâches planifiées de toutes les bases du serveur, `--db-filter` n'y change rien :
  il faut `--database` pour qu'une copie restée à côté ne fasse rien.
- `odoo db duplicate` réinitialise l'identifiant de la base et son adresse publique : pour une copie de
  secours, copier la base et les pièces jointes telles quelles.
- Un menu masqué ne ferme pas les données : un droit d'accès se vérifie en allant à l'adresse directe.
  `sale_project` donne à tout utilisateur de Projet la lecture de tous les bons de vente.
- Essayer chaque rôle en ouvrant vraiment les fiches : le bouton « Abonnements » de `subscription_oca`,
  sans groupe, empêchait d'ouvrir un contact sans droit de vente.
- Un module qui lit ses réglages dans le fichier de configuration d'Odoo n'est utilisable que si
  l'installation livrée permet de le compléter.
- `actions/upload-pages-artifact` écarte les fichiers cachés depuis la version 4 : sans
  `include-hidden-files`, `.well-known/security.txt` disparaîtrait du site.
- Une commande de retour arrière doit être essayée sur un échec : la première ne pouvait pas marcher,
  la clé qui ouvre les sauvegardes n'étant pas sur le serveur.
- Avant de chercher ailleurs ou d'inventer, regarder comment l'instance de LFM a réglé le problème :
  le plan comptable des associations y existait déjà.
- Odoo sert à toute catégorie d'articles le compte de produit par défaut de la société : un champ
  « jamais vide » ne veut pas dire « choisi par quelqu'un ».

- Sous Windows, `git archive` applique `core.autocrlf` : extraire en LF, sinon Prettier rejette tout.

- « Reprendre le système » d'un autre site ne veut pas dire copier son contenu : relire le rendu.
- Un seul workflow de déploiement GitHub Pages par dépôt.
- GitHub Pages ignore `_headers` et `.htaccess`.
- Vérifier un site avec plusieurs `User-Agent` : un navigateur qui répond 200 ne prouve rien pour les robots.
- Une affirmation de succès dans un message de commit se vérifie avec `gh run list` et une requête sur le site.
- Une mesure qui ne montre plus un défaut ne prouve rien sans témoin : refaire la même mesure sans le correctif.
- `python -m http.server` coupe des connexions sous charge : ne pas en déduire une erreur du site.
- Le dépôt est en fins de ligne LF (`eol=lf`) : ne pas convertir en CRLF.
- Un export local ne vaut pas le site en ligne : l’ordre d’arrivée des fichiers change, mesurer les deux.
- Tant qu’un dossier est suivi par le dépôt parent, un `.git` à l’intérieur ne suffit pas : un commit
  lancé depuis l’éditeur peut partir dans le mauvais dépôt.
- `web_seo/` est un sous-module : pousser son commit d’abord, puis commiter le pointeur, qui publie.
- Précharger une police ne garantit pas qu’elle arrive avant le premier affichage : tester en retardant
  les polices, et donner au repli la même largeur.
- Une phrase assemblée en JSX avec des variables est découpée en plusieurs nœuds de texte, qui
  bougent à l’arrivée des polices : la produire d’un seul bloc (gabarit de chaîne).
- En test automatisé, laisser passer une image après un défilement par script avant de cliquer : sinon
  le routeur n’a pas vu le défilement et le retour arrière semble cassé (fausse alerte).
- Apparition au défilement : ne masquer qu’après le chargement et seulement sous l’écran, et couper
  les `transition` pendant l’animation, car une transition l’emporte sur une animation.
- Changer la taille d’un titre peut recréer un décalage à l’arrivée des polices, que l’équilibrage des
  lignes (`text-balance`) amplifie : remesurer à plusieurs largeurs.
- Avant de retirer une dépendance, chercher son import et non son appel : une recherche de `toast(`
  ratait `toast.success(`, et le formulaire de contact aurait perdu ses messages.
- L’image officielle `odoo:19.0` ne contient pas la bibliothèque Python `packaging` : un module qui
  déclare une version de bibliothèque (`sentry`) ne s’y installe pas, avec un message générique.
  Lire la trace complète, pas seulement le journal d’erreurs d’Odoo.
- OCNP est destiné à toute association : aucun service propre à La Famille Maghen, ni son adresse,
  même par défaut. `python scripts/verifier_generique.py` le contrôle en partie ; relire ce qui est
  repris de l’instance interne.
- Odoo signe le destinataire d’un formulaire côté serveur : changer la valeur pré-remplie ne suffit
  pas, l’envoi est alors refusé sans message visible. Toujours envoyer un message réel pour vérifier.
- Les valeurs d’exemple sont les vraies informations publiques de LFM, mais en base : aucun gabarit
  ne les recopie, l’association les remplace et le site suit.
- Sous Git Bash, `--test-tags /module` est transformé en chemin Windows : aucun test ne tourne et le
  code de sortie reste 0. Mettre `MSYS_NO_PATHCONV=1` et vérifier le nombre de tests joués.
- Un crochet Git créé sous Windows n'a pas le droit d'exécution : le poser dans l'index
  (`git add --chmod=+x`), sinon Linux l'ignore sans bloquer. Et forcer ses fins de ligne en LF.
- Un bouton « Enregistrer » qui ne fait rien : chercher la notification, elle disparaît vite. Le champ
  en cause peut appartenir à un autre onglet des paramètres que celui qu'on modifie.
- Des scénarios joués depuis le code ne passent pas par les écrans : ils n'avaient vu aucun des
  blocages que les guides ont révélés.
- Un rôle donné depuis `odoo shell` n'est pas signalé au serveur en marche : les menus ne changent
  qu'après son redémarrage. Donné depuis l'écran, il agit tout de suite.
- L'import d'un relevé est refusé tant que le numéro de compte du journal de banque n'est pas celui
  du fichier, avec un message resté en anglais.
- Les états `mis_builder` : leur menu demande les fonctions comptables complètes (rôle « Trésorier »),
  et leur création demande en plus le niveau « Administrateur » de la comptabilité.
- La vérification joue les tests sur une base créée en français, où l'anglais est inactif. Un test
  qui attend un texte anglais force `lang="en_US"` ; s'il modifie un champ traduit, il l'écrit aussi
  dans chaque langue installée.
- Une bibliothèque Python dont le nom d'import diffère (`pdfminer.six` s'importe `pdfminer`) doit
  être déclarée dans `IMPORTS` de `distribution/tester_installation.py` : sinon le module est classé
  « non testé », sans que l'essai échoue. Lire la ligne « non testés » à la fin.
- `scripts/preuves_site.py` ne met à jour que les parcours du site : après des essais, relire aussi le
  catalogue (`feature-catalog.ts`) et la liste « Pas encore essayé » (`etat-des-fonctions.tsx`).
- Un module installé par un processus à part, serveur en marche : ses tâches planifiées peuvent
  échouer (« has no attribute ») jusqu'au redémarrage du serveur.
- Un paramètre système saisi à l'écran s'enregistre dès qu'on quitte la ligne : le ressaisir donne
  « La clé doit être unique ».
- Import CSV d'un relevé à colonnes Débit et Crédit : sans la case « Inverse sign of amount », les
  signes sont inversés, sans aucun message.
- Un CSV, un TXT ou un XLSX sans colonne de numéro d'opération, importé deux fois, double les lignes.
- Juste après `docker compose up`, Odoo n'écoute pas encore : la première requête échoue aussitôt.
  `installer_essai.py` attend donc que la page de connexion réponde avant d'annoncer la base prête.
- Un ordinateur en veille suspend Docker : une page qui met plusieurs minutes à répondre, pour
  quelques secondes de calcul, peut ne venir que de là.
- `tester_installation.py` efface la base `ocnp_complet` à chaque essai, sans rien demander.
- Avec plusieurs bases sur le serveur, `/web/login?db=…` redirige d'abord en posant un cookie : un
  contrôle qui n'en garde pas tourne en rond. Essayé avec une seule base, le script d'installation
  passait ; il a échoué sur GitHub, où il y en a plusieurs.
- Le module OCA de lecture XLSX transforme chaque cellule en texte à la notation Python : avec la
  virgule française, les montants sont multipliés par 10, sans message ; une cellule vide devient
  « None ». Essayer un nouveau format avec des montants à décimales et comparer les totaux.
- Avec `base_user_role`, un rôle remplace les droits de la personne, et retirer son dernier rôle les
  lui retire tous, accès ordinaire compris. Ne pas en donner à l'administrateur ni à un compte
  portail.
- Un compte portail ne peut pas être « assigné » à une mission : il la voit s'il en est abonné.
  Ajouter un abonné à l'écran est refusé si l'auteur n'a pas d'adresse e-mail.
- Essayer aussi les écrans du portail : un module qui ajoute un champ à une vue interne peut casser
  la vue partagée, et aucun test des comptes internes ne le voit.
- Avant d'écrire un correctif pour un module OCA, chercher s'il existe déjà en amont : il suffit
  souvent de mettre à jour le commit verrouillé.
- Un module peut fournir avec son propre `.po` les traductions qui manquent à un autre (champs, vues,
  textes du navigateur). Il ne peut ni remplacer une traduction fausse (il faut un crochet ou le
  serveur), ni traduire les messages écrits en Python.
- La pièce jointe d’un champ binaire porte le nom du champ, et les recherches ordinaires l’écartent :
  pour vérifier un envoi, regarder le courriel préparé, pas la fiche.
- Sous Windows (`core.autocrlf`), la copie de travail est en CRLF alors que le dépôt est en LF :
  contrôler le style sur des copies converties, sinon chaque fichier paraît à corriger.
- Une traduction ne se vérifie pas en comptant les lignes : la charger et lire les libellés.
- Avant de proposer un correctif à l'OCA, lire ses demandes ouvertes : plusieurs de nos défauts y
  avaient déjà une réponse.
- Chercher « 0 failed » dans un journal accepte aussi « 10 failed » : exiger qu'aucun chiffre ne précède,
  et contrôler aussi le code de sortie (`distribution/verifier_installation.py`).
- Un commit verrouillé ne reçoit aucun correctif. Lancer `python scripts/veille_verrou.py`
  régulièrement, et lire d'abord les nouveautés des modules qui touchent aux droits, au portail ou à
  la signature. Ensuite rejouer les écrans concernés : les tests seuls ne suffisent pas.
- Jouer un parcours jusqu’à l’écran de remerciement ne suffit pas : regarder ensuite ce que la gestion a
  enregistré. Le don en ligne réussissait à l’écran et manquait à la fois la recette et le donateur.
- Des tests de l’OCA peuvent échouer seulement quand tous les modules sont installés ensemble (ici, un
  test d’`auditlog`) : les relancer seuls avant de conclure à un défaut.
- Tester les modules de l’OCA demande un plan comptable : sans lui, des échecs viennent de la base.
- L’étiquette `odoo:19.0` présente sur le poste peut être plus récente que l’image figée de la
  distribution, et son code différer : lire le code dans `odoo:19.0-20260908`.
- Une commande créée en gestion demande une signature et ne se confirme pas au paiement ; une commande
  de la boutique n’en demande pas. Un test de paiement doit imiter la bonne.
- Une valeur vide passée à la création remplace celle qu’Odoo aurait calculée : une écriture créée avec
  une affectation analytique vide ignore les règles de répartition. Ne transmettre la clé que remplie.
- Un module qui ajoute un menu s'essaie avec un compte non administrateur : un responsable de la
  facturation ne pouvait pas enregistrer une affectation de don (champ « Plan » obligatoire, liste des
  plans interdite), alors que les essais et l'administrateur passaient.
- Deux dossiers de modules montés ensemble : à nom égal, le premier l’emporte sans rien dire. Des tests
  ont réussi sur un ancien brouillon. Retirer les copies de travail avant de juger un module, et vérifier
  que le nombre de tests joués est celui attendu.
- En héritant un gabarit, `hasclass()` ne voit pas une classe écrite par `t-attf-class` : s’accrocher à
  une classe fixe.
- La CLI Stripe relaie les notifications dans la version d’API du compte, pas dans celle qu’Odoo
  demande pour le webhook qu’il crée (`2019-05-16`). Le 500 sur `charge.refunded` venait de là : lire
  l’objet dans les deux versions a tranché, sans toucher à Odoo.
