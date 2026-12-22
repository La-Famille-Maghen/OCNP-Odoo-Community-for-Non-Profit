import { createFileRoute, Link } from "@tanstack/react-router";
import {
  ArrowRight,
  ArrowUpRight,
  Check,
  Clock3,
  Github,
  HeartHandshake,
  Mail,
  ShieldCheck,
  UsersRound,
} from "lucide-react";
import { PageHero, SectionHeading } from "@/components/page-elements";
import { CONTACT_EMAIL, contributionProfiles, GITHUB_URL } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

export const Route = createFileRoute("/contribuer")({
  staticData: { sitemap: true },
  head: () =>
    createPageHead(
      "Contribuer à OCNP — Partager ses compétences",
      "Développement, tests, documentation, design, droit ou expérience associative : découvrez les missions bénévoles et les règles de contribution au projet OCNP.",
      "/contribuer",
    ),
  component: ContributePage,
});

const workPackages = [
  {
    letter: "A",
    title: "Compatibilité OCA",
    text: "Documenter les modules candidats, branches 19.0, licences, dépendances, maintenance et preuves de test.",
    deliverable: "Livrable : matrice de compatibilité documentée",
  },
  {
    letter: "B",
    title: "Tests automatisés",
    text: "Couvrir l’installation propre et les scénarios prioritaires : don, adhésion, projet, mission bénévole et événement.",
    deliverable: "Livrable : tests reproductibles en local et en CI",
  },
  {
    letter: "C",
    title: "Distribution reproductible",
    text: "Assembler la distribution depuis les sources, initialiser une base vierge et contrôler secrets et données interdites.",
    deliverable: "Objectif complémentaire, sans nuire aux lots A, B et D",
  },
  {
    letter: "D",
    title: "Documentation et accessibilité",
    text: "Rédiger les guides et examiner l’interface de démonstration selon les critères WCAG 2.1 AA applicables.",
    deliverable: "Livrable : guides et constats d’amélioration",
  },
];

function ContributePage() {
  return (
    <>
      <PageHero
        eyebrow="Contribuer"
        title="Un projet ouvert à toutes les compétences utiles."
        description="La première version a été conçue par une seule personne. Pour devenir durable, OCNP doit maintenant élargir le cercle des personnes qui testent, documentent, vérifient et améliorent la solution."
        aside={
          <a
            href={`mailto:${CONTACT_EMAIL}?subject=Proposition%20de%20contribution%20à%20OCNP`}
            className="button-primary"
          >
            <Mail className="size-4" /> Proposer mes compétences
          </a>
        }
      />

      <section className="mx-auto max-w-7xl px-5 py-20 sm:px-8 lg:px-12 lg:py-24">
        <SectionHeading
          eyebrow="Profils recherchés"
          title="Contribuer ne se limite pas à programmer."
          description="Choisissez un domaine proche de vos compétences et de vos disponibilités. Les retours de responsables associatifs sont aussi précieux que le code."
        />
        <div className="mt-12 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
          {contributionProfiles.map((profile) => (
            <article key={profile.title} className="rounded-3xl border border-border bg-card p-7">
              <p className="text-xs font-bold tracking-[0.12em] text-primary uppercase">
                {profile.skills}
              </p>
              <h2 className="mt-3 font-display text-2xl font-semibold">{profile.title}</h2>
              <p className="mt-3 text-sm leading-7 text-muted-foreground">{profile.detail}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="mx-4 rounded-[2rem] border border-footer-line bg-footer py-20 text-footer-foreground sm:mx-8 lg:mx-12 lg:py-24">
        <div className="mx-auto max-w-7xl px-5 sm:px-8 lg:px-12">
          <div className="grid gap-10 lg:grid-cols-[0.8fr_1.2fr]">
            <div>
              <p className="text-xs font-bold tracking-[0.18em] text-brand-magenta uppercase">
                Mission bénévole envisagée
              </p>
              <h2 className="mt-5 font-display text-3xl leading-tight font-semibold sm:text-4xl">
                Une petite équipe. Quatre lots de travail concrets.
              </h2>
              <p className="mt-5 leading-7 text-footer-muted">
                La demande envisagée via GitHub for Nonprofits vise une équipe de trois bénévoles,
                avec un périmètre précis et des livrables vérifiables.
              </p>
              <div className="mt-8 grid grid-cols-2 gap-4">
                <div className="rounded-2xl border border-footer-line p-5">
                  <UsersRound className="size-5 text-brand-magenta" />
                  <p className="mt-3 font-display text-2xl font-semibold">3 personnes</p>
                  <p className="mt-1 text-xs text-footer-muted">équipe visée</p>
                </div>
                <div className="rounded-2xl border border-footer-line p-5">
                  <Clock3 className="size-5 text-brand-magenta" />
                  <p className="mt-3 font-display text-2xl font-semibold">3–5 h / sem.</p>
                  <p className="mt-1 text-xs text-footer-muted">estimation à confirmer</p>
                </div>
              </div>
              <p className="mt-5 text-xs leading-6 text-footer-muted">
                Durée indicative de la mission : six à huit semaines après son lancement. Ce n’est
                pas le calendrier de publication globale d’OCNP.
              </p>
            </div>
            <div className="grid gap-4 sm:grid-cols-2">
              {workPackages.map((item) => (
                <article
                  key={item.letter}
                  className="rounded-3xl border border-footer-line bg-footer-line/20 p-6"
                >
                  <span className="font-display text-3xl font-semibold text-brand-magenta">
                    {item.letter}
                  </span>
                  <h3 className="mt-4 font-display text-xl font-semibold">{item.title}</h3>
                  <p className="mt-3 text-sm leading-7 text-footer-muted">{item.text}</p>
                  <p className="mt-4 border-t border-footer-line pt-4 text-xs leading-5 font-semibold text-footer-foreground">
                    {item.deliverable}
                  </p>
                </article>
              ))}
            </div>
          </div>
        </div>
      </section>

      <section className="mx-auto grid max-w-7xl gap-12 px-5 py-20 sm:px-8 lg:grid-cols-2 lg:px-12 lg:py-24">
        <div>
          <SectionHeading
            eyebrow="Comment participer"
            title="Un cadre clair, du premier échange à la revue."
          />
          <ol className="mt-8 space-y-5">
            {[
              "Présentez vos compétences, votre expérience et vos disponibilités.",
              "Examinez une mission ou une issue adaptée avant de vous engager.",
              "Proposez un plan de travail limité et acceptez les règles du dépôt.",
              "Soumettez votre contribution avec tests ou documentation, puis participez à la revue.",
            ].map((step, index) => (
              <li key={step} className="flex gap-4">
                <span className="flex size-8 shrink-0 items-center justify-center rounded-full bg-secondary font-display text-sm font-semibold text-primary">
                  {index + 1}
                </span>
                <p className="pt-1 text-sm leading-7 text-muted-foreground">{step}</p>
              </li>
            ))}
          </ol>
          <div className="mt-8 flex flex-col gap-3 sm:flex-row">
            <Link to="/contact" className="button-primary">
              Préparer ma candidature <ArrowRight className="size-4" />
            </Link>
            <a href={GITHUB_URL} target="_blank" rel="noreferrer" className="button-secondary">
              <Github className="size-4" /> Voir le dépôt <ArrowUpRight className="size-4" />
            </a>
          </div>
        </div>
        <div className="space-y-5">
          <div className="rounded-3xl bg-secondary/55 p-7">
            <ShieldCheck className="size-6 text-primary" />
            <h2 className="mt-4 font-display text-xl font-semibold">
              Des environnements de test uniquement
            </h2>
            <p className="mt-3 text-sm leading-7 text-muted-foreground">
              Aucun accès à l’instance interne de LFM, à ses données de production ou à ses secrets.
              Les contributions utilisent du code publiable et des données synthétiques.
            </p>
          </div>
          <div className="rounded-3xl border border-border bg-card p-7">
            <HeartHandshake className="size-6 text-primary" />
            <h2 className="mt-4 font-display text-xl font-semibold">
              Un engagement libre, sans promesse d’emploi
            </h2>
            <p className="mt-3 text-sm leading-7 text-muted-foreground">
              Une attestation peut décrire les contributions réellement réalisées. Elle ne constitue
              ni diplôme, ni stage, ni promesse d’emploi ou de mission rémunérée.
            </p>
          </div>
          <ul className="space-y-2 px-2 text-sm text-muted-foreground">
            <li className="flex gap-2">
              <Check className="mt-1 size-4 shrink-0 text-primary" /> Missions expliquées et
              périmètre identifiable
            </li>
            <li className="flex gap-2">
              <Check className="mt-1 size-4 shrink-0 text-primary" /> Revue des contributions et
              travail asynchrone
            </li>
            <li className="flex gap-2">
              <Check className="mt-1 size-4 shrink-0 text-primary" /> Mention publique facultative,
              avec votre accord
            </li>
          </ul>
        </div>
      </section>
    </>
  );
}
