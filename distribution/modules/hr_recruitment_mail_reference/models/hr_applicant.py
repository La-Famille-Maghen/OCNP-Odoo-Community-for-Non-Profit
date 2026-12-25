# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from markupsafe import Markup

from odoo import api, models

TO_CONFIRM_CATEGORY_XMLID = (
    "hr_recruitment_mail_reference.hr_applicant_category_triage_needed"
)


class HrApplicant(models.Model):
    _inherit = "hr.applicant"

    @api.model
    def message_new(self, msg_dict, custom_values=None):
        custom_values = dict(custom_values or {})
        match = None
        if "job_id" not in custom_values:
            match = self.env["hr.job"]._match_reference_from_email(
                subject=msg_dict.get("subject"), body=msg_dict.get("body")
            )
            if match["job"]:
                custom_values.update(match["job"]._get_applicant_values())
        applicant = super().message_new(msg_dict, custom_values=custom_values)
        if match:
            applicant._log_reference_match(match)
        return applicant

    def _name_tag_in_company_language(self, category):
        """Tag names cannot be translated in Odoo: give ours the company's
        language the first time it is used. A tag renamed by hand keeps its
        name."""
        original = "Job position to be confirmed"
        env = self.with_context(lang=self.env.company.partner_id.lang).env
        name = env._("Job position to be confirmed")
        if category.name != original or name == original:
            return
        if not category.search_count([("name", "=", name)]):
            category.sudo().name = name

    def _log_reference_match(self, match):
        """Leave a note telling why the application was linked, or not."""
        self.ensure_one()
        env = self.with_context(
            lang=self.env.lang or self.env.company.partner_id.lang
        ).env
        # Job names and references come with an untrusted e-mail: the Markup
        # formatting escapes them.
        job, token = match["job"], match["token"]
        lines = []
        if job:
            lines.append(
                Markup(
                    env._(
                        "Automatically linked to the job position “%(job)s” "
                        "(reference read: %(token)s)."
                    )
                )
                % {"job": job.name, "token": token}
            )
        else:
            if token:
                lines.append(
                    Markup(
                        env._(
                            "Not linked to a job position: the reference read "
                            "(%s) is too uncertain."
                        )
                    )
                    % token
                )
            else:
                lines.append(
                    Markup(
                        env._(
                            "Not linked to a job position: no reference in the "
                            "subject or the body."
                        )
                    )
                )
            category = self.env.ref(
                TO_CONFIRM_CATEGORY_XMLID, raise_if_not_found=False
            )
            if category:
                self._name_tag_in_company_language(category)
                self.categ_ids = [(4, category.id)]
        if match["scores"]:
            scores = Markup(", ").join(
                Markup("{} ({:.3f})").format(candidate.name, score)
                for candidate, score in match["scores"][:3]
            )
            lines.append(Markup(env._("Best similarity scores: %s")) % scores)
        similar = self.search(self._get_similar_applicants_domain()) - self
        if similar:
            names = Markup(", ").join(
                Markup("{}").format(name) for name in similar.mapped("partner_name")
            )
            lines.append(
                Markup(
                    env._(
                        "Other applications that may be from the same person "
                        "(e-mail, phone or LinkedIn): %s."
                    )
                )
                % names
            )
        self.message_post(body=Markup("<br/>").join(lines), subtype_xmlid="mail.mt_note")
