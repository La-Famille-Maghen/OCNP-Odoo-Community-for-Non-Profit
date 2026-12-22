import { Camera, FileCheck2, FlaskConical, HeartHandshake, Sparkles } from "lucide-react";

export function ProjectIllustration({ kind }: { kind: "lab" | "photo" | "welcome" }) {
  const Icon = kind === "lab" ? FlaskConical : kind === "photo" ? Camera : FileCheck2;
  return (
    <div className={`project-art project-art-${kind}`} aria-hidden="true">
      <div className="project-orbit project-orbit-one" />
      <div className="project-orbit project-orbit-two" />
      <span className="art-spark art-spark-one">
        <Sparkles className="size-7" />
      </span>
      <span className="art-spark art-spark-two">
        <HeartHandshake className="size-8" />
      </span>
      <div className="art-object">
        <Icon className="size-20 stroke-[1.3] sm:size-24" />
      </div>
      {kind === "photo" ? (
        <div className="art-photo-lines">
          <span />
          <span />
          <span />
        </div>
      ) : null}
      {kind === "lab" ? (
        <>
          <span className="art-bubble art-bubble-one" />
          <span className="art-bubble art-bubble-two" />
        </>
      ) : null}
      {kind === "welcome" ? (
        <div className="art-welcome-lines">
          <span />
          <span />
          <span />
        </div>
      ) : null}
    </div>
  );
}
