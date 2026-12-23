import { createFileRoute, Link } from "@tanstack/react-router";
import {
  ArrowRight,
  Building2,
  Check,
  Code2,
  Compass,
  HeartHandshake,
  Scale,
  ShieldCheck,
  UsersRound,
} from "lucide-react";
import { PageHero, SectionHeading, StatusPill } from "@/components/page-elements";
import { createPageHead } from "@/lib/seo";

export const Route = createFileRoute("/projet")({
  staticData: { sitemap: true },
  head: () =>
    createPageHead(
      "Le projet OCNP — Vision, mission et gouvernance",
      "OCNP est né d’un besoin réel de La Famille Maghen : créer un environnement de gestion associative intégré, libre et auto-hébergeable avec Odoo Community.",
      "/projet",
    ),
  component: ProjectPage,
});

const audiences = [
  {
    icon: Building2,
    title: "Associations",
    text: "De proximité, culturelles, sportives, éducatives, sociales ou humanitaires, quelle que soit leur taille.",
  },
  {
    icon: UsersRound,
    title: "Équipes et bénévoles",
    text: "Dirigeants, trésoriers, coordinateurs et équipes administratives qui veulent des processus plus cohérents.",
  },
  {
    icon: Code2,
    title: "Contributeurs",
    text: "Profils techniques, fonctionnels, juridiques ou design qui souhaitent améliorer un outil utile au secteur associatif.",
  },
  {
    icon: HeartHandshake,
    title: "Partenaires de l’ESS",
    text: "Réseaux associatifs, collectivités, fondations et acteurs de l’accompagnement qui partagent les besoins du terrain.",
  },
];

const choices = [
  {
    number: "1",
    title: "Le cœur Odoo Community",
    text: "Utiliser et paramétrer les fonctions officielles disponibles, y compris pour un usage associatif différent de leur intitulé technique.",
  },
  {
    number: "2",
    title: "Les modules OCA",
    text: "Examiner les modules communautaires compatibles, maintenus, documentés et adaptés au besoin.",
  },
  {
    number: "3",
    title: "Un module tiers fiable",
    text: "Vérifier la gratuité, la licence, les dépendances, la sécurité et la continuité de maintenance.",
  },
  {
    number: "4",
    title: "Le spécifique, en ultime recours",
    text: "Développer uniquement pour un besoin indispensable non couvert autrement, avec tests et documentation.",
  },
];

function ProjectPage() {
  return (
    <>
      <PageHero
        eyebrow="Le projet"
        title="Né d’un besoin réel. Construit pour être partagé."
        description="La version actuelle est OCNP 19, basée sur Odoo Community 19 : chaque version OCNP reprend le numéro de sa base Odoo. Sa première sortie publique est prévue au premier trimestre 2027."
        aside={<StatusPill />}
      />

      <section className="mx-auto grid max-w-7xl gap-12 px-5 py-20 sm:px-8 lg:grid-cols-[0.85fr_1.15fr] lg:px-12 lg:py-24">
        <SectionHeading
          eyebrow="La genèse"
          title="Partir du terrain, pas d’une promesse logicielle."
        />
        <div className="space-y-6 text-base leading-8 text-muted-foreground">
          <p>
            La Famille Maghen devait articuler les candidatures de bénévoles, les missions, les
            projets, les partenariats et les activités administratives et financières. Comme
            beaucoup d’associations, elle faisait face à des informations éparpillées et à des
            ressaisies.
          </p>
          <p>
            <strong className="font-semibold text-foreground">MAGHEN NEGOU Rostant</strong>,
            président de l’association, a conçu et développé la première version interne sur Odoo
            Community 19. Le projet public ne part donc pas d’une page blanche : il part d’un usage
            concret à stabiliser, vérifier et documenter.
          </p>
          <p>
            Ouvrir ce travail doit permettre à d’autres associations de l’adapter à leur
            fonctionnement, d’examiner le code et de mutualiser les améliorations, sans dépendre
            obligatoirement d’une licence propriétaire.
          </p>
        </div>
      </section>

      <section className="bg-card py-20">
        <div className="mx-auto grid max-w-7xl gap-6 px-5 sm:px-8 md:grid-cols-2 lg:px-12">
          <article className="rounded-3xl bg-secondary/60 p-8 sm:p-10">
            <Compass className="size-7 text-primary" />
            <h2 className="mt-6 font-display text-3xl font-semibold tracking-tight">
              Notre vision
            </h2>
            <p className="mt-4 leading-8 text-muted-foreground">
              Donner aux associations la possibilité de disposer d’un environnement intégré,
              librement déployable et adapté à leurs réalités, pour un numérique plus accessible,
              maîtrisable et collaboratif.
            </p>
          </article>
          <article className="rounded-3xl border border-border p-8 sm:p-10">
            <HeartHandshake className="size-7 text-primary" />
            <h2 className="mt-6 font-display text-3xl font-semibold tracking-tight">
              Notre mission
            </h2>
            <p className="mt-4 leading-8 text-muted-foreground">
              Concevoir, documenter, tester et faire évoluer une solution fondée sur Odoo Community,
              en privilégiant les composants libres existants et l’autonomie des associations.
            </p>
          </article>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-5 py-20 sm:px-8 lg:px-12 lg:py-24">
        <SectionHeading
          eyebrow="À qui s’adresse OCNP ?"
          title="Un même socle, des compétences complémentaires."
          description="La première version vise les associations françaises et toutes les personnes qui peuvent aider à construire un outil fiable, compréhensible et maintenable."
        />
        <div className="mt-12 grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
          {audiences.map((item) => (
            <article key={item.title} className="rounded-3xl border border-border bg-card p-6">
              <item.icon className="size-6 text-primary" />
              <h3 className="mt-5 font-display text-xl font-semibold">{item.title}</h3>
              <p className="mt-3 text-sm leading-7 text-muted-foreground">{item.text}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="mx-4 rounded-[2rem] border border-footer-line bg-footer py-20 text-footer-foreground sm:mx-8 lg:mx-12 lg:py-24">
        <div className="mx-auto max-w-7xl px-5 sm:px-8 lg:px-12">
          <div className="max-w-3xl">
            <p className="text-xs font-bold tracking-[0.18em] text-brand-magenta uppercase">
              Choix techniques
            </p>
            <h2 className="mt-5 font-display text-3xl font-semibold tracking-tight sm:text-4xl">
              Réutiliser avant de réinventer.
            </h2>
            <p className="mt-5 leading-7 text-footer-muted">
              Cette hiérarchie est une règle de gouvernance : elle limite les coûts de maintenance,
              les dépendances et les incompatibilités.
            </p>
          </div>
          <div className="mt-12 grid gap-px overflow-hidden rounded-3xl border border-footer-line bg-footer-line md:grid-cols-2 lg:grid-cols-4">
            {choices.map((item) => (
              <article key={item.number} className="bg-footer p-7">
                <span className="gradient-text font-display text-4xl font-semibold">
                  {item.number}
                </span>
                <h3 className="mt-5 font-display text-xl leading-7 font-semibold">{item.title}</h3>
                <p className="mt-3 text-sm leading-7 text-footer-muted">{item.text}</p>
              </article>
            ))}
          </div>
          <div className="mt-8 flex flex-wrap gap-x-8 gap-y-3 text-sm text-footer-muted">
            <span className="inline-flex items-center gap-2">
              <Check className="size-4 text-brand-magenta" /> Pas de modification du cœur Odoo
            </span>
            <span className="inline-flex items-center gap-2">
              <Check className="size-4 text-brand-magenta" /> Pas de code Enterprise
            </span>
            <span className="inline-flex items-center gap-2">
              <Check className="size-4 text-brand-magenta" /> Aucune donnée privée dans l’exemple
            </span>
          </div>
        </div>
      </section>

      <section className="mx-auto grid max-w-7xl gap-12 px-5 py-20 sm:px-8 lg:grid-cols-2 lg:px-12 lg:py-24">
        <div>
          <SectionHeading
            eyebrow="Gouvernance"
            title="Ouvert aux contributions, clair sur les décisions."
          />
          <p className="mt-6 leading-8 text-muted-foreground">
            La feuille de route appartient à La Famille Maghen. Les contributeurs et utilisateurs
            peuvent proposer des évolutions, signaler des anomalies et formuler des besoins ; chaque
            proposition est examinée, priorisée et tracée.
          </p>
          <div className="mt-7 flex gap-4 rounded-2xl border border-border bg-card p-5">
            <Scale className="size-6 shrink-0 text-primary" />
            <p className="text-sm leading-7 text-muted-foreground">
              Les décisions sur les droits, la licence, la marque et la sécurité font l’objet d’une
              revue documentée.
            </p>
          </div>
        </div>
        <div className="rounded-3xl bg-secondary/55 p-8 sm:p-10">
          <ShieldCheck className="size-7 text-primary" />
          <h2 className="mt-5 font-display text-2xl font-semibold">
            La Famille Maghen, porteuse du projet
          </h2>
          <p className="mt-4 text-sm leading-7 text-muted-foreground">
            Association loi 1901 reconnue de l’Économie Sociale et Solidaire et signataire de la
            Charte de la Diversité. OCNP s’inscrit dans son Laboratoire d’Innovation Familiale.
          </p>
          <dl className="mt-6 grid grid-cols-2 gap-4 text-sm">
            <div>
              <dt className="text-xs text-muted-foreground">RNA</dt>
              <dd className="mt-1 font-semibold">W343027898</dd>
            </div>
            <div>
              <dt className="text-xs text-muted-foreground">SIREN</dt>
              <dd className="mt-1 font-semibold">883931222</dd>
            </div>
          </dl>
          <Link
            to="/association"
            className="mt-7 inline-flex items-center gap-2 text-sm font-bold text-primary"
          >
            Découvrir l’association <ArrowRight className="size-4" />
          </Link>
        </div>
      </section>

      <section className="border-t border-border bg-card">
        <div className="mx-auto flex max-w-7xl flex-col gap-6 px-5 py-12 sm:px-8 md:flex-row md:items-center md:justify-between lg:px-12">
          <div>
            <h2 className="font-display text-2xl font-semibold">
              Voir ce que le projet ambitionne de couvrir
            </h2>
            <p className="mt-2 text-sm text-muted-foreground">
              Chaque fonction est présentée avec son état réel de vérification.
            </p>
          </div>
          <Link to="/fonctionnalites" className="button-primary shrink-0">
            Explorer les fonctionnalités <ArrowRight className="size-4" />
          </Link>
        </div>
      </section>
    </>
  );
}
