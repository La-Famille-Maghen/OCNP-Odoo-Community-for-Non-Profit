export const OCNP_VERSION = "19";
export const RELEASE_TARGET = "Premier trimestre 2027";

export const CONTACT_EMAIL = "contact@maghen.org";
export const SITE_URL = "https://ocnp.maghen.org";
// GitHub Pages sert chaque page depuis un dossier et redirige l’adresse sans « / » final.
export const canonicalPath = (path: string) => (path === "/" ? "/" : `${path.replace(/\/$/, "")}/`);
export const SHARE_IMAGE = `${SITE_URL}/img/ocnp-partage.jpg`;
export const GITHUB_URL =
  "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/";
export const SITE_REPOSITORY_URL =
  "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit/tree/main/web_seo";

export const pagePaths = [
  "/",
  "/projet",
  "/association",
  "/autres-projets",
  "/fonctionnalites",
  "/fonctionnalites/dons-adhesions",
  "/fonctionnalites/benevolat-stages",
  "/fonctionnalites/subventions-partenariats",
  "/fonctionnalites/evenements-boutique",
  "/fonctionnalites/finance-documents",
  "/architecture",
  "/securite",
  "/feuille-de-route",
  "/documentation",
  "/contribuer",
  "/gouvernance",
  "/ressources",
  "/faq",
  "/contact",
  "/mentions-legales",
  "/confidentialite",
] as const;

export type PagePath = (typeof pagePaths)[number];

export type EditorialCard = {
  title: string;
  text: string;
  tag?: string;
};

export type EditorialLink = { label: string; path: PagePath } | { label: string; url: string };

export type EditorialSection = {
  id: string;
  eyebrow: string;
  title: string;
  intro?: string;
  paragraphs?: string[];
  bullets?: string[];
  cards?: EditorialCard[];
  steps?: EditorialCard[];
  table?: { headers: string[]; rows: string[][] };
  callout?: { title: string; text: string };
  links?: EditorialLink[];
};

export type EditorialPageContent = {
  path: PagePath;
  eyebrow: string;
  title: string;
  description: string;
  seoTitle: string;
  seoDescription: string;
  status?: string;
  sections: EditorialSection[];
  related: Array<{ path: PagePath; title: string; text: string }>;
};

export type FeatureCategory =
  "Collecte et adhésion" | "Organisation" | "Pilotage" | "Finance et conformité";

export type Feature = {
  title: string;
  description: string;
  approach: string;
  status: string;
  category: FeatureCategory;
  icon:
    | "heart"
    | "repeat"
    | "members"
    | "grant"
    | "volunteer"
    | "event"
    | "accounting"
    | "signature"
    | "document";
};

export const featureCategories: Array<"Toutes" | FeatureCategory> = [
  "Toutes",
  "Collecte et adhésion",
  "Organisation",
  "Pilotage",
  "Finance et conformité",
];

export const features: Feature[] = [
  {
    title: "Dons ponctuels",
    description:
      "Enregistrer et suivre un don, en ligne ou hors ligne, avec une confirmation claire pour le donateur et l’association.",
    approach:
      "Fonctions commerciales et e-commerce d’Odoo Community, avec un vocabulaire associatif explicite.",
    status: "Paramétrage en vérification",
    category: "Collecte et adhésion",
    icon: "heart",
  },
  {
    title: "Dons réguliers",
    description:
      "Suivre les engagements mensuels ou annuels, leurs échéances et l’historique des contributions.",
    approach: "Module communautaire complémentaire si le socle Community ne couvre pas le besoin.",
    status: "Compatibilité à vérifier",
    category: "Collecte et adhésion",
    icon: "repeat",
  },
  {
    title: "Cotisations et adhésions",
    description:
      "Gérer le paiement, le renouvellement et le suivi des adhérents dans un même référentiel.",
    approach:
      "Module natif partnership et modules OCA membership : modèles distincts à qualifier en version 19.",
    status: "Règles à confirmer",
    category: "Collecte et adhésion",
    icon: "members",
  },
  {
    title: "Subventions",
    description:
      "Suivre une demande, un financement obtenu, les échéances et les justificatifs associés à chaque projet.",
    approach: "Projets, tâches, documents et comptabilité analytique d’Odoo Community.",
    status: "Cadrage en cours",
    category: "Pilotage",
    icon: "grant",
  },
  {
    title: "Bénévolat",
    description:
      "Organiser les projets, missions, tâches et disponibilités librement choisies, sans transformer le bénévolat en contrôle horaire.",
    approach:
      "Fonctions natives de projet, tâches et calendrier, dans la limite de leur disponibilité réelle.",
    status: "Parcours à tester",
    category: "Organisation",
    icon: "volunteer",
  },
  {
    title: "Stages et conventions",
    description:
      "Suivre les jalons, les documents, les interlocuteurs et le bilan de chaque convention.",
    approach: "Projets, tâches et pièces jointes avec un modèle de suivi documenté.",
    status: "Modèle à confirmer",
    category: "Organisation",
    icon: "document",
  },
  {
    title: "Événements et boutique",
    description:
      "Organiser les événements, les inscriptions, les ventes et la billetterie depuis l’environnement commun.",
    approach:
      "Modules Événements et eCommerce présents dans Community 19 ; parcours et modules OCA à tester.",
    status: "Parcours à tester",
    category: "Organisation",
    icon: "event",
  },
  {
    title: "Comptabilité associative",
    description:
      "Une comptabilité complète avec plan comptable associatif, ajoutée au périmètre OCNP 19. Les états, exports et procédures restent à valider pour chaque association.",
    approach:
      "Modules complémentaires, notamment issus de l’écosystème OCA, et paramétrage spécifique.",
    status: "Ajout OCNP annoncé",
    category: "Finance et conformité",
    icon: "accounting",
  },
  {
    title: "Signature électronique",
    description:
      "La signature électronique des documents fait partie des ajouts annoncés pour OCNP 19 : conventions, accords et pièces de gestion, avec une portée probatoire à qualifier.",
    approach:
      "Documents et Sign relèvent d’Enterprise ; alternatives OCA dms et sign_oca à qualifier.",
    status: "Ajout OCNP annoncé",
    category: "Finance et conformité",
    icon: "signature",
  },
];

export const roadmapSteps = [
  {
    number: "01",
    title: "Inventaire et vérification",
    objective: "Décrire précisément l’existant.",
    details: "Fonctions, modules, versions, dépendances, licences, paramétrages et limites.",
    state: "En cours",
  },
  {
    number: "02",
    title: "Stabilisation et tests",
    objective: "Vérifier le fonctionnement réel.",
    details: "Installation propre, scénarios fonctionnels, tests automatisés et non-régression.",
    state: "En cours",
  },
  {
    number: "03",
    title: "Distribution publique",
    objective: "Produire une version reproductible et indépendante des données internes.",
    details: "Paramétrage générique, base vierge, exemple facultatif et contrôle des artefacts.",
    state: "À venir",
  },
  {
    number: "04",
    title: "Documentation et contribution",
    objective: "Rendre le projet compréhensible et contribuable.",
    details: "Guides, licence, code de conduite et politique de sécurité.",
    state: "À venir",
  },
  {
    number: "05",
    title: "Première publication publique — OCNP 19",
    objective: "Mettre à disposition une version vérifiée.",
    details:
      "Prévue au premier trimestre 2027 : revue finale, validation des droits, publication du code et de la documentation.",
    state: "À venir",
  },
  {
    number: "06",
    title: "Associations pilotes",
    objective: "Évaluer l’utilisation hors de La Famille Maghen.",
    details: "Installation autonome, retours d’usage et amélioration de la documentation.",
    state: "À venir",
  },
  {
    number: "07",
    title: "Évolution et maintenance",
    objective: "Faire vivre le projet dans la durée.",
    details: "Corrections, suivi des versions et intégration des contributions validées.",
    state: "À venir",
  },
];

export type FaqItem = {
  question: string;
  answer: string;
  category: "Disponibilité" | "Usage" | "Technique" | "Contribution" | "Sécurité" | "Gouvernance";
};

export const faqItems: FaqItem[] = [
  {
    question: "OCNP est-il déjà disponible au téléchargement ?",
    answer:
      "Non. La première version est en test interne au sein de La Famille Maghen. La publication publique interviendra après les vérifications techniques, juridiques, de sécurité et de documentation. La première sortie publique d’OCNP 19 est prévue au premier trimestre 2027, sous réserve des validations.",
    category: "Disponibilité",
  },
  {
    question: "OCNP est-il gratuit ?",
    answer:
      "L’objectif est de publier le code et la documentation de base sous une licence libre, sans redevance de licence OCNP en auto-hébergement. L’hébergement, l’administration, la maintenance et les éventuels services professionnels restent à la charge de l’association.",
    category: "Disponibilité",
  },
  {
    question: "Quelle est la différence entre OCNP et Odoo ?",
    answer:
      "Chaque version OCNP porte le même numéro que la version Odoo sur laquelle elle repose. La version actuelle est donc OCNP 19, basée sur Odoo Community 19, pour proposer un paramétrage, une sélection de modules et une documentation orientés vers les besoins associatifs. Ce n’est pas une édition officielle d’Odoo et le cœur d’Odoo Community n’est pas modifié.",
    category: "Technique",
  },
  {
    question: "OCNP est-il Odoo Enterprise en version gratuite ?",
    answer:
      "Non. OCNP repose sur Odoo Community. Il ne contient pas de code Enterprise et ne promet pas de reproduire les fonctions réservées à cette édition.",
    category: "Technique",
  },
  {
    question: "Pourquoi avoir choisi Odoo Community ?",
    answer:
      "Odoo Community offre un socle libre, modulaire et auto-hébergeable. Le projet réutilise au maximum les fonctions existantes afin de concentrer les efforts sur l’adaptation associative, la documentation et les tests plutôt que sur le développement d’un ERP complet depuis zéro.",
    category: "Technique",
  },
  {
    question: "OCNP remplace-t-il mon expert-comptable ?",
    answer:
      "Non. Le logiciel peut aider à organiser les données, les écritures et les documents prévus dans son périmètre, mais il ne remplace ni l’analyse ni les responsabilités des professionnels compétents.",
    category: "Usage",
  },
  {
    question: "OCNP garantit-il des reçus fiscaux conformes ?",
    answer:
      "Pas à ce stade. Suivre un don et émettre un reçu fiscal conforme sont deux sujets distincts. Les conditions d’éligibilité et les mentions nécessaires dépendent de la situation de l’association et doivent être vérifiées avec un professionnel compétent.",
    category: "Usage",
  },
  {
    question: "Mes données seront-elles hébergées par La Famille Maghen ?",
    answer:
      "Le modèle visé est l’auto-hébergement : les données sont stockées sur l’infrastructure choisie et administrée par votre association ou son prestataire. La sécurité dépend aussi de cette infrastructure et de son administration.",
    category: "Usage",
  },
  {
    question: "Puis-je utiliser OCNP sans informaticien dans mon association ?",
    answer:
      "L’installation et la maintenance nécessitent des compétences techniques. Une documentation accessible est prévue, mais une association sans compétence interne devra identifier une personne ou un prestataire capable d’assurer l’installation et l’exploitation.",
    category: "Usage",
  },
  {
    question: "OCNP fonctionne-t-il hors de France ?",
    answer:
      "La première version vise la France et le français, notamment parce que les besoins comptables, fiscaux et administratifs de départ sont ceux de La Famille Maghen. Aucune adaptation à d’autres pays ou langues n’est annoncée pour cette version.",
    category: "Usage",
  },
  {
    question: "Puis-je contribuer sans savoir programmer ?",
    answer:
      "Oui. Les tests fonctionnels, la documentation, l’accessibilité, les retours d’usage, la validation de parcours associatifs et l’analyse des besoins sont des contributions essentielles.",
    category: "Contribution",
  },
  {
    question: "Puis-je contribuer sans accéder aux données internes de LFM ?",
    answer:
      "Oui. Les contributions publiques seront organisées avec des environnements de test et des données synthétiques. Aucun accès à l’instance interne ou aux données de production n’est nécessaire.",
    category: "Contribution",
  },
  {
    question: "Contribuer à OCNP peut-il garantir un emploi ?",
    answer:
      "Non. La contribution est bénévole et libre. Elle peut donner lieu à un travail concret et documenté, mais LFM ne promet ni emploi, ni stage, ni mission rémunérée, ni résultat de carrière.",
    category: "Contribution",
  },
  {
    question: "Quelle licence sera utilisée ?",
    answer:
      "Le dépôt public OCNP comporte aujourd’hui un fichier LICENSE GPL-3.0 ; la licence définitive d’OCNP sera confirmée avant la première publication, après vérification des droits sur le code initial et des licences des composants. Odoo Community 19 est publié sous LGPLv3 ; les modules complémentaires peuvent utiliser d’autres licences.",
    category: "Technique",
  },
  {
    question: "Qu’est-ce que l’OCA ?",
    answer:
      "L’Odoo Community Association est une organisation à but non lucratif qui soutient le développement collaboratif de modules pour l’écosystème Odoo. La disponibilité, la licence et la qualité de chaque module doivent être vérifiées individuellement.",
    category: "Technique",
  },
  {
    question: "Qui décide de la feuille de route ?",
    answer:
      "La feuille de route relève de La Famille Maghen, conformément à ses règles de gouvernance. Contributeurs et utilisateurs peuvent proposer des évolutions, qui sont ensuite examinées et priorisées.",
    category: "Contribution",
  },
  {
    question: "Quels coûts restent à prévoir en auto-hébergement ?",
    answer:
      "L’absence de redevance de licence OCNP ne supprime pas les coûts d’exploitation : serveur, nom de domaine éventuel, sauvegardes, supervision, mises à jour, maintenance et accompagnement peuvent demander du temps ou un prestataire.",
    category: "Disponibilité",
  },
  {
    question: "Le site ocnp.maghen.org héberge-t-il les données de mon association ?",
    answer:
      "Non. Ce site est uniquement une vitrine statique de présentation. Le modèle visé pour le logiciel OCNP est l’auto-hébergement sur une infrastructure choisie et administrée par votre association ou son prestataire.",
    category: "Usage",
  },
  {
    question: "Que signifie « distribution reproductible » ?",
    answer:
      "Il s’agit de reconstruire l’installation depuis des sources, des modules et un paramétrage identifiés, avec une procédure répétable et des contrôles. La version publique visée ne sera pas une copie anonymisée de la base interne de LFM.",
    category: "Technique",
  },
  {
    question: "Les applications Planning, Documents et Sign sont-elles dans Community ?",
    answer:
      "Ces applications relèvent d’Odoo Enterprise. OCNP doit donc examiner les fonctions Community et d’éventuelles alternatives communautaires sans promettre une équivalence fonctionnelle. Leur compatibilité et leurs limites restent à qualifier.",
    category: "Technique",
  },
  {
    question: "Le module Membership natif et le module OCA membership sont-ils identiques ?",
    answer:
      "Non. Odoo 19 introduit notamment le module natif partnership pour Membership / Partnership, tandis que la filière OCA vertical-association utilise membership. Leur coexistence, leurs données et leurs dépendances doivent être vérifiées avant tout choix.",
    category: "Technique",
  },
  {
    question: "Comment signaler une vulnérabilité ?",
    answer:
      "N’exposez pas de détail exploitable dans une issue publique. Écrivez à contact@maghen.org en précisant qu’il s’agit d’un signalement de sécurité, avec une reproduction fondée uniquement sur des données fictives.",
    category: "Sécurité",
  },
  {
    question: "Qui peut accéder aux documents d’une future installation ?",
    answer:
      "L’association qui exploite l’instance doit définir les rôles selon le principe du moindre privilège. Un coordinateur, un trésorier ou un signataire n’a pas nécessairement besoin des mêmes accès. Des revues régulières sont recommandées.",
    category: "Sécurité",
  },
  {
    question: "Le formulaire de contact enregistre-t-il mes informations sur ce site ?",
    answer:
      "Non. Il prépare un e-mail dans votre navigateur puis ouvre votre messagerie. Le site ne transmet pas le formulaire à une base OCNP. Après l’envoi, votre messagerie et celle de l’association traitent le message selon leurs propres règles.",
    category: "Sécurité",
  },
  {
    question: "Comment devenir association pilote ?",
    answer:
      "Les essais pilotes sont une étape à venir, après la préparation d’une distribution et de guides vérifiables. Vous pouvez déjà décrire votre structure, vos compétences techniques et vos scénarios prioritaires à contact@maghen.org, sans accès aux données internes de LFM.",
    category: "Contribution",
  },
  {
    question: "Comment les contributions sont-elles acceptées ou refusées ?",
    answer:
      "Chaque proposition est examinée selon son utilité, sa cohérence avec le socle, sa sécurité, ses droits de diffusion, sa maintenabilité et sa documentation. La décision peut être d’accepter, d’ajuster, de différer ou de refuser, avec les motifs et conditions associés.",
    category: "Gouvernance",
  },
  {
    question: "Mon nom sera-t-il publié si je contribue ?",
    answer:
      "Une mention publique est facultative et nécessite votre accord. Elle doit décrire fidèlement la contribution et ne constitue ni une promesse de notoriété, ni une garantie d’emploi ou de mission.",
    category: "Gouvernance",
  },
];

export const contributionProfiles = [
  {
    title: "Développement",
    skills: "Python, Odoo, PostgreSQL",
    detail: "Extensions propres, corrections, paramétrage et tests automatisés.",
  },
  {
    title: "Infrastructure",
    skills: "Docker, DevOps, sécurité",
    detail: "Installation, sauvegardes, supervision et construction reproductible.",
  },
  {
    title: "Tests et qualité",
    skills: "QA, scénarios, non-régression",
    detail: "Reproduction des anomalies et validation des parcours prioritaires.",
  },
  {
    title: "Documentation",
    skills: "Rédaction, formation",
    detail: "Guides d’installation, tutoriels, FAQ et erreurs fréquentes.",
  },
  {
    title: "Design et accessibilité",
    skills: "UI/UX, WCAG",
    detail: "Parcours lisibles, cohérence des écrans et audit d’accessibilité.",
  },
  {
    title: "Expertise associative",
    skills: "Comptabilité, juridique, RGPD",
    detail: "Besoins réels, licences, processus et protection des données.",
  },
];

export { editorialPages } from "./editorial-pages";
