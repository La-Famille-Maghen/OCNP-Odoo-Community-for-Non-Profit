# Audit du site ocnp.maghen.org

Audit du 23/12/2026, sur la version en ligne (déploiement du commit `05cc385`).
État des corrections : voir « Suivi ».

## En bref

La base technique est saine. Les gains les plus importants sont désormais ailleurs : un défaut de
navigation, des mentions obligatoires incomplètes, un message trop défensif et l'absence d'images du
logiciel.

| Ce qui va bien | Mesure |
|---|---|
| Lighthouse mobile, 21 pages | Performances 92 à 98, SEO 100, bonnes pratiques 100 |
| Accessibilité Lighthouse | 100 sur 18 pages, 96 sur l'accueil, `/projet` et `/contribuer` |
| Vie privée | Aucune requête vers un tiers, aucun cookie, aucun stockage local |
| Robustesse | Aucune erreur console, aucun débordement horizontal jusqu'à 320 px |
| Liens | Aucun lien interne cassé, 38 liens externes joignables |
| Clavier | Lien d'évitement et contour de focus visibles |

## Suivi

**Lot A publié et contrôlé en ligne le 23/12/2026** (points 1, 3, 4, 10, 11, 12).

| Mesure sur l'accueil (Lighthouse, export servi en local) | Sans préchargement des polices | Avec |
|---|---|---|
| Décalage à l'affichage, ordinateur | 0,160 | 0,000 |
| Décalage à l'affichage, mobile | 0,145 | 0,000 |
| Premier affichage (FCP), mobile | 2,72 s | 2,27 s |

- Accessibilité 100 sur les cinq pages repassées dans Lighthouse ; aucune anomalie axe-core sur les
  21 pages à 360 et 1366 px ; plus de texte sous 12 px.
- Image d'accueil : 25 Ko en 640 px et 46 Ko en 960 px, au lieu de 146 Ko.
- En ligne (Lighthouse) : accueil sur ordinateur 100 en performances et en accessibilité, décalage nul
  sur trois passages ; cinq pages sur mobile à 96 ou 97, accessibilité 100, décalage nul, LCP de 2,22 à
  2,46 s (sous le seuil de 2,5 s, contre environ 3 s sur l'export local).
- Limite constatée : en test sur connexion ralentie, les polices arrivent après le premier affichage et
  le titre de l'accueil bougeait encore sur ordinateur (0,14, bug B9).
- B9 corrigé, publié et vérifié en ligne le 23/12/2026 : polices de repli à la même largeur. Polices
  retardées, sur 21 largeurs d'accueil, le pire décalage passe de 0,159 en local avant correction à
  0,092 en ligne ; au-dessus de 0,1 : de 6 largeurs à aucune. Sur les 21 pages, maximum 0,094 et aucun
  titre ne change de hauteur.
- Lighthouse en ligne après publication : accueil sur ordinateur 100 partout (trois passages) ; mobile
  96 à 97 en performances, 100 ailleurs, décalage nul. Les deux pages légales : 100 sur ordinateur, 97
  en performances sur mobile.
- Point 2 publié le 23/12/2026, texte à valider par LFM : hébergeur et adresse ; responsable, base
  légale, durée de 3 ans, destinataires, transferts, droits et CNIL. GitHub ne publie pas de numéro de
  téléphone, la page le dit.
- Point 5 fait le 23/12/2026 : description, adresse du site, sujets et quatre tickets (#1 à #4) sur
  GitHub ; modèles de tickets et de demande de fusion dans `.github/`. La page « Contribuer » renvoie
  aux tickets (publié et vérifié en ligne le 23/12/2026).
- Point 6, décision de LFM du 23/12/2026 : nom conservé, avec le second nom « Outil Collaboratif Numérique Partagé »,
  basé sur Odoo Community 19.
- Lot C, partie code (publié et vérifié en ligne le 23/12/2026). Catalogue en tête de page, cartes repliées et groupées
  par domaine : sur mobile, la recherche passe de 2 598 à 501 px et la page de 32 659 à 12 196 px.
  Bandeau sur une ligne de 320 à 1366 px, bouton d’action de l’accueil visible à 360 × 640, « 2027 »
  deux fois sur l’accueil. Le bouton d’animation a une icône de pause et reste dans l’en-tête : avec
  les animations ajoutées depuis, il doit rester facile à trouver. Textes des pages éditoriales : un
  exemple attend la validation de LFM.
- Lot E (publié et vérifié en ligne le 23/12/2026). Retirés : 46 composants d’interface, 46 paquets directs ou leurs
  dépendances devenus inutiles (le verrou passe de 575 à 400 paquets, sans nouvelle version), la
  configuration de construction d’origine et `react-query`. Titres et descriptions séparés du texte des
  pages : le JavaScript de l’accueil passe de 181 à 154 Ko compressés, la feuille de style de 113 à
  62 Ko. Ajoutés : icônes, logo et profils de l’association dans les données structurées, fil d’Ariane
  à noms courts, lien de signalement privé sur la page « Sécurité ». Les 33 erreurs de type sont
  corrigées et `tsc` rejoint la vérification. Contrôle : texte et affichage identiques au pixel près
  sur les 22 pages à 390 et 1366 px, sauf « Sécurité ».
- Lot D, première partie (préparée le 24/12/2026, à publier). Section « Aperçu » sur l'accueil :
  quatre écrans de la base d'exemple (dons et cotisations, missions bénévoles, événements,
  subventions), 146 Ko en 1280 px et 52 Ko en 640 px, chargés au défilement. Contrôle à 390 et
  1366 px : aucune anomalie axe-core, décalage nul. Publiée et vérifiée en ligne le 24/12/2026
  (Lighthouse : 96 sur mobile, 100 sur ordinateur).
- Lot D, seconde partie. Page « Où en est chaque fonction » : résultats datés de l’essai sur base
  vierge, produits par `scripts/preuves_site.py`, réserves et liste de ce qui n’a pas été essayé.
  Publiée et vérifiée en ligne le 24/12/2026 : à 390 et 1366 px, aucune anomalie axe-core, décalage
  nul ; Lighthouse 98, 100, 100, 100 sur mobile et 100 partout sur ordinateur.
- Restent ouverts : le lien `maghen.fr` ou `maghen.org` (question à LFM, point 10), la déclaration
  d'accessibilité, les menus de l'en-tête sans JavaScript (point 11).

## Priorités

P1 : défaut avéré ou obligation. P2 : qualité perçue. P3 : entretien.
« Qui » : **Code** (réalisable dans le dépôt) ou **LFM** (décision, information ou réglage de compte).

| # | Priorité | Constat | Effort | Qui |
|---|---|---|---|---|
| 1 | P1 | Un lien direct vers une section reste en haut de page | Faible | Code |
| 2 | P1 | Mentions légales et confidentialité incomplètes | Faible | LFM puis code |
| 3 | P1 | « Sans licence OCNP » sur l'accueil se comprend à contresens | Faible | Code |
| 4 | P1 | Le formulaire de contact échoue sans logiciel de messagerie | Faible | Code |
| 5 | P1 | Le dépôt GitHub n'est pas prêt à recevoir des contributeurs | Faible | LFM |
| 6 | P1 | Le nom contient la marque « Odoo » : autorisation non établie | À évaluer | LFM |
| 7 | P2 | Aucune capture du logiciel | Moyen | LFM puis code |
| 8 | P2 | Ton très défensif, état du projet répété | Moyen | Code, validation LFM |
| 9 | P2 | Catalogue très long sur mobile (44 écrans) | Moyen | Code |
| 10 | P2 | Contradictions et notes internes dans les textes | Faible | Code |
| 11 | P2 | Accessibilité : contraste et six points de navigation | Faible | Code |
| 12 | P2 | Accueil qui bouge au chargement, image principale surdimensionnée | Faible | Code |
| 13 | P3 | Contenu de toutes les pages éditoriales chargé partout | Moyen | Code |
| 14 | P3 | Code et dépendances hérités de l’outil d’origine | Moyen | Code |
| 15 | P3 | Données structurées, icônes, durcissement | Faible | Code et LFM |

## P1 — À corriger en premier

### 1. Liens directs vers une section

Ouvrir `/fonctionnalites/dons-adhesions/#pistes`, `/association/#repères` ou `/securite/#signalement`
laisse le visiteur en haut ou presque. Tout lien partagé vers une section est concerné. Sans
JavaScript, le navigateur arrive au bon endroit ; les clics dans le sommaire fonctionnent aussi.

- **Cause** : le défilement forcé à l'ouverture, ligne 130 de
  [__root.tsx](https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit_web_seo/blob/main/src/routes/__root.tsx).
- **Correctif** : supprimer cet effet ; le routeur gère déjà le défilement.
- **Vérifié** sur une copie locale : les trois ancres arrivent sur leur section, la navigation revient
  toujours en haut et le bouton « Retour » retrouve la position.
- **Reste** : `/fonctionnalites/#catalogue` échoue encore après ce correctif, pour une cause non
  identifiée. Aucun lien du site ne l'utilise.

### 2. Mentions légales et confidentialité

- **Hébergeur** : la page indique seulement « GitHub Pages ». La
  [fiche service-public](https://entreprendre.service-public.gouv.fr/vosdroits/F37351) demande le nom,
  l'adresse et le numéro de téléphone de l'hébergeur (fiche rédigée pour les professionnels).
- **Confidentialité** : au regard de
  l'[article 13 du RGPD](https://www.cnil.fr/fr/reglement-europeen-protection-donnees/chapitre3#Article13),
  il manque la base légale, une durée de conservation chiffrée (la page dit seulement « adaptée »), les
  destinataires, les transferts hors Union européenne, la liste des droits et la réclamation auprès de
  la CNIL.

Décisions à prendre par LFM : durée de conservation des courriels et prestataires à citer. Ce constat
n'est pas un avis juridique.

### 3. « Sans licence OCNP »

La formule, ligne 99 de [index.tsx](https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit_web_seo/blob/main/src/routes/index.tsx), veut dire « sans redevance ».
On peut la lire « sans licence », alors que la licence est justement à l'étude. Proposition :
« Sans redevance de licence ».

### 4. Formulaire de contact

Il ouvre un lien `mailto`. Sans logiciel de messagerie configuré (cas courant avec une messagerie
dans le navigateur), il ne se passe souvent rien, alors qu'un message annonce « Votre messagerie va
s'ouvrir ».

- Ajouter « Copier le message » à côté de « Préparer l'e-mail », et dire quoi faire si rien ne s'ouvre.
- Un message très long risque aussi d'être tronqué par certains logiciels (non testé).

### 5. Dépôt GitHub

La page « Contribuer » invite à examiner « une mission ou une issue ». Or le dépôt n'a aucune issue ouverte,
aucun modèle d'issue ou de demande de fusion, aucun sujet (*topic*), pas d'adresse du site dans la
fiche, Discussions désactivées.

- Renseigner l'adresse `https://ocnp.maghen.org` et les sujets (`odoo`, `association`, `erp`,
  `non-profit`, `france`).
- Créer les quatre issues des lots A à D, déjà décrits sur la page « Contribuer ».

### 6. Marque « Odoo »

Le nom complet est « Odoo Community For Non Profit ». La
[page de marque d'Odoo](https://www.odoo.com/page/brand-assets) règle l'écriture du mot et l'usage des
logos. Aucune autorisation ni interdiction concernant le nom d'un projet tiers n'y a été trouvée (page
lue en partie). La mention d'indépendance, déjà en pied de page, ne règle pas la question à elle seule.

Avant la première sortie : demander une réponse écrite à Odoo S.A. ou à un conseil en propriété
intellectuelle. Solution de repli : « OCNP » seul comme nom, « basé sur Odoo Community » comme
description.

## P2 — Qualité perçue

### 7. Montrer le logiciel

Le site de présentation d'un logiciel ne contient aucune capture d'écran ; le schéma de l'accueil
précise même qu'il n'en est pas une. C'est sans doute ce qui manque le plus à un responsable
associatif. Quatre ou cinq écrans (don, adhésion, mission bénévole, événement, tableau de bord), avec
les données publiques de LFM et des personnes fictives, changeraient la lecture du site.

### 8. Ton et répétitions

- Environ 18 % des phrases contiennent une réserve ou une négation (139 sur 761, repérage
  automatique par mots-clés), 34 % sur « Dons et adhésions ».
- L'accueil cite « 2027 » cinq fois.
- Proposition : un seul encart « État du projet » par page, chaque section commençant par ce qu'OCNP
  veut apporter, et les limites regroupées en fin de page. La transparence reste entière.
- Sur un mobile de 360 × 640, le bandeau et l'en-tête occupent environ 160 px et aucun bouton d'action
  n'est visible au premier écran. Réduire le bandeau à une ligne.
- Le bouton « étincelles » de l'en-tête met les animations en pause : son icône ne le dit pas et il
  prend une place de choix sur mobile. Le placer en pied de page.

### 9. Catalogue

Sur mobile, `/fonctionnalites/` mesure environ 32 500 px, dont 26 000 pour les 55 cartes. Le champ de
recherche n'apparaît qu'à 2 600 px (1 580 px sur ordinateur).

- Placer la recherche et les filtres en tête de page.
- Afficher des cartes repliées (titre et origine), détail à la demande.
- Grouper par domaine, avec des raccourcis.

### 10. Cohérence des textes

| Constat | Où | Proposition |
|---|---|---|
| « 3 socles » alors que le catalogue distingue quatre origines depuis l'ajout des modules tiers | [index.tsx](https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit_web_seo/blob/main/src/routes/index.tsx), ligne 141 | « 4 niveaux », comme sur « Architecture » |
| « neuf besoins étudiés » ; la même page parle de « cinq domaines » | [editorial-pages.ts](https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit_web_seo/blob/main/src/lib/editorial-pages.ts), ligne 653 | « les cinq domaines » |
| « La demande envisagée via GitHub for Nonprofits », « sans nuire aux lots A, B et D » | [contribuer.tsx](https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit_web_seo/blob/main/src/routes/contribuer.tsx) | Retirer le vocabulaire interne |
| « Préparer ma candidature » pour une contribution bénévole | idem | « Proposer mon aide » |
| La gouvernance annonce une licence GPL-3.0, la FAQ dit qu'elle sera indiquée plus tard | `/gouvernance`, `/faq` | Une même phrase : fichier actuel GPL-3.0, choix définitif à venir |
| Sigles DINIS, DRH, DAJCP, DAF, DRIDP non développés | `/association` | Les développer |

Question pour LFM : le site renvoie vers `maghen.fr` pour l'association et ses projets, alors que le
domaine principal est `maghen.org`. Est-ce voulu ?

### 11. Accessibilité

Contrôle axe-core sur les 22 pages, à 360 et 1366 px, complété au clavier.

| Constat | Portée | Correctif |
|---|---|---|
| Surtitres magenta : contraste 3,99 pour 4,5 requis | Accueil, `/projet`, `/contribuer` | Utiliser le prune de la charte pour les petits textes |
| Le nom accessible du logo de pied de page ne reprend pas son texte visible | Toutes les pages | Retirer l'`aria-label` de ce lien |
| Bandeau hors de toute zone repère | Toutes les pages | Le placer dans l'en-tête |
| La touche Échap ne ferme pas le menu mobile | Mobile | Étendre la gestion existante |
| Le menu déroulant reste ouvert quand on le quitte au clavier | Ordinateur | Le fermer à la perte du focus |
| Le focus reste sur le document après un changement de page | Toutes les pages | Le placer sur le contenu principal |
| Textes de 9,9 à 10,9 px | FAQ, catalogue | 12 px au minimum |

Sans JavaScript, les textes restent lisibles et le pied de page permet de naviguer, mais les menus de
l'en-tête ne s'ouvrent pas.

Aucune déclaration d'accessibilité n'existe. Une courte page indiquant ce qui a été contrôlé, les
limites connues et comment signaler un obstacle serait cohérente avec le projet.

### 12. Affichage

- **Décalage sur ordinateur** : CLS de 0,160 sur l'accueil (seuil recommandé : 0,1), dû à l'arrivée
  des polices. Précharger les deux polices latines, ou ajuster la police de repli.
- **Image principale** : 1472 px de large (146 Ko) affichée sur 370 px en mobile. Proposer plusieurs
  tailles (`srcset`) ; Lighthouse estime le gain à 140 Ko.

## P3 — Entretien

### 13. Poids du JavaScript

Toutes les pages téléchargent le texte de toutes les pages éditoriales (62 Ko, 19 Ko compressés), car
leurs titres et descriptions viennent du même fichier. Le fichier principal pèse 146 Ko compressés,
dont environ la moitié n'est pas utilisée au premier affichage de l'accueil. Séparer les métadonnées
des contenus et retirer `react-query`, qui ne charge aucune donnée.

### 14. Héritage de l’outil de conception d’origine

Le pied de page invite à lire le code du site, qui contient encore :

- 45 composants d'interface sur 46 non utilisés, et près de 40 dépendances importées seulement par eux
  ou nulle part ;
- des données inutilisées (`features`, neuf entrées) ;
- des fichiers et du code propres à cet outil : rapport d'erreurs, téléchargement de secours,
  consignes et feuille de route dépassées.

### 15. Référencement et durcissement

- Données structurées : ajouter le logo et les profils (`sameAs`) de l'association ; le fil d'Ariane
  utilise les titres longs et saute le niveau « Fonctionnalités ».
- Ajouter `apple-touch-icon.png` et `favicon.ico` (tous deux en 404).
- Vérifier le domaine `maghen.org` dans les réglages Pages de l'organisation GitHub (protection des
  sous-domaines).
- La page « Sécurité » peut pointer vers le signalement privé de vulnérabilité de GitHub, déjà activé.
- GitHub Pages ne permet ni en-têtes de sécurité (CSP, HSTS) ni cache long (10 minutes). Un relais
  placé devant le site le permettrait, au prix d'un intermédiaire de plus à déclarer. Peu utile pour un
  site sans compte ni saisie envoyée à un serveur.
- Le site ne ressort pas encore dans une recherche web, ce qui est normal après un jour. Après la
  déclaration à la Search Console : liens depuis `maghen.org`, `maghen.fr`, la fiche HelloAsso de
  l'association et le dépôt GitHub.

## Propositions

Au-delà des corrections, par ordre d'intérêt :

1. **Remplacer les « sous réserve » par des preuves.** Une page « Où en est chaque fonction »,
   produite par le script d'inventaire : modules installés sur base vierge, testés, documentés, avec la
   date. Un compteur qui avance donne envie de suivre et d'aider, là où les réserves découragent. C'est
   le prolongement du « badge de preuve » déjà noté dans [TODO.md](../TODO.md).
2. **« Mon association en trois questions »** (préparée le 24/12/2026, à publier : `/par-ou-commencer/`). Taille, activités, besoins : la page sélectionne les
   familles du catalogue, indique leur état et donne un lien à partager avec son bureau. Tout se passe
   dans le navigateur, à partir des données existantes (déjà envisagé dans TODO.md sous le nom
   « Vos besoins »).
3. **Être prévenu de la sortie**, sans collecter d'adresse : page d'actualités avec flux Atom et lien
   vers le suivi des versions GitHub.
4. **Appel aux associations pilotes** sur sa propre page : profil recherché, ce qui est demandé, ce
   que l'association reçoit.
5. **Une page en anglais** pour les contributeurs de l'OCA, liée aux modules `maghen_*`.

## Plan proposé

| Lot | Contenu | Dépend de |
|---|---|---|
| A. Corrections rapides | Points 1, 3, 4, 10, 11, 12 | Rien |
| B. Conformité et ouverture | Points 2, 5, 6, licence | Décisions LFM |
| C. Lisibilité | Points 8 et 9 | Validation des textes |
| D. Preuve par l'image | Point 7, proposition 1 | Instance de test, base vierge |
| E. Entretien | Points 13, 14, 15 | Lot A |

## Méthode et limites

- Relevé automatique des 22 pages (métadonnées, titres, liens, poids, textes).
- Lighthouse 12 : 22 pages en mobile et 3 en ordinateur, **un seul passage** par page, depuis un seul
  poste. Les scores peuvent varier de quelques points.
- axe-core 4.14.1 et essais au clavier dans Chrome sans fenêtre ; captures de 8 pages en deux tailles,
  dont une partie examinée à l'œil.
- Lecture des textes et du code source.

Non couverts : appareils réels, Safari et Firefox, lecteur d'écran, essais avec des utilisateurs,
données de fréquentation (aucune mesure d'audience), Search Console, avis juridique.

## Annexe — Lighthouse mobile

LCP en secondes. Seuils recommandés : LCP 2,5 s, CLS 0,1.

| Page | Perf. | Access. | Bonnes pratiques | SEO | LCP | CLS |
|---|---|---|---|---|---|---|
| `/` | 92 | 96 | 100 | 100 | 3,0 | 0,000 |
| `/architecture/` | 96 | 100 | 100 | 100 | 2,3 | 0,014 |
| `/association/` | 98 | 100 | 100 | 100 | 1,9 | 0,000 |
| `/autres-projets/` | 96 | 100 | 100 | 100 | 2,4 | 0,000 |
| `/confidentialite/` | 96 | 100 | 100 | 100 | 2,2 | 0,026 |
| `/contact/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/contribuer/` | 96 | 96 | 100 | 100 | 2,3 | 0,000 |
| `/documentation/` | 96 | 100 | 100 | 100 | 2,3 | 0,001 |
| `/faq/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/feuille-de-route/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/fonctionnalites/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/fonctionnalites/benevolat-stages/` | 96 | 100 | 100 | 100 | 2,3 | 0,003 |
| `/fonctionnalites/dons-adhesions/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/fonctionnalites/evenements-boutique/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/fonctionnalites/finance-documents/` | 96 | 100 | 100 | 100 | 2,4 | 0,000 |
| `/fonctionnalites/subventions-partenariats/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/gouvernance/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/mentions-legales/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/projet/` | 95 | 96 | 100 | 100 | 2,4 | 0,000 |
| `/ressources/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/securite/` | 96 | 100 | 100 | 100 | 2,3 | 0,000 |
| `/404.html` | 96 | 100 | 100 | 66 | 2,3 | 0,042 |
| `/` (ordinateur) | 93 | 96 | 100 | 100 | 0,7 | 0,160 |
| `/fonctionnalites/` (ordinateur) | 100 | 100 | 100 | 100 | 0,5 | 0,004 |
| `/faq/` (ordinateur) | 100 | 100 | 100 | 100 | 0,5 | 0,003 |

La page 404 est volontairement exclue de l'indexation, d'où son score SEO.
