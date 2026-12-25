from odoo.tests.common import TransactionCase, tagged

from odoo.addons.sign_esignatures_com.tests.common import EsignaturesCase


@tagged("post_install", "-at_install")
class TestApplicant(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()
        cls.applicant = cls.env["hr.applicant"].create(
            {"partner_name": "Test Applicant", "email_from": "applicant@example.org"}
        )

    def test_envelope_from_an_application(self):
        context = self.applicant.action_open_esignature_send_wizard()["context"]
        wizard = (
            self.env["sign.esignatures.send.wizard"]
            .with_context(**context)
            .create({"template_id": self.template.id})
        )
        envelope = self.env["sign.esignatures.envelope"].browse(
            wizard.action_create_draft()["res_id"]
        )
        self.assertEqual(envelope.record_ref, self.applicant)
        self.assertEqual(envelope.signer_name, "Test Applicant")
        self.assertEqual(envelope.signer_email, "applicant@example.org")
        self.assertEqual(self.applicant.esignature_envelope_count, 1)
