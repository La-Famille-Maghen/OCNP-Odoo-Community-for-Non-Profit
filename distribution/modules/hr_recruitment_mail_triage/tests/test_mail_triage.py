# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase, tagged

from ..models.hr_applicant import (
    DEFAULT_PUBLIC_EMAIL_DOMAINS,
    PLATFORM_NAMES_PARAM,
    PUBLIC_DOMAINS_PARAM,
    RELAY_NAME_PATTERN_PARAM,
    RELAY_RECOVERY_PARAM,
    SEND_ACK_PARAM,
)

_PDF = ("resume.pdf", b"%PDF-1.4 fake test content")
_RELAYED_FROM = "\"'JobBoard' via Jobs - Example\" <jobs@ours.example.com>"
_SUBJECT = "Test acknowledgement of receipt"


@tagged("-at_install", "post_install")
class TestMailTriage(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # The assertions read the English source strings, whatever the
        # language of the database.
        cls.env = cls.env(context=dict(cls.env.context, lang="en_US"))
        cls.env["mail.alias.domain"].create(
            {"name": "ours.example.com", "default_from": "notifications"}
        )
        cls.config = cls.env["ir.config_parameter"].sudo()
        cls.config.set_param(
            "mail.catchall.domain.allowed", "ours.example.com,legacy.example.com"
        )
        cls.config.set_param(SEND_ACK_PARAM, "1")
        cls.config.set_param(RELAY_RECOVERY_PARAM, "1")
        # Whatever another module or an administrator has set.
        cls.config.set_param(RELAY_NAME_PATTERN_PARAM, False)
        cls.config.set_param(PLATFORM_NAMES_PARAM, False)
        cls.config.set_param(PUBLIC_DOMAINS_PARAM, "mail.example.net")
        template = cls.env.ref(
            "hr_recruitment_mail_triage.mail_template_application_ack"
        )
        template.subject = _SUBJECT
        # English may be inactive: the module only looks at installed languages.
        for code, _name in cls.env["res.lang"].get_installed():
            template.with_context(lang=code).subject = _SUBJECT
        cls.env.company.email = "contact@ours.example.com"

        cls.not_an_application = cls.env.ref(
            "hr_recruitment_mail_triage.hr_applicant_category_not_a_candidacy"
        )
        cls.relayed = cls.env.ref(
            "hr_recruitment_mail_triage.hr_applicant_category_relay_masked"
        )
        cls.recovered = cls.env.ref(
            "hr_recruitment_mail_triage.hr_applicant_category_relay_identity_recovered"
        )

    def _incoming(self, sender, subject="Application"):
        return self.env["hr.applicant"].message_new(
            {"from": sender, "subject": subject, "body": ""}, custom_values={}
        )

    def _post_email(self, applicant, body="Please find my resume", **kwargs):
        kwargs.setdefault("attachments", [_PDF])
        applicant.message_post(body=body, message_type="email", **kwargs)

    def _acknowledgements(self, applicant):
        return self.env["mail.mail"].search(
            [
                ("model", "=", "hr.applicant"),
                ("res_id", "=", applicant.id),
                ("subject", "=", _SUBJECT),
            ]
        )

    def _last_note(self, applicant):
        return applicant.message_ids.sorted("id")[-1].body

    def test_no_acknowledgement_when_disabled(self):
        self.config.set_param(SEND_ACK_PARAM, "0")
        applicant = self.env["hr.applicant"].create(
            {"partner_name": "Test Applicant", "email_from": "test@example.org"}
        )
        self.assertFalse(self._acknowledgements(applicant))
        self.assertIn("not enabled", self._last_note(applicant))

    def test_acknowledgement_without_job_position(self):
        applicant = self.env["hr.applicant"].create(
            {"partner_name": "Test Applicant", "email_from": "test@example.org"}
        )
        mail = self._acknowledgements(applicant)
        self.assertTrue(mail)
        self.assertIn("test@example.org", mail.recipient_ids.mapped("email"))

    def test_email_without_pdf_is_flagged(self):
        applicant = self._incoming('"A Platform" <news@platform.example.org>')
        self._post_email(applicant, "Your weekly news", attachments=[])
        self.assertFalse(self._acknowledgements(applicant))
        self.assertTrue(applicant.ack_sent)
        self.assertIn(self.not_an_application, applicant.categ_ids)
        self.assertIn("no PDF attached", self._last_note(applicant))

    def test_tag_takes_the_company_language(self):
        self.env["res.lang"]._activate_lang("fr_FR")
        self.env.company.partner_id.lang = "fr_FR"
        self.not_an_application.name = "Probably not an application"
        applicant = self._incoming("newsletter@example.org")
        self._post_email(applicant, "Your weekly news", attachments=[])
        self.assertEqual(
            self.not_an_application.name, "Probablement pas une candidature"
        )

    def test_our_own_notification_is_flagged(self):
        for domain in ("ours.example.com", "legacy.example.com"):
            with self.subTest(domain):
                applicant = self._incoming(f'"Us" <notifications@{domain}>')
                self._post_email(applicant)
                self.assertFalse(self._acknowledgements(applicant))
                self.assertIn(self.not_an_application, applicant.categ_ids)
                self.assertIn("notification addresses", self._last_note(applicant))

    def test_our_acknowledgement_coming_back_is_flagged(self):
        applicant = self._incoming('"Outside" <outside@example.org>')
        self._post_email(applicant, subject=_SUBJECT)
        self.assertFalse(self._acknowledgements(applicant))
        self.assertIn(self.not_an_application, applicant.categ_ids)
        self.assertIn("acknowledgement of receipt", self._last_note(applicant))

    def test_relayed_sender_is_not_acknowledged(self):
        self.config.set_param(RELAY_RECOVERY_PARAM, "0")
        applicant = self._incoming(_RELAYED_FROM)
        self._post_email(
            applicant,
            "New applicant: camille test, camilletest@mail.example.net",
            subject="JobBoard: camille test applied to the position Intern",
        )
        self.assertFalse(self._acknowledgements(applicant))
        self.assertIn(self.relayed, applicant.categ_ids)
        self.assertNotEqual(applicant.partner_name, "camille test")

    def test_identity_read_in_a_relayed_email(self):
        applicant = self._incoming(_RELAYED_FROM)
        self._post_email(
            applicant,
            "New applicant: camille test — contact: camilletest@mail.example.net.",
            subject="JobBoard: camille test applied to the position Intern",
        )
        self.assertEqual(applicant.partner_name, "camille test")
        self.assertEqual(applicant.email_from, "camilletest@mail.example.net")
        self.assertIn(self.recovered, applicant.categ_ids)
        self.assertNotIn(self.relayed, applicant.categ_ids)
        mail = self._acknowledgements(applicant)
        self.assertIn(
            "camilletest@mail.example.net", mail.recipient_ids.mapped("email")
        )

    def test_unknown_relay_subject_changes_nothing(self):
        applicant = self._incoming(_RELAYED_FROM)
        self._post_email(
            applicant,
            "Name: camille test — camilletest@mail.example.net",
            subject="JobBoard: an unexpected subject",
        )
        self.assertIn(self.relayed, applicant.categ_ids)
        self.assertNotIn(self.recovered, applicant.categ_ids)

    def test_platform_name_is_not_taken_for_the_applicant(self):
        applicant = self._incoming(_RELAYED_FROM)
        self._post_email(
            applicant,
            "Indeed Careers: applicant@mail.example.net",
            subject="JobBoard: Indeed Careers applied to the position Intern",
        )
        self.assertIn(self.relayed, applicant.categ_ids)
        self.assertNotEqual(applicant.partner_name, "Indeed Careers")

    def test_two_addresses_change_nothing(self):
        applicant = self._incoming(_RELAYED_FROM)
        self._post_email(
            applicant,
            "camilletest@mail.example.net or secondary@mail.example.net",
            subject="JobBoard: camille test applied to the position Intern",
        )
        self.assertIn(self.relayed, applicant.categ_ids)
        self.assertNotEqual(applicant.partner_name, "camille test")

    def test_relay_pattern_and_platform_names_are_settings(self):
        self.config.set_param(
            RELAY_NAME_PATTERN_PARAM, r"^.+? : (?P<name>.+?) a postulé"
        )
        self.config.set_param(PLATFORM_NAMES_PARAM, "le tremplin")
        applicant = self._incoming(_RELAYED_FROM)
        self._post_email(
            applicant,
            "camilletest@mail.example.net",
            subject="Board : camille test a postulé à l'offre",
        )
        self.assertEqual(applicant.partner_name, "camille test")
        other = self._incoming(_RELAYED_FROM)
        self._post_email(
            other,
            "tremplin@mail.example.net",
            subject="Board : Le Tremplin a postulé à l'offre",
        )
        self.assertIn(self.relayed, other.categ_ids)

    def test_invalid_pattern_setting_changes_nothing(self):
        self.config.set_param(RELAY_NAME_PATTERN_PARAM, "(")
        applicant = self._incoming(_RELAYED_FROM)
        with self.assertLogs(level="WARNING"):
            self._post_email(
                applicant,
                "camilletest@mail.example.net",
                subject="JobBoard: camille test applied to the position Intern",
            )
        self.assertIn(self.relayed, applicant.categ_ids)

    def test_only_consumer_providers_are_trusted_by_default(self):
        self.config.set_param(PUBLIC_DOMAINS_PARAM, False)
        extract = self.env["hr.applicant"]._extract_relayed_email
        address = f"camilletest@{DEFAULT_PUBLIC_EMAIL_DOMAINS[1]}"
        self.assertEqual(extract(f"Contact: {address}"), address)
        self.assertIsNone(extract("Contact: camilletest@jobboard.example.org"))

    def test_real_application_is_acknowledged(self):
        applicant = self._incoming('"Real Applicant" <real@example.org>')
        self._post_email(applicant)
        self.assertTrue(self._acknowledgements(applicant))
        self.assertTrue(applicant.ack_sent)
        self.assertNotIn(self.not_an_application, applicant.categ_ids)
        self.assertNotIn(self.relayed, applicant.categ_ids)
