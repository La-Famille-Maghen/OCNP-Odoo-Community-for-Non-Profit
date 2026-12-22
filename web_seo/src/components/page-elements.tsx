import type { ReactNode } from "react";

export function Eyebrow({ children }: { children: ReactNode }) {
  return (
    <p className="mb-5 flex items-center gap-3 text-xs font-bold tracking-[0.18em] text-primary uppercase">
      <span className="h-px w-7 bg-primary" aria-hidden="true" />
      {children}
    </p>
  );
}

export function SectionHeading({
  eyebrow,
  title,
  description,
  align = "left",
}: {
  eyebrow: string;
  title: string;
  description?: string;
  align?: "left" | "center";
}) {
  return (
    <div className={align === "center" ? "mx-auto max-w-3xl text-center" : "max-w-3xl"}>
      <div className={align === "center" ? "flex justify-center" : ""}>
        <Eyebrow>{eyebrow}</Eyebrow>
      </div>
      <h2 className="font-display text-3xl leading-[1.12] font-semibold tracking-[-0.035em] text-balance sm:text-4xl lg:text-[2.75rem]">
        {title}
      </h2>
      {description ? (
        <p className="mt-5 text-base leading-8 text-muted-foreground sm:text-lg">{description}</p>
      ) : null}
    </div>
  );
}

export function PageHero({
  eyebrow,
  title,
  description,
  aside,
  breadcrumb,
}: {
  eyebrow: string;
  title: string;
  description: string;
  aside?: ReactNode;
  breadcrumb?: ReactNode;
}) {
  return (
    <section className="page-intro relative overflow-hidden border-b border-border/80">
      <div className="hero-orb hero-orb-one" aria-hidden="true" />
      <div className="hero-orb hero-orb-two" aria-hidden="true" />
      <div className="relative mx-auto grid max-w-7xl gap-12 px-5 py-16 sm:px-8 sm:py-20 lg:grid-cols-[1fr_0.42fr] lg:items-end lg:px-12 lg:py-24">
        <div className="max-w-4xl">
          {breadcrumb}
          <Eyebrow>{eyebrow}</Eyebrow>
          <h1 className="font-display text-4xl leading-[1.04] font-semibold tracking-[-0.045em] text-balance sm:text-5xl lg:text-6xl">
            {title}
          </h1>
          <p className="mt-7 max-w-2xl text-lg leading-8 text-muted-foreground">{description}</p>
        </div>
        {aside ? <div className="lg:pb-1">{aside}</div> : null}
      </div>
    </section>
  );
}

export function StatusPill({ children = "OCNP 19 · En test interne" }: { children?: ReactNode }) {
  return (
    <span className="inline-flex items-center gap-2 rounded-full border border-primary/20 bg-accent px-3.5 py-2 text-xs font-bold text-accent-foreground">
      <span className="status-glow size-2 rounded-full bg-brand-magenta" aria-hidden="true" />
      {children}
    </span>
  );
}
