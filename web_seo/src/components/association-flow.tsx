import { useState } from "react";
import { ArrowRight, FileSignature, HandHeart, Landmark, UsersRound } from "lucide-react";

const steps = [
  {
    icon: UsersRound,
    label: "Mobiliser",
    title: "Une équipe, plusieurs engagements",
    description:
      "Salariés, bénévoles, stagiaires et réserve civique : clarifier les missions et respecter le cadre de chaque personne.",
  },
  {
    icon: HandHeart,
    label: "Financer",
    title: "Des soutiens reliés à votre action",
    description:
      "Dons, adhésions et subventions : relier les engagements à leurs interlocuteurs, projets et échéances.",
  },
  {
    icon: Landmark,
    label: "Piloter",
    title: "Une comptabilité ancrée dans l’association",
    description:
      "Comptabilité complète et plan associatif annoncés pour OCNP 19, avec des procédures et états à valider.",
  },
  {
    icon: FileSignature,
    label: "Transmettre",
    title: "Des documents qui gardent leur contexte",
    description:
      "Conventions, signatures et pièces : retrouver la bonne information et faciliter la continuité de l’équipe.",
  },
];
export function AssociationFlow() {
  const [active, setActive] = useState(0);
  const current = steps[active] ?? steps[0]!;
  const Icon = current.icon;
  return (
    <div className="flow-panel rounded-[2rem] border border-primary/20 bg-card p-6 sm:p-10">
      <p className="text-xs font-bold tracking-[0.16em] text-primary uppercase">
        Un même fil conducteur
      </p>
      <div
        className="relative mt-8 grid grid-cols-2 gap-4 sm:grid-cols-4"
        role="group"
        aria-label="Explorer le parcours associatif"
      >
        {steps.map((step, index) => (
          <button
            key={step.label}
            type="button"
            aria-pressed={active === index}
            onClick={() => setActive(index)}
            className={`flow-step relative flex flex-col items-center gap-3 rounded-2xl border p-4 transition-all ${active === index ? "border-primary bg-primary text-primary-foreground shadow-lg shadow-secondary" : "border-border bg-background text-primary hover:bg-secondary"}`}
          >
            <step.icon className="size-7" aria-hidden="true" />
            <span className="text-xs font-bold">{step.label}</span>
            {index < 3 ? (
              <ArrowRight
                className="absolute top-1/2 -right-3 z-10 hidden size-4 rounded-full bg-card text-primary sm:block"
                aria-hidden="true"
              />
            ) : null}
          </button>
        ))}
      </div>
      <div
        className="mt-7 grid items-start gap-5 rounded-3xl bg-secondary/40 p-6 sm:grid-cols-[3rem_minmax(0,1fr)]"
        aria-live="polite"
      >
        <Icon className="size-10 text-primary" aria-hidden="true" />
        <div>
          <h3 className="font-display text-2xl font-semibold">{current.title}</h3>
          <p className="mt-3 text-sm leading-7 text-muted-foreground">{current.description}</p>
        </div>
      </div>
      <p className="mt-5 text-xs text-muted-foreground">
        Schéma de parcours illustratif, non capture du logiciel.
      </p>
    </div>
  );
}
