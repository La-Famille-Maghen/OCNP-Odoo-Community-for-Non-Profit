# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests import TransactionCase, tagged


@tagged("-at_install", "post_install")
class TestMailReference(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        job = cls.env["hr.job"]
        cls.job_volunteer = job.create(
            {
                "name": "[TEST] Volunteer CloudOps",
                "reference_code": "VOLUNTEER-CLOUDOPS-ZZ",
            }
        )
        cls.job_trainee = job.create(
            {
                "name": "[TEST] Trainee CloudOps",
                "reference_code": "TRAINEE-CLOUDOPS-2M-ZZ",
            }
        )
        cls.to_confirm = cls.env.ref(
            "hr_recruitment_mail_reference.hr_applicant_category_triage_needed"
        )

    def _match(self, subject, body=""):
        return self.env["hr.job"]._match_reference_from_email(subject, body)["job"]

    def test_bracketed_reference_with_typing_mistakes(self):
        # A wrong word and an extra segment, copied from the twin position.
        self.assertEqual(
            self._match("[VOLONTEER-CLOUDOPS-2M-ZZ] Application"), self.job_volunteer
        )

    def test_no_reference_no_match(self):
        self.assertFalse(self._match("Application for the cloud volunteer position"))

    def test_ambiguous_reference_no_match(self):
        job = self.env["hr.job"]
        job.create({"name": "[TEST] A", "reference_code": "TEST-AMBIG-AZURE-26"})
        job.create({"name": "[TEST] B", "reference_code": "TEST-AMBIG-AZURE-27"})
        self.assertFalse(self._match("[TEST-AMBIG-AZURE-2] Application"))

    def test_exact_reference_in_the_body(self):
        self.assertEqual(
            self._match("Application", "I apply (ref. TRAINEE-CLOUDOPS-2M-ZZ)."),
            self.job_trainee,
        )

    def test_exact_reference_without_punctuation(self):
        self.assertEqual(
            self._match("Application", "I apply for trainee cloudops 2m zz, thanks."),
            self.job_trainee,
        )

    def test_two_exact_references_no_match(self):
        self.assertFalse(
            self._match(
                "Application", "VOLUNTEER-CLOUDOPS-ZZ or TRAINEE-CLOUDOPS-2M-ZZ."
            )
        )

    def test_application_by_email_is_linked(self):
        applicant = self.env["hr.applicant"].message_new(
            {
                "from": '"Camille" <camille@example.org>',
                "subject": "[VOLUNTEER-CLOUDOPS-ZZ] Application",
                "body": "",
            },
            custom_values={},
        )
        self.assertEqual(applicant.job_id, self.job_volunteer)
        self.assertNotIn(self.to_confirm, applicant.categ_ids)
        self.assertIn("VOLUNTEER", " ".join(applicant.message_ids.mapped("body")))

    def test_application_by_email_without_reference_is_tagged(self):
        applicant = self.env["hr.applicant"].message_new(
            {
                "from": '"Somebody" <somebody@example.org>',
                "subject": "Unsolicited application",
                "body": "",
            },
            custom_values={},
        )
        self.assertFalse(applicant.job_id)
        self.assertIn(self.to_confirm, applicant.categ_ids)

    def _french_company_applies(self):
        self.env["res.lang"]._activate_lang("fr_FR")
        self.env.company.partner_id.lang = "fr_FR"
        self.env["hr.applicant"].message_new(
            {"from": "someone@example.org", "subject": "Application", "body": ""},
            custom_values={},
        )

    def test_tag_takes_the_company_language(self):
        self.to_confirm.name = "Job position to be confirmed"
        self._french_company_applies()
        self.assertEqual(self.to_confirm.name, "Poste à confirmer")

    def test_renamed_tag_keeps_its_name(self):
        self.to_confirm.name = "[TEST] To sort"
        self._french_company_applies()
        self.assertEqual(self.to_confirm.name, "[TEST] To sort")

    def test_reference_is_not_copied_with_the_job_position(self):
        self.assertFalse(self.job_volunteer.copy().reference_code)
