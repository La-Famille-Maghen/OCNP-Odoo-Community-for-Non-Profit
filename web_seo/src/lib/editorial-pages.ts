import type { EditorialPageContent } from "./content";

export const editorialPages = {
  association: {
    path: "/association",
    eyebrow: "La Famille Maghen",
    title: "Une association qui transforme les besoins en communs numériques.",
    description:
      "OCNP est porté par La Famille Maghen, association loi 1901 de l’Économie Sociale et Solidaire, au sein de son Laboratoire d’Innovation Familiale.",
    seoTitle: "La Famille Maghen — Porteuse du projet OCNP",
    seoDescription:
      "Découvrez La Famille Maghen, son Laboratoire d’Innovation Familiale, ses trois piliers, ses cinq divisions et les autres projets solidaires qui entourent OCNP.",
    sections: [
      {
        id: "mission",
        eyebrow: "Raison d’être",
        title: "Solidarité, travail et développement.",
        intro:
          "La Famille Maghen part de situations concrètes : une démarche difficile, un isolement, un manque d’accès aux outils ou une organisation à structurer.",
        cards: [
          {
            tag: "01",
            title: "Solidarité — agir avec",
            text: "Co-construire avec les personnes concernées plutôt que décider à leur place, puis leur donner les moyens d’agir.",
          },
          {
            tag: "02",
            title: "Travail — apprendre et transmettre",
            text: "Faire de la contribution un espace d’apprentissage, de dignité et de transmission entre générations et compétences.",
          },
          {
            tag: "03",
            title: "Développement — rendre autonome",
            text: "Transformer un effort ponctuel en ressources réutilisables, documentées et capables de durer.",
          },
        ],
        links: [
          { label: "Découvrir la mission de l’association", url: "https://maghen.fr/mission/" },
          { label: "Lire les trois piliers", url: "https://maghen.fr/piliers/" },
        ],
      },
      {
        id: "laboratoire",
        eyebrow: "Laboratoire d’Innovation Familiale",
        title: "Tester à petite échelle avant de partager.",
        paragraphs: [
          "Le Laboratoire d’Innovation Familiale est le cadre dans lequel La Famille Maghen conçoit ses réponses numériques. Une idée part d’un besoin, devient un outil testable, puis doit démontrer son utilité avant d’être diffusée plus largement.",
          "OCNP suit cette logique : la solution interne constitue une expérience de départ. Elle doit encore être nettoyée, reconstruite depuis ses sources, documentée et testée hors de l’association avant de devenir une distribution publique.",
        ],
        steps: [
          {
            title: "Observer",
            text: "Décrire les irritants, les personnes concernées et les pratiques existantes.",
          },
          {
            title: "Prototyper",
            text: "Choisir la réponse la plus simple et réutiliser les composants disponibles.",
          },
          {
            title: "Éprouver",
            text: "Tester les usages, mesurer les limites et corriger ce qui n’est pas compris.",
          },
          {
            title: "Transmettre",
            text: "Documenter les choix pour permettre la reprise, la contribution et l’autonomie.",
          },
        ],
      },
      {
        id: "organisation",
        eyebrow: "Organisation pluridisciplinaire",
        title: "Cinq divisions autour d’un même projet.",
        intro:
          "Un logiciel associatif ne relève pas seulement du développement. Les besoins métiers, la conformité, les finances et les relations avec les partenaires participent aux choix du projet.",
        cards: [
          {
            title: "DINIS",
            tag: "Ingénierie numérique et innovation sociale",
            text: "Infrastructure et cloud, développement, intelligence artificielle, UI/UX, qualité et gestion de projet informatique.",
          },
          {
            title: "DRH",
            tag: "Ressources humaines",
            text: "Talents, formation, relations sociales, juridique RH et qualité de vie au travail.",
          },
          {
            title: "DAJCP",
            tag: "Affaires juridiques, contentieux et partenariats",
            text: "Vie associative, contrats, partenariats, subventions, éthique et conformité RGPD.",
          },
          {
            title: "DAF",
            tag: "Administration et finances",
            text: "Comptabilité, fiscalité, budgets, trésorerie, financement, achats et logistique.",
          },
          {
            title: "DRIDP",
            tag: "Relations institutionnelles, donateurs et partenariats",
            text: "Relation donateurs, collecte, subventions publiques, entreprises, fondations et mécénat.",
          },
        ],
      },
      {
        id: "ecosysteme",
        eyebrow: "Écosystème de projets",
        title: "Des réponses distinctes, une méthode commune.",
        cards: [
          {
            title: "e-PhotoID Express",
            tag: "Accès aux démarches",
            text: "Un service solidaire d’aide à la production de photos d’identité, pensé pour réduire un obstacle concret dans les démarches administratives.",
          },
          {
            title: "Lien Social",
            tag: "Lutte contre l’isolement",
            text: "Un projet de mise en relation et de veille de proximité, centré sur les personnes vulnérables et les bénévoles.",
          },
          {
            title: "Afrik Digital",
            tag: "Solidarité internationale",
            text: "Un programme visant à lever des verrous financiers, juridiques et techniques pour l’entrepreneuriat numérique en Afrique.",
          },
          {
            title: "OCNP",
            tag: "Gestion associative",
            text: "Un environnement intégré fondé sur Odoo Community pour structurer les activités et préserver l’autonomie des associations.",
          },
        ],
        links: [
          { label: "Voir les projets de La Famille Maghen", url: "https://maghen.fr/projets/" },
          { label: "Visiter e-PhotoID Express", url: "https://e-photo-id-express.maghen.org/" },
        ],
      },
      {
        id: "repères",
        eyebrow: "Repères publics",
        title: "Une identité vérifiable.",
        table: {
          headers: ["Repère", "Information"],
          rows: [
            ["Forme", "Association loi 1901 à but non lucratif"],
            ["RNA", "W343027898"],
            ["SIREN", "883 931 222"],
            ["Siège", "3 B rue Brueys, 34000 Montpellier"],
            ["Adresse de gestion", "01 Parc de l’Étoile, 67100 Strasbourg"],
            ["Devise", "Unir pour bâtir, ensemble pour toujours."],
          ],
        },
        links: [
          {
            label: "Fiche data-asso",
            url: "https://www.data-asso.fr/annuaire/association/W343027898",
          },
          {
            label: "Annuaire des entreprises",
            url: "https://annuaire-entreprises.data.gouv.fr/entreprise/la-famille-maghen-883931222",
          },
          {
            label: "Mentions légales de l’association",
            url: "https://maghen.org/mentions-legales/",
          },
        ],
      },
    ],
    related: [
      {
        path: "/projet",
        title: "La genèse d’OCNP",
        text: "Comprendre le besoin interne à l’origine du projet.",
      },
      {
        path: "/gouvernance",
        title: "Gouvernance et licences",
        text: "Voir comment les orientations et contributions sont examinées.",
      },
      {
        path: "/contribuer",
        title: "Rejoindre une mission",
        text: "Découvrir les compétences utiles au projet.",
      },
    ],
  },

  architecture: {
    path: "/architecture",
    eyebrow: "Architecture et choix techniques",
    title: "Réutiliser le socle. Étendre sans fragiliser.",
    description:
      "OCNP privilégie le paramétrage et les modules existants pour construire une solution compréhensible, maintenable et indépendante des données internes de La Famille Maghen.",
    seoTitle: "Architecture OCNP — Odoo Community, OCA et extensions",
    seoDescription:
      "Comprenez l’architecture visée par OCNP : Odoo Community 19, absence de modification du cœur, modules OCA, dépendances et distribution reproductible.",
    sections: [
      {
        id: "priorites",
        eyebrow: "Règle de conception",
        title: "Quatre niveaux, dans un ordre précis.",
        intro:
          "Chaque besoin est d’abord comparé à ce qui existe déjà. Le développement spécifique n’est pas un point de départ : c’est le dernier recours.",
        steps: [
          {
            tag: "Niveau 1",
            title: "Odoo Community natif",
            text: "Paramétrer les fonctions officielles et réutiliser leurs mécanismes, y compris avec un vocabulaire associatif adapté.",
          },
          {
            tag: "Niveau 2",
            title: "Modules OCA",
            text: "Examiner les modules communautaires, leur branche 19.0, leurs mainteneurs, leurs tests, leurs licences et leurs dépendances.",
          },
          {
            tag: "Niveau 3",
            title: "Modules tiers vérifiés",
            text: "Ne retenir que des composants dont la licence, la qualité, la sécurité et la maintenance peuvent être examinées.",
          },
          {
            tag: "Niveau 4",
            title: "Développement spécifique",
            text: "Créer un module séparé uniquement pour un besoin indispensable non couvert, avec documentation et tests.",
          },
        ],
      },
      {
        id: "detournement",
        eyebrow: "Paramétrage assumé",
        title: "Parler associatif sans dénaturer l’outil.",
        paragraphs: [
          "Une fonction technique peut servir un usage différent de son intitulé initial. Un produit vendu en ligne pourrait, par exemple, porter le libellé « Don » ou « Cotisation annuelle » dans un parcours associatif.",
          "Ce détournement n’est acceptable que si tout le traitement reste cohérent : paiement, écritures, documents, droits, notifications, historique et limites. Le libellé ne doit jamais masquer le fonctionnement réel.",
        ],
        callout: {
          title: "Un exemple n’est pas une validation",
          text: "Les scénarios présentés sur ce site décrivent des pistes de conception. Ils ne confirment ni la disponibilité dans Community ni la réussite des tests dans OCNP.",
        },
      },
      {
        id: "coeur",
        eyebrow: "Maintien du socle",
        title: "Pas de patch du cœur Odoo.",
        bullets: [
          "Conserver le code officiel d’Odoo Community sans modification locale du noyau.",
          "Utiliser le paramétrage, l’héritage et les mécanismes d’extension prévus par Odoo.",
          "Isoler les adaptations dans des modules distincts et clairement identifiés.",
          "Recenser chaque dépendance, sa version, sa licence et son rôle fonctionnel.",
          "Tester les vues, données, intégrations et procédures après chaque changement de version.",
        ],
        paragraphs: [
          "Ne pas modifier le cœur réduit certains risques de maintenance, mais ne garantit pas la compatibilité de l’ensemble. Les modules complémentaires et les paramétrages doivent être testés comme un tout.",
        ],
      },
      {
        id: "community-enterprise",
        eyebrow: "Périmètre d’édition",
        title: "Community n’est pas Enterprise.",
        table: {
          headers: ["Question", "Réponse OCNP"],
          rows: [
            [
              "Une fonction documentée par Odoo est-elle forcément dans Community ?",
              "Non. L’édition et les dépendances doivent être vérifiées.",
            ],
            ["OCNP contient-il du code Enterprise ?", "Non, ce n’est pas le principe du projet."],
            [
              "Un module OCA est-il automatiquement compatible avec la version 19.0 ?",
              "Non. Sa branche, ses migrations et ses tests doivent être contrôlés.",
            ],
            [
              "Un module gratuit est-il forcément libre et maintenable ?",
              "Non. Licence, code, maintenance et sécurité restent à examiner.",
            ],
            [
              "Une compatibilité future est-elle promise ?",
              "Non, pas avant vérification effective sur la version concernée.",
            ],
          ],
        },
        links: [
          { label: "Documentation Odoo 19", url: "https://www.odoo.com/documentation/19.0/" },
          { label: "Odoo Community Association", url: "https://odoo-community.org/" },
        ],
      },
      {
        id: "distribution",
        eyebrow: "Construction publique",
        title: "Reconstruire proprement plutôt qu’anonymiser une base.",
        steps: [
          {
            title: "Inventorier",
            text: "Lister code, modules, thèmes, données, dépendances et droits associés.",
          },
          {
            title: "Isoler",
            text: "Séparer le paramétrage générique des éléments propres à l’instance interne.",
          },
          {
            title: "Reconstruire",
            text: "Installer depuis un environnement propre et des sources versionnées.",
          },
          {
            title: "Démontrer",
            text: "Proposer un module d’exemple facultatif : les données publiques de La Famille Maghen, avec des membres et des opérations fictifs.",
          },
          {
            title: "Contrôler",
            text: "Tester l’installation, la non-régression, la sécurité et l’absence de secrets.",
          },
        ],
        callout: {
          title: "La distribution n’est pas publiée",
          text: "Cette architecture décrit la cible. Le dépôt ne fournit pas encore une version complète, stable et prête à installer.",
        },
      },
    ],
    related: [
      {
        path: "/securite",
        title: "Sécurité et responsabilités",
        text: "Comprendre ce que l’auto-hébergement ne délègue pas.",
      },
      {
        path: "/documentation",
        title: "Documentation prévue",
        text: "Voir les guides nécessaires à une installation reproductible.",
      },
      {
        path: "/ressources",
        title: "Sources techniques",
        text: "Accéder aux documentations Odoo, OCA et OCNP.",
      },
    ],
  },

  securite: {
    path: "/securite",
    eyebrow: "Sécurité et données",
    title: "L’auto-hébergement donne le contrôle. Il exige aussi des responsabilités.",
    description:
      "OCNP vise une distribution sans données privées ni secrets. Chaque association reste responsable de la sécurité, des accès, des sauvegardes et des traitements de son installation.",
    seoTitle: "Sécurité OCNP — Données, hébergement et signalement",
    seoDescription:
      "Hébergement, droits d’accès, sauvegardes, RGPD, données d’exemple et signalement de vulnérabilités : découvrez les responsabilités liées à OCNP.",
    sections: [
      {
        id: "partage",
        eyebrow: "Responsabilité partagée",
        title: "Le projet documente. L’organisation exploite.",
        table: {
          headers: [
            "Sujet",
            "Ce que le projet peut fournir",
            "Ce qui reste à la charge de l’association",
          ],
          rows: [
            [
              "Infrastructure",
              "Des prérequis et une procédure à venir",
              "Choix du serveur, réseau, supervision et disponibilité",
            ],
            [
              "Accès",
              "Des recommandations de rôles",
              "Comptes, authentification, habilitations et revues",
            ],
            [
              "Mises à jour",
              "Des notes de version et consignes",
              "Planification, tests et application des correctifs",
            ],
            [
              "Sauvegardes",
              "Une méthode documentée",
              "Exécution, externalisation et tests de restauration",
            ],
            [
              "Données",
              "Un exemple facultatif, sans données privées",
              "Base légale, information, droits et durées de conservation",
            ],
            [
              "Conformité",
              "Des points de vigilance",
              "Validation par les professionnels compétents",
            ],
          ],
        },
      },
      {
        id: "depot",
        eyebrow: "Dépôt public",
        title: "Aucune donnée privée dans le code ou les exemples.",
        bullets: [
          "Dans les démonstrations, n’utiliser que des personnes et des opérations fictives ; seules les données publiques de La Famille Maghen servent d’association d’exemple.",
          "Ne jamais publier de mot de passe, jeton, clé privée, certificat ou information d’infrastructure sensible.",
          "Reproduire les anomalies avec un jeu minimal de données synthétiques.",
          "Contrôler les pièces jointes, exports, captures d’écran et journaux avant de les partager.",
          "Conserver les secrets dans les mécanismes prévus par l’environnement d’exploitation, jamais dans le dépôt.",
        ],
        callout: {
          title: "Une anonymisation manuelle ne suffit pas",
          text: "La distribution cible doit être reconstruite depuis le code et le paramétrage générique, avec une base de démonstration créée spécialement.",
        },
      },
      {
        id: "exploitation",
        eyebrow: "Hygiène d’exploitation",
        title: "Les contrôles qui font la différence au quotidien.",
        cards: [
          {
            title: "Moindre privilège",
            text: "Donner à chaque personne uniquement les droits nécessaires à son rôle et revoir les accès lors des départs.",
          },
          {
            title: "Connexions protégées",
            text: "Utiliser HTTPS, administrer les accès avec prudence et renforcer l’authentification selon le contexte.",
          },
          {
            title: "Correctifs suivis",
            text: "Surveiller les versions et vulnérabilités, tester puis appliquer les mises à jour dans un délai adapté au risque.",
          },
          {
            title: "Journaux maîtrisés",
            text: "Conserver les informations utiles au diagnostic sans exposer inutilement des données personnelles ou secrètes.",
          },
        ],
      },
      {
        id: "sauvegardes",
        eyebrow: "Continuité",
        title: "Une sauvegarde n’est utile que si elle restaure.",
        steps: [
          {
            title: "Définir",
            text: "Identifier les données et fichiers indispensables, la fréquence et la durée de conservation.",
          },
          {
            title: "Séparer",
            text: "Conserver une copie indépendante de l’instance et protéger son accès.",
          },
          {
            title: "Chiffrer",
            text: "Protéger les sauvegardes selon leur contenu et leur lieu de stockage.",
          },
          {
            title: "Restaurer",
            text: "Tester régulièrement une restauration complète dans un environnement isolé.",
          },
          {
            title: "Documenter",
            text: "Noter les responsables, les délais, les incidents et les actions de reprise.",
          },
        ],
      },
      {
        id: "signalement",
        eyebrow: "Vulnérabilités",
        title: "Signaler sans exposer les utilisateurs.",
        paragraphs: [
          "Une vulnérabilité exploitable ne doit pas être détaillée dans une issue publique. Le signalement doit transiter par un contact privé afin de laisser au projet le temps d’évaluer et de corriger le problème.",
          "Le message doit décrire le contexte sans secrets ni données réelles, avec les étapes nécessaires à la reproduction dans un environnement de test.",
        ],
        links: [
          { label: "Préparer un signalement privé", path: "/contact" },
          {
            label: "Lire la politique SECURITY.md",
            url: "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/blob/main/SECURITY.md",
          },
        ],
      },
    ],
    related: [
      {
        path: "/architecture",
        title: "Distribution reproductible",
        text: "Voir comment isoler code, paramétrage et données.",
      },
      {
        path: "/confidentialite",
        title: "Confidentialité du site",
        text: "Comprendre ce que ce site vitrine traite réellement.",
      },
      {
        path: "/contribuer",
        title: "Contribuer aux tests",
        text: "Aider à documenter les risques et les scénarios de contrôle.",
      },
    ],
  },

  documentation: {
    path: "/documentation",
    eyebrow: "Documentation",
    title: "Comprendre avant d’installer. Vérifier avant d’exploiter.",
    description:
      "La documentation publique d’installation n’est pas encore disponible. Cette page présente les repères déjà utiles et les guides nécessaires à une future distribution fiable.",
    seoTitle: "Documentation OCNP — Prérequis, guides et glossaire",
    seoDescription:
      "Site statique sans compte : polices auto-hébergées, messages préparés dans votre navigateur. Traitements liés à GitHub Pages et aux e-mails.",
    status: "Documentation en préparation",
    sections: [
      {
        id: "disponibilite",
        eyebrow: "État actuel",
        title: "Pas encore de procédure d’installation publique.",
        paragraphs: [
          "OCNP est en test interne et le dépôt public prépare l’ouverture du projet. Les composants, dépendances, licences et procédures doivent être vérifiés avant de proposer une installation à d’autres associations.",
          "Cette page ne fournit donc volontairement ni archive à télécharger ni commande d’installation. Elle permet de comprendre le modèle visé et de préparer les compétences nécessaires.",
        ],
        callout: {
          title: "Ne pas utiliser la version interne ailleurs",
          text: "La base interne de La Famille Maghen n’est pas une distribution publique et ne doit pas être copiée en production dans une autre organisation.",
        },
      },
      {
        id: "guides",
        eyebrow: "Documentation cible",
        title: "Les guides qui accompagneront une version vérifiable.",
        cards: [
          {
            title: "Installation propre",
            tag: "Administrateurs",
            text: "Prérequis, dépendances, configuration, initialisation d’une base vierge et vérifications après installation.",
          },
          {
            title: "Premiers parcours",
            tag: "Responsables associatifs",
            text: "Création des rôles, découverte de l’interface et scénarios de don, adhésion, mission, événement et subvention.",
          },
          {
            title: "Exploitation",
            tag: "Référents techniques",
            text: "Sauvegardes, restauration, mises à jour, supervision, gestion des incidents et revue des accès.",
          },
          {
            title: "Personnalisation",
            tag: "Intégrateurs",
            text: "Paramétrage générique, retrait du module d’exemple, extensions autorisées et limites de maintenance.",
          },
          {
            title: "Contribution",
            tag: "Contributeurs",
            text: "Environnement de test, conventions, données autorisées, tests attendus et processus de revue.",
          },
          {
            title: "Notes de version",
            tag: "Tous les publics",
            text: "Changements, corrections, migrations, incompatibilités connues et actions nécessaires avant mise à jour.",
          },
        ],
      },
      {
        id: "prerequis",
        eyebrow: "Prérequis humains et techniques",
        title: "Préparer les responsabilités avant le serveur.",
        cards: [
          {
            title: "Un référent fonctionnel",
            text: "Une personne capable de décrire les processus de l’association, les rôles et les règles de gestion.",
          },
          {
            title: "Une compétence d’administration",
            text: "Une personne ou un prestataire capable d’installer, sécuriser, sauvegarder et maintenir une application serveur.",
          },
          {
            title: "Une validation métier",
            text: "Les professionnels nécessaires pour valider les procédures comptables, fiscales, juridiques et RGPD.",
          },
          {
            title: "Un environnement de test",
            text: "Un espace séparé de la production pour apprendre, reproduire les problèmes et vérifier les mises à jour.",
          },
        ],
      },
      {
        id: "glossaire",
        eyebrow: "Glossaire",
        title: "Les mots pour lire le projet.",
        table: {
          headers: ["Terme", "Définition dans le contexte OCNP"],
          rows: [
            [
              "ERP",
              "Logiciel intégré qui relie plusieurs processus de gestion dans un environnement commun.",
            ],
            [
              "Odoo Community",
              "Édition libre du socle Odoo sur laquelle OCNP souhaite s’appuyer, sans code Enterprise.",
            ],
            [
              "Module",
              "Composant qui apporte ou étend des fonctions, des vues, des données ou des règles.",
            ],
            [
              "OCA",
              "Odoo Community Association, organisation qui soutient des modules communautaires pour l’écosystème Odoo.",
            ],
            [
              "Auto-hébergement",
              "Installation sur une infrastructure choisie et administrée par l’association ou son prestataire.",
            ],
            [
              "Distribution reproductible",
              "Ensemble reconstruit depuis des sources identifiées, avec une procédure et des contrôles répétables.",
            ],
            [
              "Données synthétiques",
              "Données entièrement fictives créées pour les tests et les démonstrations. L’association d’exemple reprend en plus les seules données publiques de La Famille Maghen.",
            ],
            [
              "Non-régression",
              "Vérification qu’un changement n’a pas dégradé les comportements déjà validés.",
            ],
          ],
        },
      },
      {
        id: "lecture",
        eyebrow: "Parcours conseillé",
        title: "Par où commencer aujourd’hui ?",
        steps: [
          {
            title: "Comprendre le besoin",
            text: "Lire la genèse et les objectifs avant de comparer les fonctions.",
          },
          {
            title: "Explorer les usages",
            text: "Parcourir les cinq domaines détaillés et relever les limites qui concernent votre structure.",
          },
          {
            title: "Examiner la méthode",
            text: "Lire l’architecture, la sécurité et la gouvernance pour comprendre les choix du projet.",
          },
          {
            title: "Partager un retour",
            text: "Proposer un scénario métier, une compétence ou une participation future aux essais.",
          },
        ],
        links: [
          {
            label: "Documentation officielle Odoo 19",
            url: "https://www.odoo.com/documentation/19.0/",
          },
          {
            label: "Présentation publique complète sur GitHub",
            url: "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/blob/main/docs/OCNP_presentation_publique_complete.md",
          },
        ],
      },
    ],
    related: [
      {
        path: "/fonctionnalites",
        title: "Périmètre fonctionnel",
        text: "Explorer les cinq domaines étudiés.",
      },
      {
        path: "/architecture",
        title: "Choix techniques",
        text: "Comprendre les modules et la distribution cible.",
      },
      {
        path: "/contact",
        title: "Partager un besoin",
        text: "Décrire un parcours à documenter ou à tester.",
      },
    ],
  },

  ressources: {
    path: "/ressources",
    eyebrow: "Ressources et sources",
    title: "Aller à la source, vérifier et approfondir.",
    description:
      "Retrouvez les documents du projet, les références techniques et les études qui situent les besoins des associations. Chaque ressource a un rôle précis et un niveau de preuve distinct.",
    seoTitle: "Ressources OCNP — Documentation, sources et études",
    seoDescription:
      "Accédez aux documents OCNP, à la documentation Odoo 19, aux dépôts OCA, aux registres de La Famille Maghen et aux études sur le numérique associatif.",
    sections: [
      {
        id: "projet",
        eyebrow: "Projet OCNP",
        title: "Les documents de référence du projet.",
        cards: [
          {
            title: "Présentation publique complète",
            tag: "Cadrage",
            text: "Vision, périmètre envisagé, méthode, limites, organisation et état d’avancement du projet.",
          },
          {
            title: "README du dépôt",
            tag: "Vue d’ensemble",
            text: "Le point d’entrée public pour les choix techniques, les statuts et les liens du projet.",
          },
          {
            title: "CONTRIBUTING.md",
            tag: "Contribution",
            text: "Les règles et la méthode à consulter avant de proposer du code, un test ou un document.",
          },
          {
            title: "CODE_OF_CONDUCT.md",
            tag: "Cadre collectif",
            text: "Les comportements attendus dans les espaces de collaboration du projet.",
          },
          {
            title: "SECURITY.md",
            tag: "Sécurité",
            text: "Les consignes de signalement et les précautions à prendre pour les vulnérabilités.",
          },
          {
            title: "LICENSE",
            tag: "Droits",
            text: "La licence déclarée à la racine du dépôt, à lire sans l’étendre automatiquement aux composants tiers.",
          },
        ],
        links: [
          {
            label: "Ouvrir le dépôt public OCNP",
            url: "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/",
          },
          {
            label: "Matrice des modules de l’instance interne",
            url: "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/blob/main/docs/compat.md",
          },
          {
            label: "Procédure de construction d’OCNP 19",
            url: "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/blob/main/docs/construction-ocnp19.md",
          },
          {
            label: "Consulter le code du site vitrine",
            url: "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/tree/main/web_seo",
          },
        ],
      },
      {
        id: "technique",
        eyebrow: "Références techniques",
        title: "Odoo et son écosystème communautaire.",
        table: {
          headers: ["Ressource", "Utilité", "Précaution de lecture"],
          rows: [
            [
              "Documentation Odoo 19",
              "Comprendre les fonctions et paramétrages documentés",
              "Vérifier l’édition et les dépendances de chaque fonction",
            ],
            [
              "Odoo Community Association",
              "Comprendre l’organisation communautaire et ses projets",
              "Examiner chaque dépôt et chaque branche séparément",
            ],
            [
              "OCA vertical-association",
              "Examiner des modules liés aux adhésions",
              "Ne pas déduire une compatibilité 19.0 d’une autre branche",
            ],
            [
              "Dépôts de code Odoo",
              "Contrôler le code réellement disponible",
              "Distinguer Community, Enterprise et modules tiers",
            ],
          ],
        },
        links: [
          { label: "Documentation Odoo 19", url: "https://www.odoo.com/documentation/19.0/" },
          {
            label: "Documentation Membership / Partnership",
            url: "https://www.odoo.com/documentation/19.0/applications/sales/crm/optimize/member_partner_module.html",
          },
          { label: "OCA vertical-association", url: "https://github.com/OCA/vertical-association" },
          { label: "Site de l’OCA", url: "https://odoo-community.org/" },
        ],
      },
      {
        id: "associations",
        eyebrow: "Contexte associatif",
        title: "Des études pour comprendre les besoins, pas pour promettre des usages.",
        paragraphs: [
          "Les études sectorielles aident à situer la diversité des associations, le poids du bénévolat et les enjeux de transformation numérique. Elles ne constituent ni une étude d’audience d’OCNP ni une preuve que le projet convient à toutes les structures.",
        ],
        cards: [
          {
            title: "La France associative en mouvement 2025",
            tag: "Recherches & Solidarités",
            text: "Repères sur le nombre d’associations actives, le bénévolat, les créations et les fragilités du secteur.",
          },
          {
            title: "La place du numérique dans le projet associatif 2025",
            tag: "Solidatech et Recherches & Solidarités",
            text: "Pratiques numériques, maturité, outils, besoins d’accompagnement et perception de l’intelligence artificielle.",
          },
        ],
        links: [
          {
            label: "Lire le communiqué France associative 2025",
            url: "https://recherches-solidarites.org/wp-content/uploads/2025/10/La_France_associative_CP_16-10-2025.pdf",
          },
          {
            label: "Consulter l’étude numérique 2025",
            url: "https://www.solidatech.fr/ressources/etude-la-place-du-numerique-dans-le-projet-associatif-en-2025/",
          },
        ],
      },
      {
        id: "maghen",
        eyebrow: "Porteur du projet",
        title: "Vérifier l’association et découvrir son action.",
        links: [
          { label: "Site public de La Famille Maghen", url: "https://maghen.fr/" },
          {
            label: "Fiche RNA sur data-asso",
            url: "https://www.data-asso.fr/annuaire/association/W343027898",
          },
          {
            label: "Annuaire des entreprises — SIREN 883931222",
            url: "https://annuaire-entreprises.data.gouv.fr/entreprise/la-famille-maghen-883931222",
          },
          {
            label: "Page OCNP sur maghen.fr",
            url: "https://maghen.fr/projets/ocnp-odoo-community-for-non-profit/",
          },
          {
            label: "Mentions légales de l’association",
            url: "https://maghen.org/mentions-legales/",
          },
        ],
      },
    ],
    related: [
      {
        path: "/documentation",
        title: "Guides et glossaire",
        text: "Comprendre les termes et les documents attendus.",
      },
      {
        path: "/association",
        title: "La Famille Maghen",
        text: "Découvrir la mission et l’organisation du porteur.",
      },
      {
        path: "/gouvernance",
        title: "Licences et décisions",
        text: "Comprendre comment les sources et droits sont examinés.",
      },
    ],
  },

  gouvernance: {
    path: "/gouvernance",
    eyebrow: "Gouvernance et licences",
    title: "Ouvrir les contributions sans brouiller les responsabilités.",
    description:
      "La Famille Maghen porte la feuille de route d’OCNP. Les propositions externes sont encouragées, examinées et tracées selon leur utilité, leur sécurité, leurs droits et leur maintenabilité.",
    seoTitle: "Gouvernance OCNP — Contributions, licences et décisions",
    seoDescription:
      "Découvrez la gouvernance d’OCNP, le rôle de La Famille Maghen, l’examen des contributions, la gestion des licences et l’indépendance par rapport à Odoo S.A.",
    sections: [
      {
        id: "roles",
        eyebrow: "Qui fait quoi ?",
        title: "Des rôles lisibles pour éviter les malentendus.",
        cards: [
          {
            title: "La Famille Maghen",
            tag: "Porteur",
            text: "Porte la vision, arbitre la feuille de route et organise les conditions de publication selon sa gouvernance.",
          },
          {
            title: "Contributeurs",
            tag: "Propositions",
            text: "Documentent des besoins, proposent des correctifs ou des tests et participent aux revues sans décider seuls de l’intégration.",
          },
          {
            title: "Associations pilotes",
            tag: "Retours d’usage",
            text: "Éprouvent les guides et les scénarios dans un autre contexte, puis décrivent les difficultés et priorités.",
          },
          {
            title: "Relecteurs",
            tag: "Qualité",
            text: "Examinent la clarté, la sécurité, les licences, les tests et la capacité du projet à maintenir le changement.",
          },
        ],
      },
      {
        id: "decision",
        eyebrow: "Cycle d’une proposition",
        title: "De l’idée à une décision traçable.",
        steps: [
          {
            title: "Décrire",
            text: "Formuler le problème, les personnes concernées et le résultat attendu, sans imposer d’emblée une solution technique.",
          },
          {
            title: "Qualifier",
            text: "Vérifier la cohérence avec le périmètre, les données nécessaires, les risques et les compétences disponibles.",
          },
          {
            title: "Prioriser",
            text: "Comparer l’utilité, l’urgence, l’effort et les dépendances avec les autres travaux.",
          },
          {
            title: "Réaliser et relire",
            text: "Produire une contribution limitée, documentée et testée, puis examiner les retours.",
          },
          {
            title: "Décider et tracer",
            text: "Accepter, ajuster, différer ou refuser en conservant les motifs et les conditions éventuelles.",
          },
        ],
      },
      {
        id: "criteres",
        eyebrow: "Critères d’examen",
        title: "Une bonne idée doit aussi pouvoir durer.",
        table: {
          headers: ["Critère", "Questions posées"],
          rows: [
            ["Utilité", "Quel besoin associatif est résolu et pour quels utilisateurs ?"],
            [
              "Cohérence",
              "La proposition respecte-t-elle le socle Community et l’ordre de priorité technique ?",
            ],
            ["Sécurité", "Quels accès, données, secrets ou nouveaux risques introduit-elle ?"],
            [
              "Droits",
              "Qui détient les droits et sous quelle licence chaque élément est-il fourni ?",
            ],
            [
              "Maintenabilité",
              "Qui comprend, teste et mettra à jour ce changement dans la durée ?",
            ],
            [
              "Documentation",
              "Un autre contributeur ou administrateur peut-il reproduire et utiliser le résultat ?",
            ],
          ],
        },
      },
      {
        id: "licences",
        eyebrow: "Licences et attribution",
        title: "Une licence racine ne couvre pas automatiquement tous les composants.",
        paragraphs: [
          "Le dépôt public OCNP comporte aujourd’hui un fichier LICENSE GPL-3.0 ; la licence définitive d’OCNP sera confirmée avant la première publication, après vérification des droits sur le code initial et des licences des composants.",
          "Odoo Community, les modules OCA, les bibliothèques, les thèmes, les polices, les images et les autres dépendances peuvent relever de licences différentes. Le projet doit identifier chaque composant, conserver les mentions requises et vérifier la compatibilité avant diffusion.",
          "Toute contribution doit pouvoir être publiée avec les droits nécessaires. La mention publique d’un contributeur est facultative et nécessite son accord ; elle n’est jamais une contrepartie garantie.",
        ],
        links: [
          {
            label: "Lire le fichier LICENSE",
            url: "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/blob/main/LICENSE",
          },
          {
            label: "Lire les règles de contribution",
            url: "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/blob/main/CONTRIBUTING.md",
          },
        ],
      },
      {
        id: "independance",
        eyebrow: "Marques et indépendance",
        title: "OCNP décrit son socle sans se faire passer pour Odoo.",
        callout: {
          title: "Projet indépendant",
          text: "Odoo est une marque d’Odoo S.A. OCNP est porté par La Famille Maghen et n’est ni édité, ni certifié, ni sponsorisé, ni approuvé par Odoo S.A. Le nom sert uniquement à décrire le socle logiciel.",
        },
      },
    ],
    related: [
      {
        path: "/contribuer",
        title: "Contribuer concrètement",
        text: "Voir les missions, livrables et étapes de revue.",
      },
      {
        path: "/architecture",
        title: "Choix techniques",
        text: "Comprendre les règles de réutilisation et d’extension.",
      },
      {
        path: "/association",
        title: "Le porteur du projet",
        text: "Découvrir La Famille Maghen et ses divisions.",
      },
    ],
  },

  "mentions-legales": {
    path: "/mentions-legales",
    eyebrow: "Informations légales",
    title: "Mentions légales du site OCNP.",
    description:
      "Éditeur, hébergement, propriété intellectuelle et limites d’utilisation du site de présentation OCNP.",
    seoTitle: "Mentions légales — Site OCNP",
    seoDescription:
      "Consultez les mentions légales du site OCNP : éditeur La Famille Maghen, hébergement GitHub Pages, propriété intellectuelle et contact.",
    status: "Site de présentation",
    sections: [
      {
        id: "editeur",
        eyebrow: "Éditeur",
        title: "La Famille Maghen.",
        table: {
          headers: ["Information", "Détail"],
          rows: [
            ["Dénomination", "LA FAMILLE MAGHEN, association régie par la loi du 1er juillet 1901"],
            ["RNA", "W343027898"],
            ["SIREN", "883 931 222"],
            ["Siège social", "3 B rue Brueys, 34000 Montpellier"],
            ["Adresse de gestion", "01 Parc de l’Étoile, 67100 Strasbourg"],
            ["Contact", "contact@maghen.org"],
            ["Téléphone", "+33 7 57 45 67 69"],
            ["Directeur de publication", "Rostant MAGHEN NEGOU, Président"],
          ],
        },
        links: [
          { label: "Écrire à l’association", path: "/contact" },
          {
            label: "Vérifier la fiche data-asso",
            url: "https://www.data-asso.fr/annuaire/association/W343027898",
          },
        ],
      },
      {
        id: "hebergement",
        eyebrow: "Hébergement du site vitrine",
        title: "GitHub Pages.",
        paragraphs: [
          "Le site ocnp.maghen.org est publié avec GitHub Pages.",
          "Cet hébergement concerne uniquement le site de présentation. Il ne signifie pas que les futures instances OCNP des associations seront hébergées par GitHub : le modèle visé pour le logiciel est l’auto-hébergement.",
        ],
        links: [
          { label: "Informations GitHub", url: "https://github.com/about" },
          { label: "Documentation GitHub Pages", url: "https://docs.github.com/pages" },
        ],
      },
      {
        id: "propriete",
        eyebrow: "Contenus et marques",
        title: "Respecter les droits de chaque composant.",
        paragraphs: [
          "La structure, les textes et les éléments graphiques propres à ce site sont présentés par La Famille Maghen. Les éventuels composants libres restent soumis à leurs licences et mentions respectives.",
          "Le logo OCNP et son identité visuelle ne doivent pas être utilisés de manière à suggérer une certification ou un partenariat inexistant. Odoo est une marque d’Odoo S.A. ; OCNP est un projet indépendant de La Famille Maghen et n’est ni édité ni approuvé par Odoo S.A.",
        ],
        links: [{ label: "Comprendre la gouvernance et les licences", path: "/gouvernance" }],
      },
      {
        id: "responsabilite",
        eyebrow: "Portée des informations",
        title: "Un site de présentation, pas un avis professionnel.",
        paragraphs: [
          "Les contenus décrivent un projet en test interne et des objectifs en cours de vérification. Ils ne garantissent ni la disponibilité d’une distribution, ni la compatibilité future des modules, ni la conformité d’une installation particulière.",
          "Les informations comptables, fiscales, juridiques, de sécurité ou de protection des données sont des repères généraux. Chaque association doit faire valider sa situation et ses obligations par les professionnels compétents.",
          "Les liens externes sont proposés pour approfondir les sources. Leur contenu et leur disponibilité relèvent de leurs éditeurs respectifs.",
        ],
      },
    ],
    related: [
      {
        path: "/confidentialite",
        title: "Confidentialité",
        text: "Comprendre les traitements liés à ce site statique.",
      },
      {
        path: "/contact",
        title: "Nous contacter",
        text: "Poser une question sur le site ou le projet.",
      },
      {
        path: "/gouvernance",
        title: "Licences et marques",
        text: "Lire les principes d’attribution et d’indépendance.",
      },
    ],
  },

  confidentialite: {
    path: "/confidentialite",
    eyebrow: "Confidentialité",
    title: "Un site vitrine simple, sans formulaire transmis à un serveur OCNP.",
    description:
      "Cette page explique ce qui se passe lorsque vous consultez le site, utilisez le formulaire de préparation d’e-mail ou contactez La Famille Maghen.",
    seoTitle: "Confidentialité — Site OCNP",
    seoDescription:
      "La version statique OCNP prépare les messages localement et auto-héberge ses polices. Découvrez les traitements liés à GitHub Pages et aux e-mails.",
    status: "Site statique sans compte utilisateur",
    sections: [
      {
        id: "visite",
        eyebrow: "Consultation du site",
        title: "Pas de compte : des traitements distincts selon l’hébergement.",
        bullets: [
          "Le site ne propose ni compte utilisateur ni espace de connexion.",
          "Aucun outil de mesure d’audience ni bandeau publicitaire n’est ajouté dans le code de ce site.",
          "Les polices sont servies avec le site, sans appel au service Google Fonts.",
          "Les recherches dans la FAQ et les filtres de fonctionnalités s’exécutent dans votre navigateur.",
        ],
        paragraphs: [
          "GitHub indique que l’adresse IP des visiteurs des sites GitHub Pages est enregistrée et conservée à des fins de sécurité, que le visiteur soit connecté à GitHub ou non. Consultez sa documentation et sa politique de confidentialité.",
        ],
        links: [
          {
            label: "Données de visite sur GitHub Pages",
            url: "https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection",
          },
          {
            label: "Politique de confidentialité de GitHub",
            url: "https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement",
          },
        ],
      },
      {
        id: "contact",
        eyebrow: "Préparation d’un message",
        title: "Votre messagerie fait l’envoi, pas ce site.",
        paragraphs: [
          "Le formulaire de contact assemble un sujet et un corps de message dans votre navigateur, puis ouvre votre logiciel de messagerie au moyen d’un lien mailto. Les informations saisies ne sont pas enregistrées dans une base de données par ce site.",
          "Vous pouvez vérifier, modifier ou supprimer le message avant l’envoi. Après l’envoi, votre logiciel et votre fournisseur de messagerie traitent également les données selon leurs propres règles.",
        ],
        callout: {
          title: "Ne transmettez pas de données inutiles",
          text: "N’incluez ni mot de passe, ni secret, ni donnée personnelle d’une autre personne. Pour une anomalie, utilisez uniquement des exemples fictifs.",
        },
      },
      {
        id: "emails",
        eyebrow: "E-mails reçus par l’association",
        title: "Répondre à votre demande et assurer son suivi.",
        paragraphs: [
          "Lorsque vous écrivez à contact@maghen.org, La Famille Maghen reçoit les informations que vous choisissez d’envoyer afin de répondre, d’organiser une contribution ou de traiter un signalement.",
          "La durée de conservation doit rester adaptée à la demande et aux obligations applicables. Vous pouvez demander une précision sur le traitement ou exercer vos droits en utilisant la même adresse, selon les conditions prévues par la réglementation.",
        ],
        links: [{ label: "Contacter l’association au sujet de vos données", path: "/contact" }],
      },
      {
        id: "liens",
        eyebrow: "Sites externes",
        title: "Chaque lien ouvre un service qui a ses propres règles.",
        paragraphs: [
          "Les liens vers GitHub, Odoo, l’OCA, les registres publics, les études ou les autres sites de La Famille Maghen vous conduisent vers des services distincts. Leurs traitements ne sont pas décrits par la présente page.",
          "Les autres projets associatifs mentionnés, notamment e-PhotoID Express, disposent de leurs propres services et informations légales. Aucun compte ou traitement de ces services n’est intégré au site OCNP.",
        ],
      },
    ],
    related: [
      {
        path: "/mentions-legales",
        title: "Mentions légales",
        text: "Identifier l’éditeur et l’hébergeur du site.",
      },
      {
        path: "/securite",
        title: "Sécurité du logiciel",
        text: "Distinguer le site vitrine d’une future instance OCNP.",
      },
      {
        path: "/contact",
        title: "Exercer une demande",
        text: "Préparer un message à La Famille Maghen.",
      },
    ],
  },

  "dons-adhesions": {
    path: "/fonctionnalites/dons-adhesions",
    eyebrow: "Collecte et adhésion",
    title: "Dons et adhésions : suivre les engagements sans confondre les obligations.",
    description:
      "OCNP étudie des parcours pour enregistrer les dons, les cotisations et les renouvellements, tout en distinguant clairement suivi associatif, paiement et reçu fiscal.",
    seoTitle: "Dons et adhésions avec OCNP — Parcours étudiés",
    seoDescription:
      "Dons ponctuels et réguliers, cotisations, renouvellements et relation donateurs : découvrez les parcours étudiés par OCNP et leurs limites de validation.",
    status: "Paramétrage et compatibilité à vérifier",
    sections: [
      {
        id: "besoins",
        eyebrow: "Besoins terrain",
        title: "Retrouver une personne, un engagement et son historique.",
        cards: [
          {
            title: "Dons ponctuels",
            text: "Enregistrer un don reçu en ligne ou hors ligne, sa date, son montant, son affectation éventuelle et sa confirmation.",
          },
          {
            title: "Engagements réguliers",
            text: "Suivre la périodicité attendue, les échéances, les interruptions et l’historique sans présenter une promesse comme un encaissement.",
          },
          {
            title: "Adhésions",
            text: "Identifier le type d’adhésion, sa période, son renouvellement et le statut de la personne ou de l’organisation.",
          },
          {
            title: "Relation et consentement",
            text: "Conserver les échanges utiles et respecter les choix de communication sans multiplier les listes parallèles.",
          },
        ],
      },
      {
        id: "scenario",
        eyebrow: "Scénario de bout en bout",
        title: "De l’intention au suivi, avec des statuts compréhensibles.",
        steps: [
          {
            title: "Choisir",
            text: "Présenter clairement le don ou l’adhésion, son montant, sa période et les informations nécessaires.",
          },
          {
            title: "Enregistrer",
            text: "Créer ou rapprocher le contact et conserver l’engagement sans doublon inutile.",
          },
          {
            title: "Rapprocher le paiement",
            text: "Distinguer la commande, l’engagement, l’encaissement et l’éventuel échec ou remboursement.",
          },
          {
            title: "Confirmer",
            text: "Envoyer une information adaptée à ce qui s’est réellement passé, sans la confondre avec un reçu fiscal.",
          },
          {
            title: "Suivre",
            text: "Retrouver historique, échéances, renouvellements et actions à mener par l’équipe.",
          },
        ],
      },
      {
        id: "donnees",
        eyebrow: "Données et règles",
        title: "Les points à définir avant tout paramétrage.",
        table: {
          headers: ["Objet", "Décisions nécessaires"],
          rows: [
            ["Contact", "Personne ou organisation, doublons, coordonnées, droits et historique"],
            ["Don", "Montant libre ou fixe, canal, date, affectation, paiement et annulation"],
            ["Adhésion", "Type, période, date de début et fin, renouvellement et radiation"],
            ["Communication", "Confirmation, relance, consentement et responsable de l’envoi"],
            [
              "Document",
              "Attestation simple ou reçu fiscal, mentions et validation professionnelle",
            ],
          ],
        },
      },
      {
        id: "pistes",
        eyebrow: "Pistes techniques",
        title: "Réutiliser les fonctions existantes, puis vérifier tout le parcours.",
        paragraphs: [
          "Le cadrage envisage un produit e-commerce libellé « Don » ou « Cotisation annuelle ». Cette piste doit être éprouvée sur le paiement, les écritures, les documents et les notifications, pas seulement sur l’affichage du produit.",
          "Le code Community 19 contient le module natif partnership, qui porte Membership / Partnership. Son intégration aux Abonnements relève cependant d’Enterprise : un don régulier prêt à l’emploi ne peut pas être déduit de cette seule présence.",
          "La filière OCA vertical-association possède en branche 19.0 les modules membership, membership_variable_period et website_membership. Ils utilisent un modèle distinct du nouveau partnership natif ; coexistence, reprise de données et dépendances restent à valider.",
          "La branche 19.0 d’OCA/donation existe mais ne contenait aucun module métier lors de notre contrôle. Les modules visibles en 18.0 ne suffisent donc pas à annoncer une solution de dons en 19.0.",
          "Dans son instance interne, La Famille Maghen teste les dons récurrents avec le module OCA subscription_oca (dépôt OCA/contract, branche 19.0) et un développement propre, maghen_donation_recurring, dont le code n’est pas encore publié et que l’association souhaite proposer à l’OCA. Cette combinaison n’est pas validée sur une base vierge.",
        ],
        links: [
          {
            label: "Documentation Odoo Membership / Partnership",
            url: "https://www.odoo.com/documentation/19.0/applications/sales/crm/optimize/member_partner_module.html",
          },
          {
            label: "Dépôt OCA vertical-association",
            url: "https://github.com/OCA/vertical-association",
          },
        ],
      },
      {
        id: "limites",
        eyebrow: "Limites et validations",
        title: "Dons et reçus fiscaux sont deux sujets distincts.",
        callout: {
          title: "Aucune conformité fiscale automatique promise",
          text: "L’éligibilité de l’organisme, la nature du don, les mentions et le régime applicable doivent être validés par un professionnel compétent. Enregistrer un don ne prouve pas qu’un reçu fiscal peut être émis.",
        },
        bullets: [
          "Vérifier le comportement réel des dons réguliers et des renouvellements dans Community 19.",
          "Tester les paiements échoués, remboursements, doublons et changements de coordonnées.",
          "Documenter les données conservées et les droits d’accès de chaque rôle.",
          "Faire valider les documents et les règles fiscales séparément du parcours technique.",
        ],
      },
    ],
    related: [
      {
        path: "/fonctionnalites/finance-documents",
        title: "Finance et documents",
        text: "Suivre les écritures, pièces et validations associées.",
      },
      {
        path: "/securite",
        title: "Protection des données",
        text: "Organiser les accès et les informations des contacts.",
      },
      {
        path: "/contribuer",
        title: "Tester ce parcours",
        text: "Proposer un scénario de don ou d’adhésion.",
      },
    ],
  },

  "benevolat-stages": {
    path: "/fonctionnalites/benevolat-stages",
    eyebrow: "Organisation des équipes",
    title: "Bénévolat et stages : coordonner sans transformer l’engagement en contrôle.",
    description:
      "OCNP étudie une organisation des missions, projets, disponibilités, conventions et documents qui facilite la transmission tout en respectant la liberté d’engagement.",
    seoTitle: "Bénévolat et stages avec OCNP — Missions et conventions",
    seoDescription:
      "Missions bénévoles, disponibilités, projets, stages, conventions et bilans : explorez les scénarios et limites étudiés par OCNP.",
    status: "Scénarios fonctionnels à tester",
    sections: [
      {
        id: "besoins",
        eyebrow: "Besoins terrain",
        title: "Savoir qui fait quoi, avec quel cadre et quel relais.",
        cards: [
          {
            title: "Missions compréhensibles",
            text: "Décrire l’objectif, les compétences, les disponibilités, le référent et le résultat attendu.",
          },
          {
            title: "Coordination des projets",
            text: "Relier missions, tâches, échéances, échanges et documents sans multiplier les tableurs.",
          },
          {
            title: "Suivi des conventions",
            text: "Retrouver signataires, périodes, jalons, pièces et bilan d’une convention de stage.",
          },
          {
            title: "Transmission",
            text: "Permettre à une autre personne de reprendre le contexte et les prochaines actions sans dépendre d’une mémoire individuelle.",
          },
        ],
      },
      {
        id: "scenario",
        eyebrow: "Scénario bénévole",
        title: "De la proposition de mission au bilan.",
        steps: [
          {
            title: "Décrire la mission",
            text: "Formuler un objectif utile, un périmètre limité, un référent et des critères de réussite.",
          },
          {
            title: "Échanger",
            text: "Vérifier les compétences, les envies et les disponibilités librement choisies.",
          },
          {
            title: "Organiser",
            text: "Relier les tâches, jalons, documents et décisions dans le projet concerné.",
          },
          {
            title: "Suivre sans surcontrôler",
            text: "Faire des points sur les résultats et les obstacles plutôt que transformer le bénévolat en suivi horaire.",
          },
          {
            title: "Clôturer et transmettre",
            text: "Documenter le résultat, les apprentissages et la suite éventuelle, avec une attestation fidèle si applicable.",
          },
        ],
      },
      {
        id: "rh",
        eyebrow: "Ressources humaines",
        title: "Un cadre distinct pour chaque forme d’engagement.",
        intro:
          "La gestion RH élargie est un ajout annoncé pour OCNP 19. Un référentiel commun ne confond pas les droits et obligations propres à chaque statut.",
        cards: [
          {
            title: "Salariés",
            text: "Dossiers, fonctions, compétences, absences et documents ; la paie n’est pas annoncée comme incluse.",
          },
          {
            title: "Bénévoles",
            text: "Missions librement choisies, disponibilités déclaratives, accueil et coordination.",
          },
          {
            title: "Stagiaires",
            text: "Conventions, tuteurs, objectifs pédagogiques, jalons et bilans.",
          },
          {
            title: "Réserve civique",
            text: "Cadre de la mission, référent et suivi de l’engagement, sans présumer d’une connexion automatique à un portail externe.",
          },
        ],
        links: [
          {
            label: "Livret d’accueil unique de La Famille Maghen",
            url: "https://maghen.fr/engagements/nous-rejoindre/livret-acceuil-unique-depliant-interactif/",
          },
        ],
      },
      {
        id: "stages",
        eyebrow: "Stages et conventions",
        title: "Un dossier, des jalons et des pièces à retrouver.",
        table: {
          headers: ["Moment", "Informations à structurer"],
          rows: [
            [
              "Préparation",
              "Organisme d’accueil et d’enseignement, tuteur, objectifs et compétences",
            ],
            ["Convention", "Parties, dates, documents, version signée et interlocuteurs"],
            ["Déroulement", "Jalons, échanges, difficultés, aménagements et actions du tuteur"],
            ["Bilan", "Livrables, évaluation, attestation et documents de clôture"],
          ],
        },
        callout: {
          title: "Bénévolat, stage et emploi ne se confondent pas",
          text: "La participation à OCNP est bénévole et ne promet ni emploi, ni stage, ni mission rémunérée. Une attestation ne décrit que les contributions réellement effectuées.",
        },
      },
      {
        id: "pistes",
        eyebrow: "Pistes techniques",
        title: "Projets, tâches, calendrier et documents.",
        paragraphs: [
          "Les modules Community Projet et Recrutement sont présents en 19.0. Le premier peut servir de piste pour les missions et tâches ; le second peut inspirer un pipeline de candidatures bénévoles, sans devenir par construction un module bénévolat prêt à l’emploi.",
          "Planning est une application Enterprise. Les disponibilités bénévoles ne doivent donc pas être annoncées comme couvertes par cette application. Elles demandent un modèle adapté et testé dans le socle retenu.",
          "Les conventions peuvent s’appuyer sur des projets, des jalons et des pièces jointes. Leur valeur juridique, les signatures requises et les règles de conservation ne découlent pas automatiquement du stockage d’un document.",
        ],
        links: [
          {
            label: "Documentation Odoo 19 — Project",
            url: "https://www.odoo.com/documentation/19.0/applications/services/project.html",
          },
          {
            label: "Comprendre la signature et les documents",
            path: "/fonctionnalites/finance-documents",
          },
        ],
      },
      {
        id: "validation",
        eyebrow: "Points de validation",
        title: "Tester l’utilité et la proportionnalité du suivi.",
        bullets: [
          "Vérifier qu’un coordinateur comprend les prochaines actions sans reconstituer l’historique ailleurs.",
          "Contrôler que les disponibilités restent déclaratives et librement mises à jour.",
          "Limiter l’accès aux conventions, bilans et informations personnelles aux rôles concernés.",
          "Tester la réaffectation d’une mission et le départ d’un référent.",
          "Faire relire les modèles de suivi par des personnes expérimentées en bénévolat et en gestion de stages.",
        ],
      },
    ],
    related: [
      {
        path: "/fonctionnalites/subventions-partenariats",
        title: "Projets et subventions",
        text: "Relier les activités aux financements et justificatifs.",
      },
      {
        path: "/contribuer",
        title: "Contribuer à OCNP",
        text: "Voir comment ces principes s’appliquent au projet lui-même.",
      },
      {
        path: "/securite",
        title: "Droits d’accès",
        text: "Protéger les dossiers et les documents personnels.",
      },
    ],
  },

  "subventions-partenariats": {
    path: "/fonctionnalites/subventions-partenariats",
    eyebrow: "Pilotage et partenariats",
    title: "Subventions : relier le dossier, les échéances, les fonds et les preuves.",
    description:
      "OCNP étudie un suivi commun des demandes de financement, partenaires, projets, versements et justificatifs pour rendre les obligations plus lisibles.",
    seoTitle: "Subventions et partenariats avec OCNP — Suivi étudié",
    seoDescription:
      "Demandes de subvention, échéances, partenaires, versements, projets et justificatifs : découvrez le parcours de pilotage étudié par OCNP.",
    status: "Cadrage fonctionnel en cours",
    sections: [
      {
        id: "besoins",
        eyebrow: "Besoins terrain",
        title: "Ne plus disperser le dossier entre boîte mail, agenda et tableur.",
        cards: [
          {
            title: "Opportunités",
            text: "Identifier le financeur, le programme, les critères, la date limite et le responsable de la réponse.",
          },
          {
            title: "Instruction",
            text: "Suivre les pièces, versions, échanges, décisions et compléments demandés.",
          },
          {
            title: "Exécution",
            text: "Relier le financement obtenu au projet, au budget, aux dépenses et aux actions prévues.",
          },
          {
            title: "Justification",
            text: "Préparer les échéances de rapport, les preuves et les relances sans attendre la date limite.",
          },
        ],
      },
      {
        id: "scenario",
        eyebrow: "Scénario de bout en bout",
        title: "De l’appel à projets au rapport final.",
        steps: [
          {
            title: "Qualifier",
            text: "Vérifier l’éligibilité, l’adéquation au projet associatif, l’effort demandé et la décision de candidater.",
          },
          {
            title: "Préparer",
            text: "Répartir les pièces, le budget, les validations internes et la date de dépôt.",
          },
          {
            title: "Tracer la décision",
            text: "Conserver la réponse, le montant accordé, les conditions et la convention.",
          },
          {
            title: "Suivre l’exécution",
            text: "Rapprocher jalons, versements attendus ou reçus, dépenses et pièces justificatives.",
          },
          {
            title: "Clôturer",
            text: "Produire les rapports, vérifier les obligations restantes et archiver les éléments utiles.",
          },
        ],
      },
      {
        id: "referentiel",
        eyebrow: "Référentiel commun",
        title: "Les relations à construire entre les objets.",
        table: {
          headers: ["Objet", "Relations et informations utiles"],
          rows: [
            ["Partenaire", "Contacts, conventions, historique et habilitations"],
            ["Dossier", "Programme, calendrier, responsable, statut, montants et pièces"],
            ["Projet", "Objectifs, tâches, budget, équipe et résultats"],
            ["Versement", "Date prévue et réelle, montant, référence et rapprochement"],
            ["Justificatif", "Type, période, dépense ou action concernée, validation et archivage"],
          ],
        },
      },
      {
        id: "pistes",
        eyebrow: "Pistes techniques",
        title: "Projets, documents et analytique à articuler.",
        paragraphs: [
          "Les modules Community CRM, Projet et Analytique offrent des pistes pour suivre financeurs, opportunités, projets et ventilations. Le cadrage doit encore définir les liens, statuts et contrôles qui rendent ce suivi fiable.",
          "Le module OCA contract existe en branche 19.0, avec des dépendances comptables. Il peut servir à l’étude de certains engagements, mais ne démontre ni la couverture des conventions de subvention ni la production des rapports attendus.",
          "Aucun dépôt automatisé auprès des financeurs, connexion au Compte Asso ou compte rendu réglementaire n’est annoncé. La chaîne demande → attribution → justification reste un assemblage à tester.",
        ],
        links: [
          {
            label: "Documentation Odoo 19 — Analytic accounting",
            url: "https://www.odoo.com/documentation/19.0/applications/finance/accounting/reporting/analytic_accounting.html",
          },
          {
            label: "Voir la page finance et documents",
            path: "/fonctionnalites/finance-documents",
          },
        ],
      },
      {
        id: "validation",
        eyebrow: "Points de validation",
        title: "Un suivi utile doit résister aux cas défavorables.",
        bullets: [
          "Tester un refus, un report, un financement partiel et une modification de convention.",
          "Distinguer montant demandé, accordé, facturé, reçu et justifié.",
          "Vérifier les alertes de dépôt, de versement et de rapport avec un responsable identifié.",
          "Contrôler les droits sur budgets, pièces et échanges confidentiels.",
          "Faire valider les règles comptables et de reporting par les professionnels concernés.",
        ],
      },
    ],
    related: [
      {
        path: "/fonctionnalites/benevolat-stages",
        title: "Organisation des projets",
        text: "Relier les équipes et les missions aux objectifs financés.",
      },
      {
        path: "/fonctionnalites/finance-documents",
        title: "Finance et justificatifs",
        text: "Structurer les écritures et les pièces du dossier.",
      },
      {
        path: "/feuille-de-route",
        title: "État d’avancement",
        text: "Voir les validations nécessaires avant publication.",
      },
    ],
  },

  "evenements-boutique": {
    path: "/fonctionnalites/evenements-boutique",
    eyebrow: "Activités et ventes",
    title: "Événements et boutique : relier les participants, les ventes et l’organisation.",
    description:
      "OCNP étudie des parcours pour préparer les événements, gérer les inscriptions et organiser les ventes associatives, sous réserve des modules réellement disponibles.",
    seoTitle: "Événements et boutique avec OCNP — Parcours étudiés",
    seoDescription:
      "Événements, inscriptions, billetterie, ventes et boutique associative : découvrez les scénarios OCNP, leurs dépendances et leurs limites.",
    status: "Disponibilité des modules à vérifier",
    sections: [
      {
        id: "besoins",
        eyebrow: "Besoins terrain",
        title: "Une activité visible de la préparation au bilan.",
        cards: [
          {
            title: "Préparation",
            text: "Décrire le lieu ou le lien, les dates, les capacités, les responsables, les tarifs et les consignes.",
          },
          {
            title: "Inscriptions",
            text: "Suivre participants, réponses, paiements éventuels, annulations et besoins d’accueil.",
          },
          {
            title: "Ventes associatives",
            text: "Présenter les articles ou prestations, organiser les commandes et retrouver les opérations liées.",
          },
          {
            title: "Bilan",
            text: "Comparer participation, capacité, recettes et retours sans présenter un indicateur comme une conformité comptable.",
          },
        ],
      },
      {
        id: "scenario",
        eyebrow: "Scénario événement",
        title: "De la publication au compte rendu.",
        steps: [
          {
            title: "Configurer",
            text: "Créer l’événement, les types d’inscription, les capacités, les questions et les responsables.",
          },
          {
            title: "Publier",
            text: "Présenter les informations pratiques, les tarifs éventuels et les règles d’annulation.",
          },
          {
            title: "Accueillir",
            text: "Retrouver les inscriptions et les informations nécessaires à l’accueil, avec un accès limité aux personnes concernées.",
          },
          {
            title: "Gérer les changements",
            text: "Tracer annulations, remboursements éventuels, listes d’attente et modifications pratiques.",
          },
          {
            title: "Clôturer",
            text: "Documenter la participation, les opérations et les améliorations pour l’édition suivante.",
          },
        ],
      },
      {
        id: "donnees",
        eyebrow: "Points de conception",
        title: "Les décisions avant l’ouverture des inscriptions.",
        table: {
          headers: ["Sujet", "Questions à trancher"],
          rows: [
            ["Participant", "Quelles données sont indispensables et qui peut les consulter ?"],
            ["Capacité", "Places, listes d’attente, accompagnants et surréservation"],
            ["Tarif", "Gratuité, tarifs différenciés, paiement, taxes et remboursement"],
            ["Communication", "Confirmation, rappel, modification et consentement"],
            ["Boutique", "Articles, stock éventuel, commande, retrait ou livraison"],
          ],
        },
      },
      {
        id: "pistes",
        eyebrow: "Pistes techniques",
        title: "Vérifier les applications et leurs dépendances.",
        paragraphs: [
          "Les modules Événements et eCommerce sont présents dans le code Community 19. Leur assemblage, les prestataires de paiement et les scénarios d’inscription doivent néanmoins être testés dans OCNP.",
          "La branche OCA/event 19.0 contient notamment des modules pour le motif d’annulation, l’unicité du partenaire inscrit et la réservation. Leur pertinence et leurs interactions restent à qualifier, sans présumer qu’ils répondent à tous les besoins associatifs.",
          "Les ventes associatives peuvent partager des mécanismes avec les dons ou cotisations, mais leurs documents et traitements ne sont pas nécessairement identiques. Fiscalité, TVA, remboursements et conditions de vente sont cadrés séparément.",
        ],
        links: [
          {
            label: "Documentation Odoo 19 — Événements",
            url: "https://www.odoo.com/documentation/19.0/fr/applications/marketing/events.html",
          },
          { label: "Voir le parcours dons et adhésions", path: "/fonctionnalites/dons-adhesions" },
        ],
      },
      {
        id: "validation",
        eyebrow: "Points de validation",
        title: "Tester les situations qui perturbent une activité réelle.",
        bullets: [
          "Contrôler une inscription gratuite, payante, annulée, remboursée ou modifiée.",
          "Vérifier les limites de capacité et les doubles inscriptions.",
          "Tester les droits des organisateurs qui n’ont pas besoin d’accéder à toute la base.",
          "Documenter le traitement des coordonnées et besoins d’accueil après l’événement.",
          "Faire valider les mentions de vente, de remboursement et les écritures applicables.",
        ],
      },
    ],
    related: [
      {
        path: "/fonctionnalites/dons-adhesions",
        title: "Paiements et engagements",
        text: "Comparer les parcours de vente, de don et d’adhésion.",
      },
      {
        path: "/fonctionnalites/finance-documents",
        title: "Suivi financier",
        text: "Relier les opérations aux écritures et documents.",
      },
      {
        path: "/securite",
        title: "Données des participants",
        text: "Limiter les accès et organiser les sauvegardes.",
      },
    ],
  },

  "finance-documents": {
    path: "/fonctionnalites/finance-documents",
    eyebrow: "Finance et conformité",
    title: "Comptabilité associative complète, documents et signature.",
    description:
      "OCNP 19 prévoit d’inclure, parmi les ajouts annoncés par La Famille Maghen, une comptabilité complète avec plan comptable associatif et la signature électronique des documents. Chaque association reste responsable de la validation de ses obligations.",
    seoTitle: "Finance, documents et signature avec OCNP — Limites",
    seoDescription:
      "Comptabilité associative, analytique, pièces, documents et signature électronique : découvrez les pistes OCNP et les validations indispensables.",
    status: "Ajouts OCNP 19 annoncés",
    sections: [
      {
        id: "besoins",
        eyebrow: "Besoins terrain",
        title: "Relier une opération à son contexte et à sa pièce.",
        cards: [
          {
            title: "Comptabilité complète et plan associatif",
            text: "Ajout annoncé pour OCNP 19 : organiser écritures, journaux, périodes et plan comptable adapté aux associations. Les états et obligations sont à valider avec les professionnels compétents.",
          },
          {
            title: "Suivi analytique",
            text: "Affecter les informations aux projets ou activités selon un modèle compréhensible et validé.",
          },
          {
            title: "Pièces et documents",
            text: "Retrouver la bonne version, son objet, son propriétaire, ses accès et sa durée de conservation.",
          },
          {
            title: "Signature",
            text: "Identifier le document, les signataires, le niveau de signature et les éléments de preuve nécessaires.",
          },
        ],
      },
      {
        id: "scenario",
        eyebrow: "Scénario documentaire",
        title: "Du brouillon à l’archive, sans perdre la traçabilité.",
        steps: [
          {
            title: "Créer",
            text: "Identifier le modèle, le responsable, les parties et les données autorisées.",
          },
          {
            title: "Relire",
            text: "Tracer les versions et les validations métier avant envoi ou signature.",
          },
          {
            title: "Signer",
            text: "Vérifier l’identité des signataires et les éléments propres au niveau de signature retenu.",
          },
          {
            title: "Rapprocher",
            text: "Relier le document à l’opération, au projet ou au dossier concerné.",
          },
          {
            title: "Conserver",
            text: "Appliquer les droits, la durée et les règles d’archivage ou de suppression validées.",
          },
        ],
      },
      {
        id: "controles",
        eyebrow: "Contrôles nécessaires",
        title: "Les questions à poser avant de choisir un module.",
        table: {
          headers: ["Domaine", "Questions de validation"],
          rows: [
            ["Comptabilité", "Plan, journaux, lettrage, exports, clôture et responsabilités"],
            ["Analytique", "Axes, affectations, corrections et restitutions attendues"],
            ["Documents", "Versions, droits, intégrité, conservation et suppression"],
            ["Signature", "Consentement, identité, horodatage, preuve et niveau requis"],
            ["Reçus fiscaux", "Éligibilité, modèle, mentions et contrôle professionnel distinct"],
          ],
        },
      },
      {
        id: "pistes",
        eyebrow: "Pistes techniques",
        title: "Distinguer facturation, comptabilité et modules complémentaires.",
        paragraphs: [
          "La documentation Odoo distingue les fonctions de facturation et une application comptable plus complète. OCNP doit vérifier ce qui est réellement disponible dans Community et quels modules complémentaires sont nécessaires au périmètre associatif français.",
          "Le socle account est présent dans Community, sans équivalence avec toutes les fonctions de l’application Comptabilité Enterprise. OCA account_financial_report existe en 19.0 comme piste de reporting, pas comme validation des états associatifs français.",
          "Documents et Sign sont des applications Enterprise. Les alternatives OCA dms et sign_oca possèdent des manifestes 19.0, mais leur présence ne garantit ni une parité fonctionnelle ni une chaîne de preuve adaptée.",
          "Pour la signature, le stockage d’une image ou d’un PDF ne suffit pas à établir la portée probatoire. Signature qualifiée eIDAS et archivage probant ne sont pas promis sans qualification spécifique.",
        ],
        links: [
          {
            label: "Documentation Odoo 19 — Accounting and Invoicing",
            url: "https://www.odoo.com/documentation/19.0/applications/finance/accounting.html",
          },
          { label: "Comprendre l’architecture des modules", path: "/architecture" },
        ],
      },
      {
        id: "limites",
        eyebrow: "Responsabilités",
        title: "Le logiciel assiste l’organisation, il ne valide pas votre situation.",
        callout: {
          title: "Pas de garantie comptable, fiscale ou juridique",
          text: "OCNP ne remplace ni expert-comptable, ni conseil juridique ou fiscal. Les procédures, états, exports, signatures et documents doivent être validés pour la situation propre à chaque association.",
        },
        bullets: [
          "Définir les exigences avant de sélectionner les modules et les rapports.",
          "Tester les corrections, annulations, périodes closes et droits de modification.",
          "Vérifier l’intégrité et la lisibilité des pièces après export ou restauration.",
          "Faire examiner la chaîne de signature et de preuve selon le niveau requis.",
        ],
      },
    ],
    related: [
      {
        path: "/fonctionnalites/subventions-partenariats",
        title: "Subventions et justificatifs",
        text: "Relier les pièces aux financements et rapports.",
      },
      {
        path: "/securite",
        title: "Accès et conservation",
        text: "Protéger les documents et préparer la continuité.",
      },
      {
        path: "/faq",
        title: "Questions de conformité",
        text: "Lire les réponses sur les reçus et les professionnels.",
      },
    ],
  },
} satisfies Record<string, EditorialPageContent>;
