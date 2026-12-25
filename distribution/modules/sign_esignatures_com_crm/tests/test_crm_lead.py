from odoo.tests.common import TransactionCase, tagged

from odoo.addons.sign_esignatures_com.tests.common import EsignaturesCase


@tagged("post_install", "-at_install")
class TestCrmLead(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()
        cls.partner.email = "member@example.org"
        cls.lead = cls.env["crm.lead"].create(
            {"name": "Membership", "partner_id": cls.partner.id}
        )

    def test_envelope_from_an_opportunity(self):
        context = self.lead.action_open_esignature_send_wizard()["context"]
        wizard = (
            self.env["sign.esignatures.send.wizard"]
            .with_context(**context)
            .create({"template_id": self.template.id})
        )
        envelope = self.env["sign.esignatures.envelope"].browse(
            wizard.action_create_draft()["res_id"]
        )
        self.assertEqual(envelope.record_ref, self.partner)
        self.assertEqual(envelope.crm_lead_id, self.lead)
        self.assertEqual(envelope.signer_email, "member@example.org")
        self.assertEqual(self.lead.esignature_envelope_count, 1)
        action = self.lead.action_view_esignature_envelopes()
        self.assertEqual(envelope.search(action["domain"]), envelope)
