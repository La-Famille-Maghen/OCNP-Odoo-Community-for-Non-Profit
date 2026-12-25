from odoo.tests.common import TransactionCase, tagged

from odoo.addons.sign_esignatures_com.tests.common import EsignaturesCase


@tagged("post_install", "-at_install")
class TestEmployee(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()
        cls.employee = cls.env["hr.employee"].create(
            {"name": "Test Employee", "private_email": "employee@example.org"}
        )

    def _draft_from(self, record):
        context = record.action_open_esignature_send_wizard()["context"]
        wizard = (
            self.env["sign.esignatures.send.wizard"]
            .with_context(**context)
            .create({"template_id": self.template.id})
        )
        return self.env["sign.esignatures.envelope"].browse(
            wizard.action_create_draft()["res_id"]
        )

    def test_envelope_from_an_employee(self):
        envelope = self._draft_from(self.employee)
        self.assertEqual(envelope.record_ref, self.employee)
        self.assertEqual(envelope.signer_email, "employee@example.org")
        self.assertEqual(self.employee.esignature_envelope_count, 1)
        action = self.employee.action_view_esignature_envelopes()
        self.assertEqual(envelope.search(action["domain"]), envelope)

    def test_envelope_from_an_employee_version(self):
        version = self.employee.version_id
        envelope = self._draft_from(version)
        self.assertEqual(envelope.record_ref, version)
        self.assertEqual(envelope.signer_email, "employee@example.org")
        self.assertEqual(version.esignature_envelope_count, 1)
