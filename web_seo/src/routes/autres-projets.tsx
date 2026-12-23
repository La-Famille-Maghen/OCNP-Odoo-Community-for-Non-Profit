import { createFileRoute, Link } from "@tanstack/react-router";
import { ArrowRight, ArrowUpRight, Compass, HeartHandshake, Sprout } from "lucide-react";
import { PageHero, SectionHeading } from "@/components/page-elements";
import { ProjectIllustration } from "@/components/project-illustration";
import { createPageHead } from "@/lib/seo";

export const Route = createFileRoute("/autres-projets")({
  staticData: { sitemap: true },
  head: () =>
    createPageHead(
      "Autres Projets — L’innovation solidaire de La Famille Maghen",
      "Découvrez le Laboratoire d’Innovation Familiale, e-PhotoID Express et le livret d’accueil de La Famille Maghen : des initiatives complémentaires à OCNP.",
      "/autres-projets",
    ),
  component: OtherProjectsPage,
});
const projects = [
  {
    kind: "lab" as const,
    tag: "Recherche · incubation · transmission",
    title: "Laboratoire d’Innovation Familiale",
    text: "Le laboratoire fait émerger les projets à partir des obstacles administratifs, numériques et sociaux rencontrés par les familles. Il croise générations, métiers et partenaires pour expérimenter des solutions utiles.",
    bullets: [
      "Observer un besoin réel avant de proposer un outil",
      "Prototyper avec sobriété et apprendre collectivement",
      "Documenter les résultats avant de préparer le déploiement",
    ],
    url: "https://maghen.fr/projets/",
    label: "Découvrir les initiatives Maghen",
  },
  {
    kind: "photo" as const,
    tag: "Accès aux démarches d’identité",
    title: "e-PhotoID Express",
    text: "Un service numérique solidaire de photos d’identité officielles en ligne. Il vise à rendre les démarches plus accessibles et à accompagner les personnes confrontées à la fracture administrative.",
    bullets: [
      "Un parcours guidé pour préparer sa photo",
      "Des indications adaptées au document demandé",
      "Un service complémentaire aux outils de gestion OCNP",
    ],
    url: "https://e-photo-id-express.maghen.org/",
    label: "Explorer e-PhotoID Express",
  },
  {
    kind: "welcome" as const,
    tag: "Ressource transversale · accueil",
    title: "Le livret d’accueil unique",
    text: "Ce support interactif présente un cadre commun pour des engagements pluriels : missions, règles, sécurité et accès utiles. Ce n’est pas un autre logiciel OCNP, mais une ressource pour comprendre l’organisation de La Famille Maghen.",
    bullets: [
      "Accueillir bénévoles, membres, stagiaires et partenaires",
      "Donner des repères sur les responsabilités et les règles communes",
      "Relier chaque engagement au projet associatif",
    ],
    url: "https://maghen.fr/engagements/nous-rejoindre/livret-acceuil-unique-depliant-interactif/",
    label: "Ouvrir le livret interactif",
  },
];
function OtherProjectsPage() {
  return (
    <>
      <PageHero
        eyebrow="Autres Projets"
        title="Plusieurs initiatives. Une même idée de la solidarité."
        description="OCNP s’inscrit dans l’écosystème de La Famille Maghen. Le laboratoire apporte la méthode, e-PhotoID Express facilite les démarches d’identité, et le livret d’accueil donne un cadre commun aux engagements."
        aside={
          <div className="rounded-3xl bg-secondary/60 p-7">
            <HeartHandshake className="size-12 text-primary" />
            <p className="mt-5 font-display text-2xl font-semibold">
              L’innovation part du terrain.
            </p>
            <p className="mt-3 text-sm leading-7 text-muted-foreground">
              Des solutions utiles, accessibles et conçues pour renforcer l’autonomie.
            </p>
          </div>
        }
      />
      <section className="mx-auto max-w-7xl space-y-10 px-5 py-16 sm:px-8 lg:px-12">
        {projects.map((project, index) => (
          <article
            key={project.title}
            className="project-showcase grid overflow-hidden rounded-[2rem] border border-border bg-card lg:grid-cols-[0.85fr_1.15fr]"
          >
            <ProjectIllustration kind={project.kind} />
            <div className="p-7 sm:p-10 lg:p-12">
              <p className="text-xs font-bold tracking-[0.12em] text-primary uppercase">
                0{index + 1} · {project.tag}
              </p>
              <h2 className="mt-4 font-display text-3xl font-semibold tracking-tight sm:text-4xl">
                {project.title}
              </h2>
              <p className="mt-5 leading-8 text-muted-foreground">{project.text}</p>
              <ul className="mt-5 space-y-3">
                {project.bullets.map((text) => (
                  <li key={text} className="flex gap-3 text-sm leading-7 text-muted-foreground">
                    <Sprout className="mt-1 size-4 shrink-0 text-primary" />
                    {text}
                  </li>
                ))}
              </ul>
              <a
                href={project.url}
                target="_blank"
                rel="noreferrer"
                className="button-primary mt-7"
              >
                {project.label}
                <ArrowUpRight className="size-4" />
              </a>
            </div>
          </article>
        ))}
      </section>
      <section className="mx-auto max-w-7xl px-5 pb-16 sm:px-8 lg:px-12">
        <SectionHeading eyebrow="Dans le même portefeuille" title="Deux autres initiatives." />
        <div className="mt-8 grid gap-5 md:grid-cols-2">
          {[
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
          ].map((item) => (
            <article key={item.title} className="rounded-3xl border border-border bg-card p-7">
              <p className="text-xs font-bold tracking-[0.12em] text-primary uppercase">
                {item.tag}
              </p>
              <h3 className="mt-3 font-display text-2xl font-semibold">{item.title}</h3>
              <p className="mt-3 text-sm leading-7 text-muted-foreground">{item.text}</p>
            </article>
          ))}
        </div>
      </section>
      <section className="border-y border-border bg-secondary/40">
        <div className="mx-auto max-w-7xl px-5 py-16 sm:px-8 lg:px-12">
          <SectionHeading
            eyebrow="Ce qui nous relie"
            title="Observer, expérimenter, transmettre."
            description="Les projets présentés sur maghen.fr partagent une attention à l’autonomie, à la protection des utilisateurs et à la transmission des compétences."
          />
          <div className="mt-8 grid gap-5 md:grid-cols-3">
            {[
              {
                icon: Compass,
                title: "Un besoin concret",
                text: "Partir des difficultés rencontrées, plutôt que d’une technologie à imposer.",
              },
              {
                icon: HeartHandshake,
                title: "Une démarche collective",
                text: "Faire coopérer bénévoles, étudiants, personnes expérimentées et partenaires.",
              },
              {
                icon: Sprout,
                title: "Une progression documentée",
                text: "Tester l’utilité, comprendre les limites et préparer une continuité durable.",
              },
            ].map((item) => (
              <div key={item.title} className="rounded-3xl bg-card p-7">
                <item.icon className="size-7 text-primary" />
                <h3 className="mt-5 font-display text-xl font-semibold">{item.title}</h3>
                <p className="mt-3 text-sm leading-7 text-muted-foreground">{item.text}</p>
              </div>
            ))}
          </div>
          <div className="mt-8 flex flex-wrap gap-3">
            <Link to="/association" className="button-secondary">
              La Famille Maghen
              <ArrowRight className="size-4" />
            </Link>
            <Link to="/projet" className="button-secondary">
              Revenir au projet OCNP
              <ArrowRight className="size-4" />
            </Link>
          </div>
          <p className="mt-7 text-xs leading-6 text-muted-foreground">
            Sources :{" "}
            <a href="https://maghen.fr/projets/" className="underline">
              maghen.fr/projets
            </a>
            ,{" "}
            <a href="https://e-photo-id-express.maghen.org/" className="underline">
              site e-PhotoID Express
            </a>{" "}
            et livret d’accueil de La Famille Maghen. Illustrations symboliques, non captures des
            services.
          </p>
        </div>
      </section>
    </>
  );
}
