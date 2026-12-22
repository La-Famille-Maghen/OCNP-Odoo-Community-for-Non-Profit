import { Link } from "@tanstack/react-router";
import { ArrowRight, ArrowUpRight, Check, ChevronRight, List } from "lucide-react";
import type { EditorialPageContent, EditorialSection } from "@/lib/content";
import { PageHero, StatusPill } from "@/components/page-elements";

function Breadcrumb({ page }: { page: EditorialPageContent }) {
  const isFeature = page.path.startsWith("/fonctionnalites/");

  return (
    <nav aria-label="Fil d’Ariane" className="mb-8 flex flex-wrap items-center gap-2 text-xs">
      <Link to="/" className="font-semibold text-muted-foreground hover:text-primary">
        Accueil
      </Link>
      <ChevronRight className="size-3.5 text-muted-foreground" aria-hidden="true" />
      {isFeature ? (
        <>
          <Link
            to="/fonctionnalites"
            className="font-semibold text-muted-foreground hover:text-primary"
          >
            Fonctionnalités
          </Link>
          <ChevronRight className="size-3.5 text-muted-foreground" aria-hidden="true" />
        </>
      ) : null}
      <span aria-current="page" className="font-bold text-primary">
        {page.eyebrow}
      </span>
    </nav>
  );
}

function SectionLinks({ section }: { section: EditorialSection }) {
  if (!section.links?.length) return null;

  return (
    <div className="mt-7 flex flex-wrap gap-x-6 gap-y-3">
      {section.links.map((link) =>
        "path" in link ? (
          <Link
            key={link.label}
            to={link.path}
            className="inline-flex items-center gap-2 text-sm font-bold text-primary underline decoration-primary/25 underline-offset-4 hover:decoration-primary"
          >
            {link.label} <ArrowRight className="size-4" aria-hidden="true" />
          </Link>
        ) : (
          <a
            key={link.label}
            href={link.url}
            target="_blank"
            rel="noreferrer"
            className="inline-flex items-center gap-2 text-sm font-bold text-primary underline decoration-primary/25 underline-offset-4 hover:decoration-primary"
          >
            {link.label} <ArrowUpRight className="size-4" aria-hidden="true" />
          </a>
        ),
      )}
    </div>
  );
}

function ContentSection({ section, index }: { section: EditorialSection; index: number }) {
  return (
    <section
      id={section.id}
      aria-labelledby={`${section.id}-title`}
      className="scroll-mt-36 border-b border-border py-12 first:pt-0 last:border-0 last:pb-0 sm:py-14"
    >
      <p className="text-xs font-bold tracking-[0.16em] text-primary uppercase">
        {String(index + 1).padStart(2, "0")} · {section.eyebrow}
      </p>
      <h2
        id={`${section.id}-title`}
        className="mt-4 max-w-3xl font-display text-3xl leading-tight font-semibold tracking-[-0.025em] text-balance sm:text-4xl"
      >
        {section.title}
      </h2>
      {section.intro ? (
        <p className="mt-5 max-w-3xl text-base leading-8 text-muted-foreground">{section.intro}</p>
      ) : null}
      {section.paragraphs?.length ? (
        <div className="mt-6 max-w-3xl space-y-5 text-base leading-8 text-muted-foreground">
          {section.paragraphs.map((paragraph) => (
            <p key={paragraph}>{paragraph}</p>
          ))}
        </div>
      ) : null}
      {section.cards?.length ? (
        <div className="mt-8 grid gap-4 sm:grid-cols-2">
          {section.cards.map((card) => (
            <article
              key={card.title}
              className="rounded-3xl border border-border bg-card p-6 shadow-sm shadow-secondary/30"
            >
              {card.tag ? (
                <p className="mb-3 text-[0.68rem] font-bold tracking-[0.12em] text-primary uppercase">
                  {card.tag}
                </p>
              ) : null}
              <h3 className="font-display text-xl leading-7 font-semibold">{card.title}</h3>
              <p className="mt-3 text-sm leading-7 text-muted-foreground">{card.text}</p>
            </article>
          ))}
        </div>
      ) : null}
      {section.steps?.length ? (
        <ol className="mt-8 space-y-4">
          {section.steps.map((step, stepIndex) => (
            <li
              key={step.title}
              className="grid gap-4 rounded-2xl bg-secondary/45 p-5 sm:grid-cols-[2.5rem_1fr] sm:p-6"
            >
              <span className="flex size-9 items-center justify-center rounded-full bg-primary font-display text-sm font-semibold text-primary-foreground">
                {stepIndex + 1}
              </span>
              <div>
                {step.tag ? (
                  <p className="mb-1 text-[0.68rem] font-bold tracking-[0.12em] text-primary uppercase">
                    {step.tag}
                  </p>
                ) : null}
                <h3 className="font-display text-lg font-semibold">{step.title}</h3>
                <p className="mt-2 text-sm leading-7 text-muted-foreground">{step.text}</p>
              </div>
            </li>
          ))}
        </ol>
      ) : null}
      {section.bullets?.length ? (
        <ul className="mt-7 grid gap-3">
          {section.bullets.map((bullet) => (
            <li
              key={bullet}
              className="flex gap-3 rounded-2xl border border-border bg-card p-4 text-sm leading-7 text-muted-foreground"
            >
              <Check className="mt-1 size-5 shrink-0 text-primary" aria-hidden="true" />
              <span>{bullet}</span>
            </li>
          ))}
        </ul>
      ) : null}
      {section.table ? (
        <div className="mt-8">
          <div className="grid gap-4 md:hidden">
            {section.table.rows.map((row) => (
              <article key={row[0]} className="rounded-2xl border border-border bg-card p-5">
                {row.map((cell, cellIndex) => (
                  <div
                    key={`${cellIndex}-${cell}`}
                    className="border-b border-border py-3 first:pt-0 last:border-0 last:pb-0"
                  >
                    <p className="text-[0.65rem] font-bold tracking-[0.1em] text-primary uppercase">
                      {section.table?.headers[cellIndex]}
                    </p>
                    <p className="mt-1.5 text-sm leading-6 text-muted-foreground">{cell}</p>
                  </div>
                ))}
              </article>
            ))}
          </div>
          <div className="hidden overflow-x-auto rounded-2xl border border-border md:block">
            <table className="w-full border-collapse bg-card text-left text-sm">
              <thead className="bg-secondary/65">
                <tr>
                  {section.table.headers.map((header) => (
                    <th key={header} scope="col" className="px-5 py-4 font-bold text-foreground">
                      {header}
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {section.table.rows.map((row) => (
                  <tr key={row[0]} className="border-t border-border align-top">
                    {row.map((cell, cellIndex) => (
                      <td
                        key={`${cellIndex}-${cell}`}
                        className={`px-5 py-4 leading-6 ${cellIndex === 0 ? "font-semibold text-foreground" : "text-muted-foreground"}`}
                      >
                        {cell}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      ) : null}
      {section.callout ? (
        <aside className="mt-8 rounded-3xl border border-footer-line bg-footer p-6 text-footer-foreground sm:p-8">
          <h3 className="font-display text-xl font-semibold">{section.callout.title}</h3>
          <p className="mt-3 text-sm leading-7 text-footer-muted">{section.callout.text}</p>
        </aside>
      ) : null}
      <SectionLinks section={section} />
    </section>
  );
}

export function EditorialPage({ page }: { page: EditorialPageContent }) {
  return (
    <>
      <PageHero
        eyebrow={page.eyebrow}
        title={page.title}
        description={page.description}
        breadcrumb={<Breadcrumb page={page} />}
        aside={<StatusPill>{page.status ?? "Comprendre le projet et ses limites"}</StatusPill>}
      />
      <div className="mx-auto grid max-w-7xl gap-12 px-5 py-14 sm:px-8 sm:py-20 lg:grid-cols-[15rem_1fr] lg:px-12">
        <aside className="lg:sticky lg:top-32 lg:self-start">
          <nav
            aria-label="Sommaire de la page"
            className="rounded-2xl border border-border bg-card p-5"
          >
            <p className="flex items-center gap-2 text-xs font-bold tracking-[0.12em] text-primary uppercase">
              <List className="size-4" /> Sommaire
            </p>
            <ol className="mt-4 grid gap-1">
              {page.sections.map((section, index) => (
                <li key={section.id}>
                  <a
                    href={`#${section.id}`}
                    className="flex gap-3 rounded-lg px-2 py-2 text-xs leading-5 font-semibold text-muted-foreground hover:bg-secondary hover:text-primary"
                  >
                    <span className="text-primary">{String(index + 1).padStart(2, "0")}</span>
                    {section.eyebrow}
                  </a>
                </li>
              ))}
            </ol>
          </nav>
        </aside>
        <div className="min-w-0 max-w-4xl">
          {page.sections.map((section, index) => (
            <ContentSection key={section.id} section={section} index={index} />
          ))}
        </div>
      </div>
      <section className="border-t border-border bg-card">
        <div className="mx-auto max-w-7xl px-5 py-14 sm:px-8 lg:px-12">
          <h2 className="font-display text-2xl font-semibold">Poursuivre votre lecture</h2>
          <div className="mt-7 grid gap-4 md:grid-cols-3">
            {page.related.map((item) => (
              <Link
                key={item.path}
                to={item.path}
                className="group rounded-2xl border border-border bg-background p-6 transition-colors hover:border-primary"
              >
                <h3 className="font-display text-lg font-semibold group-hover:text-primary">
                  {item.title}
                </h3>
                <p className="mt-2 text-sm leading-6 text-muted-foreground">{item.text}</p>
                <span className="mt-4 inline-flex items-center gap-2 text-xs font-bold text-primary">
                  Lire la page <ArrowRight className="size-4" />
                </span>
              </Link>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
