# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import re
import unicodedata

from markupsafe import Markup

from odoo import api, fields, models
from odoo.tools import email_normalize, html2plaintext

from odoo.addons.hr_recruitment_mail_triage.models.hr_applicant import (
    GATEWAY_CONTEXT_KEY,
)

KEYWORDS_PARAM = "hr_recruitment_helpdesk_mgmt.application_keywords"
FORWARDED_XMLID = (
    "hr_recruitment_helpdesk_mgmt.hr_applicant_category_redirected_from_helpdesk"
)


def _fold(text):
    """Lower case without accents, to compare words."""
    text = unicodedata.normalize("NFKD", text or "").replace("\u2019", "'")
    return "".join(c for c in text if not unicodedata.combining(c)).casefold()


class HelpdeskTicket(models.Model):
    _inherit = "helpdesk.ticket"

    applicant_id = fields.Many2one(
        "hr.applicant",
        string="Applicant",
        readonly=True,
        copy=False,
        help="Application created from this ticket.",
    )

    def _message_post_after_hook(self, message, msg_values):
        result = super()._message_post_after_hook(message, msg_values)
        if message.message_type == "email":
            if self.applicant_id:
                self._relay_to_applicant(message)
            else:
                self._forward_to_recruitment(message)
        return result

    def _get_recruitment_env(self):
        """Environment used to translate the notes left on records."""
        lang = self.env.lang or self.env.company.partner_id.lang
        return self.with_context(lang=lang).env

    def _is_private_to_its_team(self):
        self.ensure_one()
        return bool(self.team_id) and self.team_id._is_excluded_from_recruitment()

    def _relay_to_applicant(self, message):
        """A forwarded ticket does not create a second application: what follows
        joins the first one. A ticket restored by hand stays with support."""
        self.ensure_one()
        if self.active or self._is_private_to_its_team():
            return
        applicant = self.applicant_id
        copies = self.env["ir.attachment"]
        for attachment in message.attachment_ids:
            copies |= attachment.copy(
                {"res_model": "hr.applicant", "res_id": applicant.id}
            )
        env = self._get_recruitment_env()
        applicant.message_post(
            body=Markup(env._("New message received on helpdesk ticket #%s."))
            % self.id
            + Markup("<br/><br/>")
            + Markup(message.body or ""),
            attachment_ids=copies.ids,
            subtype_xmlid="mail.mt_note",
        )

    def _get_ticket_pdfs(self):
        self.ensure_one()
        return self.env["ir.attachment"].search(
            [
                ("res_model", "=", "helpdesk.ticket"),
                ("res_id", "=", self.id),
                ("mimetype", "=", "application/pdf"),
            ],
            order="id",
        )

    @api.model
    def _get_default_application_keywords(self):
        """The words of the company's language, English when the module is not
        translated into it."""
        env = self.with_context(lang=self.env.company.partner_id.lang).env
        return env._(
            "job application, applying for, cv, curriculum vitae, resume, "
            "internship, apprenticeship, job offer, recruitment, volunteering"
        )

    @api.model
    def _get_application_keywords_regex(self):
        words = (
            self.env["ir.config_parameter"].sudo().get_param(KEYWORDS_PARAM)
            or self._get_default_application_keywords()
        )
        patterns = [
            r"\s+".join(re.escape(part) for part in _fold(word).split())
            for word in words.split(",")
            if word.strip()
        ]
        return re.compile(r"\b(?:%s)\b" % "|".join(patterns)) if patterns else None

    def _looks_like_job_application(self, message):
        """Both a PDF (the résumé) and application words are needed: a PDF alone
        may be an invoice, words alone a question about recruitment."""
        self.ensure_one()
        if self._is_private_to_its_team():
            return False
        # An e-mail sent by an Odoo (ours or a service's) is a notification,
        # whatever it carries.
        if "-openerp-" in (message.message_id or ""):
            return False
        alias_domain = self.env["mail.alias.domain"]
        if any(
            alias_domain._is_own_notification_address(address)
            for address in (self.partner_email, message.email_from)
        ):
            return False
        if not self._get_ticket_pdfs():
            return False
        keywords = self._get_application_keywords_regex()
        text = "%s %s" % (
            message.subject or self.name or "",
            html2plaintext(self.description) if self.description else "",
        )
        return bool(keywords and keywords.search(_fold(text)))

    def _forward_to_recruitment(self, message, send_ack=True):
        """Turn a ticket that looks like an application into an applicant, and
        archive the ticket.

        :param send_ack: False to run it again on old tickets without writing to
            anyone.
        :return: the applicant created, or an empty recordset.
        """
        self.ensure_one()
        applicants = self.env["hr.applicant"]
        if self.applicant_id or not self._looks_like_job_application(message):
            return applicants.browse()

        description = html2plaintext(self.description) if self.description else ""
        job = self.env["hr.job"]._match_reference_from_email(
            subject=message.subject or self.name, body=description
        )["job"]
        name = (self.partner_name or "").strip()
        if not name and message.email_from:
            name = message.email_from.split("<")[0].strip(' "') or message.email_from
        email = self.partner_email or message.email_from
        values = {
            "partner_name": name,
            "email_from": email_normalize(email) or email,
        }
        if job:
            values.update(job._get_applicant_values())
        # As for the mail gateway: the résumé is not linked yet.
        applicant = applicants.with_context(**{GATEWAY_CONTEXT_KEY: True}).create(
            values
        )
        for attachment in self._get_ticket_pdfs():
            attachment.copy({"res_model": "hr.applicant", "res_id": applicant.id})
        applicant._add_triage_category(
            FORWARDED_XMLID,
            "Forwarded from helpdesk",
            applicant._get_tag_env()._("Forwarded from helpdesk"),
        )

        env = self._get_recruitment_env()
        if job:
            job_note = Markup(env._("Linked to the job position “%s”.")) % job.name
        else:
            job_note = Markup(env._("Not linked to a job position."))
        applicant.message_post(
            body=Markup(
                env._(
                    "Application forwarded from helpdesk ticket #%(id)s "
                    "(“%(name)s”): PDF attached and application words in the "
                    "message. %(job)s<br/><br/><em>Original message:</em><br/>"
                    "%(body)s"
                )
            )
            % {
                "id": self.id,
                "name": self.name,
                "job": job_note,
                "body": Markup(message.body or self.description or ""),
            },
            subtype_xmlid="mail.mt_note",
        )
        self.message_post(
            body=Markup(
                env._(
                    "This ticket looks like a job application (résumé attached): "
                    "forwarded to recruitment as applicant #%s. Ticket archived."
                )
            )
            % applicant.id,
            subtype_xmlid="mail.mt_note",
        )
        self.write({"active": False, "applicant_id": applicant.id})

        if send_ack:
            applicant._maybe_send_acknowledgement()
        return applicant
