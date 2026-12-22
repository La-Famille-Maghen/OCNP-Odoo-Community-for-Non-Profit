import { createFileRoute, Link } from "@tanstack/react-router";
import {
  ArrowRight,
  CalendarDays,
  Check,
  ClipboardCheck,
  FlaskConical,
  ShieldCheck,
} from "lucide-react";
import { PageHero, SectionHeading, StatusPill } from "@/components/page-elements";
import { roadmapSteps } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

export const Route = createFileRoute("/feuille-de-route")({
  staticData: { sitemap: true },
  head: () =>
    createPageHead(
      "Feuille de route OCNP — État d’avancement",
      "Suivez les sept étapes d’OCNP : vérifications, tests, distribution publique, documentation, associations pilotes et maintenance. OCNP 19, première sortie prévue au premier trimestre 2027.",
      "/feuille-de-route",
    ),
  component: RoadmapPage,
});

const pilotChecks = [
  "Installer la distribution depuis une documentation claire",
  "Comprendre les principaux parcours sans être développeur",
  "Exécuter les scénarios associatifs de base",
  "Sauvegarder, restaurer et maintenir l’installation",
];

function RoadmapPage() {
  return (
    <>
      <PageHero
        eyebrow="Feuille de route"
        title="OCNP 19 : cap sur le premier trimestre 2027."
        description="La première sortie publique est prévue au premier trimestre 2027. Cette échéance prévisionnelle s’accompagne de validations techniques, documentaires et de sécurité avant diffusion."
        aside={<StatusPill />}
      />

      <section className="mx-auto max-w-7xl px-5 py-16 sm:px-8 lg:px-12 lg:py-24">
        <div className="grid gap-10 lg:grid-cols-[0.62fr_1.38fr]">
          <aside className="lg:sticky lg:top-32 lg:self-start">
            <SectionHeading
              eyebrow="Où nous en sommes"
              title="Une première version en test interne."
            />
            <p className="mt-6 leading-8 text-muted-foreground">
              La solution est utilisée pour vérifier les besoins de La Famille Maghen. Elle n’est
              pas encore présentée comme une version stable installable par des associations
              tierces.
            </p>
            <div className="mt-7 rounded-2xl border border-primary/20 bg-secondary/50 p-5">
              <CalendarDays className="size-6 text-primary" />
              <h3 className="mt-4 font-display text-lg font-semibold">Premier trimestre 2027</h3>
              <p className="mt-2 text-sm leading-6 text-muted-foreground">
                OCNP adopte le numéro de sa base Odoo : OCNP 19 repose sur Odoo Community 19. Le
                calendrier reste prévisionnel et respecte les validations nécessaires avant
                diffusion.
              </p>
            </div>
            <Link to="/contribuer" className="button-primary mt-7">
              Aider à faire avancer le projet <ArrowRight className="size-4" />
            </Link>
          </aside>

          <ol className="relative">
            {roadmapSteps.map((step, index) => (
              <li
                key={step.number}
                className="relative grid grid-cols-[3rem_1fr] gap-4 pb-6 last:pb-0 sm:grid-cols-[4rem_1fr] sm:gap-6"
              >
                {index < roadmapSteps.length - 1 ? (
                  <span
                    className="absolute top-14 bottom-0 left-6 w-px bg-border sm:left-8"
                    aria-hidden="true"
                  />
                ) : null}
                <div
                  className={`relative z-10 flex size-12 items-center justify-center rounded-full border font-display text-sm font-semibold sm:size-16 ${step.state === "En cours" ? "border-primary bg-primary text-primary-foreground" : "border-border bg-card text-muted-foreground"}`}
                >
                  {step.number}
                </div>
                <article
                  className={`rounded-3xl border p-6 sm:p-7 ${step.state === "En cours" ? "border-primary/30 bg-card shadow-lg shadow-secondary/50" : "border-border bg-soft"}`}
                >
                  <div className="flex flex-wrap items-start justify-between gap-3">
                    <h2 className="font-display text-xl font-semibold sm:text-2xl">{step.title}</h2>
                    <span
                      className={`rounded-full px-3 py-1 text-[0.68rem] font-bold ${step.state === "En cours" ? "bg-secondary text-primary" : "bg-muted text-muted-foreground"}`}
                    >
                      {step.state}
                    </span>
                  </div>
                  <p className="mt-3 text-sm font-semibold leading-6 text-foreground">
                    {step.objective}
                  </p>
                  <p className="mt-2 text-sm leading-7 text-muted-foreground">{step.details}</p>
                </article>
              </li>
            ))}
          </ol>
        </div>
      </section>

      <section className="bg-card py-20">
        <div className="mx-auto max-w-7xl px-5 sm:px-8 lg:px-12">
          <SectionHeading
            eyebrow="Validation externe"
            title="Le vrai test : être utile hors de LFM."
            description="Les associations pilotes devront vérifier que la solution est compréhensible, installable et exploitable dans un autre environnement."
          />
          <div className="mt-10 grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {pilotChecks.map((item, index) => (
              <div key={item} className="rounded-3xl border border-border bg-background p-6">
                {index === 0 ? (
                  <ClipboardCheck className="size-6 text-primary" />
                ) : index === 1 ? (
                  <Check className="size-6 text-primary" />
                ) : index === 2 ? (
                  <FlaskConical className="size-6 text-primary" />
                ) : (
                  <ShieldCheck className="size-6 text-primary" />
                )}
                <p className="mt-5 text-sm leading-7 font-semibold">{item}</p>
              </div>
            ))}
          </div>
          <p className="mt-8 max-w-3xl text-sm leading-7 text-muted-foreground">
            Les défauts seront classés selon leur gravité, corrigés ou explicitement documentés.
            L’objectif est l’amélioration continue, pas la promesse d’un logiciel sans aucun défaut.
          </p>
        </div>
      </section>
    </>
  );
}
