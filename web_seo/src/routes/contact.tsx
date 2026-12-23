import { useState, type FormEvent, type MouseEvent } from "react";
import { createFileRoute } from "@tanstack/react-router";
import {
  ArrowUpRight,
  Building2,
  Check,
  Clipboard,
  Github,
  Mail,
  MapPin,
  Send,
  ShieldAlert,
} from "lucide-react";
import { toast } from "sonner";
import { PageHero, SectionHeading } from "@/components/page-elements";
import { CONTACT_EMAIL, GITHUB_URL } from "@/lib/content";
import { createPageHead } from "@/lib/seo";

export const Route = createFileRoute("/contact")({
  staticData: { sitemap: true },
  head: () =>
    createPageHead(
      "Contact — Écrire à l’équipe OCNP",
      "Contactez La Famille Maghen au sujet d’OCNP : question sur le projet, proposition de contribution, expertise associative ou signalement de sécurité.",
      "/contact",
    ),
  component: ContactPage,
});

function ContactPage() {
  const [copied, setCopied] = useState(false);

  async function copyEmail() {
    try {
      await navigator.clipboard.writeText(CONTACT_EMAIL);
      setCopied(true);
      toast.success("Adresse e-mail copiée");
      window.setTimeout(() => setCopied(false), 2000);
    } catch {
      toast.error("Copie impossible. Vous pouvez sélectionner l’adresse affichée.");
    }
  }

  function composeMessage(form: HTMLFormElement) {
    const data = new FormData(form);
    const name = String(data.get("name") || "");
    const email = String(data.get("email") || "");
    const organization = String(data.get("organization") || "Non renseignée");
    const subject = String(data.get("subject") || "Question au sujet d’OCNP");
    const profile = String(data.get("profile") || "Non renseigné");
    const message = String(data.get("message") || "");
    const body = [
      `Bonjour l’équipe OCNP,`,
      "",
      message,
      "",
      "—",
      `Nom : ${name}`,
      `E-mail : ${email}`,
      `Organisation : ${organization}`,
      `Profil : ${profile}`,
    ].join("\n");
    return { subject: `[OCNP] ${subject}`, body };
  }

  function prepareEmail(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const { subject, body } = composeMessage(event.currentTarget);
    toast.info("Si votre messagerie ne s’ouvre pas, utilisez « Copier le message ».");
    window.location.href = `mailto:${CONTACT_EMAIL}?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
  }

  async function copyMessage(event: MouseEvent<HTMLButtonElement>) {
    const form = event.currentTarget.form;
    if (!form?.reportValidity()) return;
    const { subject, body } = composeMessage(form);
    try {
      await navigator.clipboard.writeText(`À : ${CONTACT_EMAIL}\nObjet : ${subject}\n\n${body}`);
      toast.success("Message copié : collez-le dans votre messagerie.");
    } catch {
      toast.error(`Copie impossible. Vous pouvez écrire directement à ${CONTACT_EMAIL}.`);
    }
  }

  return (
    <>
      <PageHero
        eyebrow="Contact"
        title="Parlons de vos besoins ou de votre contribution."
        description="Une question sur le projet, une compétence à partager ou un retour du terrain ? Préparez votre message ci-dessous : votre logiciel de messagerie s’ouvrira avec toutes les informations."
        aside={
          <a
            href={`mailto:${CONTACT_EMAIL}`}
            className="inline-flex items-center gap-2 font-semibold text-primary"
          >
            <Mail className="size-5" /> {CONTACT_EMAIL}
          </a>
        }
      />

      <section className="mx-auto grid max-w-7xl gap-12 px-5 py-16 sm:px-8 lg:grid-cols-[1.2fr_0.8fr] lg:px-12 lg:py-24">
        <div>
          <SectionHeading
            eyebrow="Votre message"
            title="Quelques repères pour bien vous répondre."
            description="Aucune donnée n’est enregistrée par ce site. À la validation, votre messagerie s’ouvre et vous gardez la main sur l’envoi."
          />
          <form
            onSubmit={prepareEmail}
            className="mt-9 rounded-3xl border border-border bg-card p-6 sm:p-8"
          >
            <div className="grid gap-5 sm:grid-cols-2">
              <div>
                <label htmlFor="name" className="field-label">
                  Nom et prénom *
                </label>
                <input
                  id="name"
                  name="name"
                  required
                  autoComplete="name"
                  className="form-field"
                  placeholder="Votre nom"
                />
              </div>
              <div>
                <label htmlFor="email" className="field-label">
                  Votre e-mail *
                </label>
                <input
                  id="email"
                  name="email"
                  type="email"
                  required
                  autoComplete="email"
                  className="form-field"
                  placeholder="vous@exemple.org"
                />
              </div>
              <div>
                <label htmlFor="organization" className="field-label">
                  Association ou organisation
                </label>
                <input
                  id="organization"
                  name="organization"
                  autoComplete="organization"
                  className="form-field"
                  placeholder="Nom de votre structure"
                />
              </div>
              <div>
                <label htmlFor="profile" className="field-label">
                  Votre profil *
                </label>
                <select id="profile" name="profile" required defaultValue="" className="form-field">
                  <option value="" disabled>
                    Choisir un profil
                  </option>
                  <option>Responsable associatif ou bénévole</option>
                  <option>Développement Python / Odoo</option>
                  <option>Infrastructure et sécurité</option>
                  <option>Tests et qualité</option>
                  <option>Design et accessibilité</option>
                  <option>Documentation et formation</option>
                  <option>Comptabilité, juridique ou RGPD</option>
                  <option>Partenaire ou institution</option>
                  <option>Autre profil</option>
                </select>
              </div>
            </div>
            <div className="mt-5">
              <label htmlFor="subject" className="field-label">
                Objet de votre message *
              </label>
              <select id="subject" name="subject" required defaultValue="" className="form-field">
                <option value="" disabled>
                  Choisir un sujet
                </option>
                <option>Question sur le projet</option>
                <option>Proposition de contribution bénévole</option>
                <option>Partage d’un besoin associatif</option>
                <option>Proposition de partenariat</option>
                <option>Participation future comme association pilote</option>
                <option>Question sur ce site ou vos données</option>
                <option>Signalement de sécurité</option>
                <option>Autre demande</option>
              </select>
            </div>
            <div className="mt-5">
              <label htmlFor="message" className="field-label">
                Votre message *
              </label>
              <textarea
                id="message"
                name="message"
                required
                minLength={20}
                rows={7}
                className="form-field resize-y"
                placeholder="Décrivez votre question, votre expérience, les tâches qui vous intéressent et vos disponibilités…"
              />
            </div>
            <div className="mt-6 flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
              <p className="max-w-sm text-xs leading-5 text-muted-foreground">
                N’incluez aucun mot de passe, secret ou donnée personnelle d’une autre personne.
              </p>
              <div className="flex shrink-0 flex-col gap-3">
                <button type="submit" className="button-primary">
                  Préparer l’e-mail <Send className="size-4" />
                </button>
                <button type="button" onClick={copyMessage} className="button-secondary">
                  Copier le message <Clipboard className="size-4" />
                </button>
              </div>
            </div>
            <p className="mt-4 text-xs leading-5 text-muted-foreground">
              Rien ne s’ouvre ? Copiez le message, puis collez-le dans votre messagerie, à l’adresse{" "}
              {CONTACT_EMAIL}.
            </p>
          </form>
        </div>

        <aside className="space-y-5 lg:pt-24">
          <div className="rounded-3xl bg-secondary/55 p-7">
            <Mail className="size-6 text-primary" />
            <h2 className="mt-4 font-display text-xl font-semibold">Écrire directement</h2>
            <p className="mt-3 text-sm leading-7 text-muted-foreground">
              Vous préférez utiliser votre propre messagerie sans remplir le formulaire ?
            </p>
            <a
              href={`mailto:${CONTACT_EMAIL}`}
              className="mt-4 block break-all text-sm font-bold text-primary"
            >
              {CONTACT_EMAIL}
            </a>
            <button
              type="button"
              onClick={copyEmail}
              className="mt-4 inline-flex items-center gap-2 text-xs font-bold text-primary"
            >
              {copied ? <Check className="size-4" /> : <Clipboard className="size-4" />}
              {copied ? "Adresse copiée" : "Copier l’adresse"}
            </button>
          </div>
          <div className="rounded-3xl border border-border bg-card p-7">
            <Building2 className="size-6 text-primary" />
            <h2 className="mt-4 font-display text-xl font-semibold">La Famille Maghen</h2>
            <p className="mt-3 text-sm leading-7 text-muted-foreground">
              Association loi 1901
              <br />
              Économie Sociale et Solidaire
              <br />
              Laboratoire d’Innovation Familiale
            </p>
            <div className="mt-5 space-y-3 text-xs leading-6 text-muted-foreground">
              <p className="flex gap-3">
                <MapPin className="mt-1 size-4 shrink-0 text-primary" />
                <span>Siège : 3 B Rue Brueys, 34000 Montpellier</span>
              </p>
              <p className="flex gap-3">
                <MapPin className="mt-1 size-4 shrink-0 text-primary" />
                <span>Gestion : 01 Parc de l’Étoile, 67100 Strasbourg</span>
              </p>
            </div>
          </div>
          <a
            href={GITHUB_URL}
            target="_blank"
            rel="noreferrer"
            className="flex items-center justify-between rounded-3xl border border-border bg-card p-6 transition-colors hover:border-primary"
          >
            <span className="flex items-center gap-3">
              <Github className="size-6 text-primary" />
              <span>
                <span className="block text-sm font-bold">Projet sur GitHub</span>
                <span className="text-xs text-muted-foreground">
                  Dépôt et futures contributions
                </span>
              </span>
            </span>
            <ArrowUpRight className="size-4 text-primary" />
          </a>
          <div className="flex gap-4 rounded-2xl border border-primary/20 bg-soft p-5">
            <ShieldAlert className="size-5 shrink-0 text-primary" />
            <p className="text-xs leading-6 text-muted-foreground">
              <strong className="text-foreground">Sécurité :</strong> ne publiez pas de
              vulnérabilité détaillée dans une issue publique. Choisissez « Signalement de sécurité
              » dans le formulaire.
            </p>
          </div>
        </aside>
      </section>
    </>
  );
}
