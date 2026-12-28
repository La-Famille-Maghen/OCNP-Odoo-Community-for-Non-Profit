# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import base64
from email.message import EmailMessage

from odoo.tests import TransactionCase, tagged

from odoo.addons.hr_recruitment_mail_triage.models.hr_applicant import SEND_ACK_PARAM

from ..models.helpdesk_ticket import KEYWORDS_PARAM

_PDF_CONTENT = b"%PDF-1.4 fake test content"
_PDF = ("cv.pdf", _PDF_CONTENT)
_EMAIL = "candidate@example.org"
_BODY = "Hello, here is my job application, my CV is attached."


@tagged("-at_install", "post_install")
class TestHelpdeskRecruitment(TransactionCase):
    """The mail gateway creates a bare ticket, then posts the real message with
    its attachments: the tests follow the same two steps."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["mail.alias.domain"].create(
            {"name": "ours.example.com", "default_from": "notifications"}
        )
        cls.job = cls.env["hr.job"].create(
            {"name": "[TEST] Intern CloudOps", "reference_code": "INTERN-CLOUDOPS-ZZ"}
        )
        cls.env["ir.config_parameter"].sudo().set_param(KEYWORDS_PARAM, False)

    def _new_ticket(self, subject, body, email=_EMAIL):
        # Odoo's parser fills both keys with the sender; helpdesk_mgmt reads
        # one or the other depending on its version.
        return self.env["helpdesk.ticket"].message_new(
            {"from": email, "email_from": email, "subject": subject, "body": body},
            custom_values={},
        )

    def _post(self, ticket, body=_BODY, subject="Job application", **kwargs):
        kwargs.setdefault("attachments", [_PDF])
        kwargs.setdefault("message_id", f"<{len(body)}@client.example.org>")
        ticket.message_post(body=body, subject=subject, message_type="email", **kwargs)

    def _applicants(self, email=_EMAIL):
        return (
            self.env["hr.applicant"]
            .with_context(active_test=False)
            .search([("email_from", "=", email)])
        )

    def _pdf_count(self, applicant):
        return self.env["ir.attachment"].search_count(
            [
                ("res_model", "=", "hr.applicant"),
                ("res_id", "=", applicant.id),
                ("mimetype", "=", "application/pdf"),
            ]
        )

    def _team(self, alias_name, **values):
        team = self.env["helpdesk.ticket.team"].search(
            [("alias_id.alias_name", "=", alias_name)], limit=1
        ) or self.env["helpdesk.ticket.team"].create(
            {"name": f"[TEST] {alias_name}", "alias_name": alias_name}
        )
        team.write(values)
        return team

    def _forwarded_ticket(self):
        ticket = self._new_ticket("Job application", _BODY)
        self._post(ticket)
        return ticket, self._applicants()

    def test_application_is_forwarded(self):
        ticket, applicant = self._forwarded_ticket()
        category = self.env.ref(
            "hr_recruitment_helpdesk_mgmt."
            "hr_applicant_category_redirected_from_helpdesk"
        )
        self.assertTrue(applicant)
        self.assertIn(category, applicant.categ_ids)
        self.assertEqual(ticket.applicant_id, applicant)
        self.assertFalse(ticket.active)
        self.assertEqual(self._pdf_count(applicant), 1)

    def test_job_position_read_from_the_reference(self):
        body = "I apply for the internship (ref. INTERN-CLOUDOPS-ZZ), CV attached."
        ticket = self._new_ticket("Application", body)
        self._post(ticket, body, "Application")
        self.assertEqual(self._applicants().job_id, self.job)

    def test_every_pdf_reaches_the_applicant(self):
        ticket = self._new_ticket("Job application", _BODY)
        self._post(ticket, attachments=[_PDF, ("letter.pdf", _PDF_CONTENT)])
        self.assertEqual(self._pdf_count(self._applicants()), 2)

    def test_without_pdf_nothing_happens(self):
        ticket = self._new_ticket("Job application", _BODY)
        self._post(ticket, attachments=[])
        self.assertFalse(self._applicants())
        self.assertTrue(ticket.active)

    def test_pdf_without_application_words_stays(self):
        body = "Hello, could you check the attached invoice?"
        ticket = self._new_ticket("Question about my invoice", body)
        self._post(ticket, body, "Question about my invoice")
        self.assertFalse(self._applicants())
        self.assertTrue(ticket.active)

    def test_keywords_are_a_setting_and_ignore_accents(self):
        self.env["ir.config_parameter"].sudo().set_param(
            KEYWORDS_PARAM, "bénévolat, poste à pourvoir"
        )
        body = "Je souhaite faire du BENEVOLAT chez vous."
        ticket = self._new_ticket("Bonjour", body)
        self._post(ticket, body, "Bonjour")
        self.assertTrue(self._applicants())

    def test_dry_run_writes_to_nobody(self):
        self.env["ir.config_parameter"].sudo().set_param(SEND_ACK_PARAM, "1")
        ticket = self._new_ticket("Job application", _BODY)
        self.env["ir.attachment"].create(
            {
                "name": "cv.pdf",
                "datas": base64.b64encode(_PDF_CONTENT),
                "res_model": "helpdesk.ticket",
                "res_id": ticket.id,
                "mimetype": "application/pdf",
            }
        )
        message = self.env["mail.message"].create(
            {
                "model": "helpdesk.ticket",
                "res_id": ticket.id,
                "subject": "Job application",
                "body": _BODY,
                "message_type": "email",
                "message_id": "<replay@client.example.org>",
            }
        )
        applicant = ticket._forward_to_recruitment(message, send_ack=False)
        self.assertTrue(applicant)
        self.assertFalse(applicant.ack_sent)
        self.assertFalse(
            self.env["mail.mail"].search([("recipient_ids.email", "=", _EMAIL)])
        )

    def _assert_stays(self, ticket, message_id="<incoming@client.example.org>"):
        before = self.env["hr.applicant"].with_context(active_test=False)
        count = before.search_count([])
        self._post(ticket, message_id=message_id)
        self.assertEqual(before.search_count([]), count)
        self.assertTrue(ticket.active)

    def test_data_protection_team_keeps_its_tickets(self):
        ticket = self._new_ticket("Documents", _BODY)
        ticket.team_id = self._team("dpo", no_recruitment_forward=False)
        self._assert_stays(ticket)

    def test_excluded_team_keeps_its_tickets(self):
        ticket = self._new_ticket("Documents", _BODY)
        ticket.team_id = self._team("accounting-test", no_recruitment_forward=True)
        self._assert_stays(ticket)

    def test_other_teams_are_forwarded(self):
        # A general address often files tickets in the support team.
        ticket = self._new_ticket("Job application", _BODY)
        ticket.team_id = self._team("support-test")
        self._post(ticket)
        self.assertTrue(self._applicants())
        self.assertFalse(ticket.active)

    def test_follow_up_joins_the_applicant(self):
        ticket, applicant = self._forwarded_ticket()
        self._post(ticket, "Here is my corrected CV for the job application.")
        self.assertEqual(self._applicants(), applicant)
        self.assertIn("corrected CV", " ".join(applicant.message_ids.mapped("body")))
        self.assertEqual(self._pdf_count(applicant), 2)
        self.assertFalse(ticket.active)

    def test_restored_ticket_stays_with_support(self):
        ticket, applicant = self._forwarded_ticket()
        ticket.active = True
        self._post(ticket, "Another question about my job application.")
        self.assertEqual(self._applicants(), applicant)
        self.assertNotIn(
            "Another question", " ".join(applicant.message_ids.mapped("body"))
        )
        self.assertTrue(ticket.active)

    def test_follow_up_of_a_ticket_moved_to_dpo_stays_there(self):
        ticket, applicant = self._forwarded_ticket()
        ticket.team_id = self._team("dpo")
        self._post(ticket, "Please erase my job application and my data.")
        self.assertNotIn("erase", " ".join(applicant.message_ids.mapped("body")))

    def test_odoo_notification_is_not_forwarded(self):
        ticket = self._new_ticket("Documents", _BODY)
        self._assert_stays(
            ticket, "<1.2.3-openerp-45-sign.request@instance.example.org>"
        )

    def test_our_own_address_is_not_forwarded(self):
        ticket = self._new_ticket(
            "Documents", _BODY, email='"Us" <notifications@ours.example.com>'
        )
        self._assert_stays(ticket)

    def _french_company_receives(self, body):
        self.env["res.lang"]._activate_lang("fr_FR")
        self.env.company.partner_id.lang = "fr_FR"
        ticket = self._new_ticket("Bonjour", body)
        self._post(ticket, body, "Bonjour")
        return ticket

    def test_default_words_follow_the_company_language(self):
        self._french_company_receives("Je voudrais devenir bénévole, voir mon CV.")
        self.assertTrue(self._applicants())

    def test_french_summary_is_not_taken_for_a_resume(self):
        ticket = self._french_company_receives("Voici le résumé de la réunion.")
        self.assertFalse(self._applicants())
        self.assertTrue(ticket.active)

    def test_email_through_the_gateway(self):
        # No shortcut: the raw message goes through Odoo's parser and routing,
        # as a fetched one does.
        team = self._team("gateway-test")
        message = EmailMessage()
        message["From"] = f'"Alex" <{_EMAIL}>'
        message["To"] = team.alias_id.alias_full_name
        message["Subject"] = "Job application"
        message["Message-Id"] = "<gateway@client.example.org>"
        message.set_content(_BODY)
        message.add_attachment(
            _PDF_CONTENT, maintype="application", subtype="pdf", filename="cv.pdf"
        )
        self.env["mail.thread"].message_process(False, message.as_bytes())
        applicant = self._applicants()
        self.assertEqual(len(applicant), 1)
        self.assertEqual(self._pdf_count(applicant), 1)

    def test_only_the_address_is_kept(self):
        ticket = self._new_ticket("Job application", _BODY, email=f'"Alex" <{_EMAIL}>')
        self._post(ticket)
        # The search is on the bare address: a formatted one would find nothing.
        self.assertEqual(self._applicants().email_from, _EMAIL)
