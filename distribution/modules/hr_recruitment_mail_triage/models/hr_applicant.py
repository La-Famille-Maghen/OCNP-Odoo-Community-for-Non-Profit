# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import logging
import re

from markupsafe import Markup

from odoo import api, fields, models
from odoo.tools import html2plaintext

_logger = logging.getLogger(__name__)

_PREFIX = "hr_recruitment_mail_triage."
SEND_ACK_PARAM = _PREFIX + "send_ack_enabled"
RELAY_RECOVERY_PARAM = _PREFIX + "relay_identity_recovery_enabled"
RELAY_NAME_PATTERN_PARAM = _PREFIX + "relay_name_pattern"
PLATFORM_NAMES_PARAM = _PREFIX + "platform_names"
PUBLIC_DOMAINS_PARAM = _PREFIX + "public_email_domains"

# Set while the mail gateway creates an application: its attachments are not
# linked yet, so the decision waits for the message that brings them.
GATEWAY_CONTEXT_KEY = "recruitment_mail_gateway"

ACK_TEMPLATE_XMLID = _PREFIX + "mail_template_application_ack"
NOT_AN_APPLICATION_XMLID = _PREFIX + "hr_applicant_category_not_a_candidacy"
RELAYED_XMLID = _PREFIX + "hr_applicant_category_relay_masked"
RECOVERED_XMLID = _PREFIX + "hr_applicant_category_relay_identity_recovered"

# Sender name written by a relay: "'Original sender' via Alias - Company".
_RELAY_ENVELOPE_RE = re.compile(r"^'.+' via .+$")
_EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")

DEFAULT_RELAY_NAME_PATTERN = (
    r"^.+?:\s*(?P<name>.+?)\s+(?:has\s+)?applied\s+(?:to|for)\b"
)
DEFAULT_PLATFORM_NAMES = ("indeed", "linkedin", "glassdoor", "monster")
# A relayed applicant's address is only trusted on a consumer e-mail provider:
# it can then be neither the job board's nor ours.
DEFAULT_PUBLIC_EMAIL_DOMAINS = (
    "free.fr",
    "gmail.com",
    "gmx.fr",
    "hotmail.com",
    "hotmail.fr",
    "icloud.com",
    "laposte.net",
    "live.com",
    "live.fr",
    "orange.fr",
    "outlook.com",
    "outlook.fr",
    "proton.me",
    "protonmail.com",
    "sfr.fr",
    "wanadoo.fr",
    "yahoo.com",
    "yahoo.fr",
)


class HrApplicant(models.Model):
    _inherit = "hr.applicant"

    ack_sent = fields.Boolean(
        string="Acknowledgement Handled",
        copy=False,
        help="The decision about the acknowledgement of receipt is taken once "
        "per application: sent, refused with a reason, or disabled.",
    )
    relay_identity_recovery_attempted = fields.Boolean(
        string="Identity Recovery Attempted",
        copy=False,
        help="The name and e-mail hidden by a relay are searched only once.",
    )

    @api.model
    def message_new(self, msg_dict, custom_values=None):
        applicants = self.with_context(**{GATEWAY_CONTEXT_KEY: True})
        return super(HrApplicant, applicants).message_new(
            msg_dict, custom_values=custom_values
        )

    @api.model_create_multi
    def create(self, vals_list):
        applicants = super().create(vals_list)
        if not self.env.context.get(GATEWAY_CONTEXT_KEY):
            # Web form, manual entry: nothing more is expected before deciding.
            for applicant in applicants:
                applicant._maybe_send_acknowledgement()
        return applicants

    def _message_post_after_hook(self, message, msg_values):
        result = super()._message_post_after_hook(message, msg_values)
        if (
            self.env.context.get(GATEWAY_CONTEXT_KEY)
            and message.message_type == "email"
            and not self.ack_sent
        ):
            self._maybe_send_acknowledgement(message)
        return result

    def _get_triage_env(self):
        """Environment used to translate the notes left on applications."""
        lang = self.env.lang or self.env.company.partner_id.lang
        return self.with_context(lang=lang).env

    @api.model
    def _is_triage_param_on(self, key):
        value = self.env["ir.config_parameter"].sudo().get_param(key)
        return str(value).strip().lower() in ("1", "true")

    @api.model
    def _get_triage_param_list(self, key):
        value = self.env["ir.config_parameter"].sudo().get_param(key) or ""
        return [item.strip().lower() for item in value.split(",") if item.strip()]

    def _get_tag_env(self):
        """Environment in the company's language, for names shared by all."""
        return self.with_context(lang=self.env.company.partner_id.lang).env

    def _add_triage_category(self, xmlid, original, translated):
        """Add one of our tags to the application.

        Tag names cannot be translated in Odoo: ours takes the company's
        language the first time it is used. A tag renamed by hand keeps its
        name.

        :param original: the name the tag was created with.
        :param translated: that name in the company's language.
        """
        category = self.env.ref(xmlid, raise_if_not_found=False)
        if not category:
            return
        if (
            category.name == original
            and translated != original
            and not category.search_count([("name", "=", translated)])
        ):
            category.sudo().name = translated
        self.categ_ids = [(4, category.id)]

    def _maybe_send_acknowledgement(self, message=None):
        """Send the acknowledgement of receipt, once, if the application is one.

        :param message: the incoming e-mail. Without it (web form, manual
            entry), there is nothing to sort.
        """
        self.ensure_one()
        if self.ack_sent or not self.email_from:
            return
        if message is not None:
            reason = self._get_non_application_reason(message)
            if reason:
                self.ack_sent = True
                self._flag_not_an_application(reason)
                return
            if _RELAY_ENVELOPE_RE.match((self.partner_name or "").strip()):
                if not self.relay_identity_recovery_attempted:
                    self.relay_identity_recovery_attempted = True
                    if self._recover_relayed_identity(message):
                        # Decide again with the applicant's own identity.
                        self._maybe_send_acknowledgement(message)
                        return
                self.ack_sent = True
                self._flag_relayed_sender()
                return
        # Set before posting anything: our own notes come back through the hook.
        self.ack_sent = True
        if not self._is_triage_param_on(SEND_ACK_PARAM):
            env = self._get_triage_env()
            self.message_post(
                body=env._(
                    "Acknowledgement of receipt not sent: it is not enabled "
                    "(system parameter %s).",
                    SEND_ACK_PARAM,
                ),
                subtype_xmlid="mail.mt_note",
            )
            return
        template = self.env.ref(ACK_TEMPLATE_XMLID, raise_if_not_found=False)
        if template:
            template.send_mail(self.id, force_send=True)

    def _get_application_pdf(self):
        self.ensure_one()
        return self.env["ir.attachment"].search(
            [
                ("res_model", "=", "hr.applicant"),
                ("res_id", "=", self.id),
                ("mimetype", "=", "application/pdf"),
            ],
            order="id",
            limit=1,
        )

    def _get_non_application_reason(self, message):
        """Why an incoming e-mail is probably not an application (notification,
        newsletter, our own acknowledgement coming back), or None.

        A PDF, the résumé, is what tells real applications from the noise a
        recruitment alias receives."""
        self.ensure_one()
        env = self._get_triage_env()
        if not self._get_application_pdf():
            return env._("no PDF attached")
        if self.env["mail.alias.domain"]._is_own_notification_address(self.email_from):
            return env._(
                "the sender is one of our own notification addresses (%s)",
                self.email_from,
            )
        if self._is_acknowledgement_subject(message.subject):
            return env._("the subject is that of our acknowledgement of receipt")
        return None

    def _is_acknowledgement_subject(self, subject):
        template = self.env.ref(ACK_TEMPLATE_XMLID, raise_if_not_found=False)
        if not subject or not template:
            return False
        for code, _name in self.env["res.lang"].get_installed():
            # Only the fixed beginning of the subject can be recognised.
            prefix = (template.with_context(lang=code).subject or "").split("{{")[0]
            if len(prefix.strip()) >= 10 and subject.startswith(prefix.strip()):
                return True
        return False

    def _flag_not_an_application(self, reason):
        self.ensure_one()
        env = self._get_triage_env()
        self._add_triage_category(
            NOT_AN_APPLICATION_XMLID,
            "Probably not an application",
            self._get_tag_env()._("Probably not an application"),
        )
        self.message_post(
            body=Markup(
                env._(
                    "Probably not an application: %s.<br/>No acknowledgement of "
                    "receipt sent. Nothing is deleted: check, then delete by hand "
                    "if needed."
                )
            )
            % reason,
            subtype_xmlid="mail.mt_note",
        )

    def _flag_relayed_sender(self):
        """The address shown is a relay's rewrite of the sender, often our own
        alias: an acknowledgement would come back to us."""
        self.ensure_one()
        env = self._get_triage_env()
        self._add_triage_category(
            RELAYED_XMLID,
            "Sender hidden by a relay",
            self._get_tag_env()._("Sender hidden by a relay"),
        )
        self.message_post(
            body=Markup(
                env._(
                    "Acknowledgement of receipt not sent: the sender shown "
                    "(%(name)s, %(email)s) was rewritten by a relay such as a job "
                    "board. Look for the applicant's address in the message."
                )
            )
            % {"name": self.partner_name, "email": self.email_from},
            subtype_xmlid="mail.mt_note",
        )

    def _recover_relayed_identity(self, message):
        """Read the applicant's name in the subject and address in the body of
        a relayed e-mail. Nothing is written unless both are found."""
        self.ensure_one()
        if not self._is_triage_param_on(RELAY_RECOVERY_PARAM):
            return False
        subject = message.subject or ""
        body = html2plaintext(message.body) if message.body else ""
        email = self._extract_relayed_email(body)
        name = self._extract_relayed_name(subject) if email else None
        if not name or not self._is_plausible_name(name, subject, body):
            return False
        old_name, old_email = self.partner_name, self.email_from
        self.write({"partner_name": name, "email_from": email})
        env = self._get_triage_env()
        self._add_triage_category(
            RECOVERED_XMLID,
            "Identity read in a relayed e-mail",
            self._get_tag_env()._("Identity read in a relayed e-mail"),
        )
        self.message_post(
            body=Markup(
                env._(
                    "Identity read in the relayed e-mail: name “%(name)s” (was "
                    "“%(old_name)s”), address “%(email)s” (was “%(old_email)s”)."
                )
            )
            % {
                "name": name,
                "old_name": old_name,
                "email": email,
                "old_email": old_email,
            },
            subtype_xmlid="mail.mt_note",
        )
        return True

    @api.model
    def _extract_relayed_email(self, body):
        """The only consumer address of the body, or None: never pick one."""
        domains = set(
            self._get_triage_param_list(PUBLIC_DOMAINS_PARAM)
            or DEFAULT_PUBLIC_EMAIL_DOMAINS
        )
        addresses = {
            match.group(0).rstrip(".").lower()
            for match in _EMAIL_RE.finditer(body or "")
        }
        found = [a for a in addresses if a.rsplit("@", 1)[-1] in domains]
        return found[0] if len(found) == 1 else None

    @api.model
    def _extract_relayed_name(self, subject):
        pattern = (
            self.env["ir.config_parameter"].sudo().get_param(RELAY_NAME_PATTERN_PARAM)
            or DEFAULT_RELAY_NAME_PATTERN
        )
        try:
            match = re.match(pattern, (subject or "").strip(), re.IGNORECASE)
            return match.group("name").strip() if match else None
        except (re.error, IndexError):
            _logger.warning(
                "Invalid pattern in system parameter %s: a regular expression with "
                "a group called 'name' is expected.",
                RELAY_NAME_PATTERN_PARAM,
            )
            return None

    @api.model
    def _is_plausible_name(self, name, subject, body):
        """Reject a value that looks right but is not a person, above all the
        name of the job board or of the company itself."""
        if not name or "\n" in name or "\r" in name:
            return False
        normalized = re.sub(r"\s+", " ", name).strip().casefold()
        if len(normalized) > 60 or not 2 <= len(normalized.split(" ")) <= 4:
            return False
        excluded = set(DEFAULT_PLATFORM_NAMES)
        excluded.update(self._get_triage_param_list(PLATFORM_NAMES_PARAM))
        excluded.update(
            company.name.casefold()
            for company in self.env["res.company"].sudo().search([])
        )
        if any(value in normalized or normalized in value for value in excluded):
            return False
        haystack = re.sub(r"\s+", " ", "{} {}".format(subject or "", body or ""))
        return normalized in haystack.casefold()
