# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import base64

from odoo import Command
from odoo.tests.common import HttpCase, tagged
from odoo.tools import file_open


@tagged("post_install", "-at_install")
class TestSignedDocument(HttpCase):
    def _signed_request(self):
        with file_open("sign_oca/tests/empty.pdf", "rb") as pdf:
            data = base64.b64encode(pdf.read())
        partner = self.env["res.partner"].create(
            {"name": "Signer", "email": "signer@example.com"}
        )
        sign_request = self.env["sign.oca.request"].create(
            {
                "name": "Membership 2026/2027",
                "data": data,
                "signer_ids": [
                    Command.create(
                        {
                            "partner_id": partner.id,
                            "role_id": self.env.ref("sign_oca.sign_role_customer").id,
                        }
                    )
                ],
            }
        )
        sign_request.action_send()
        sign_request.signer_ids.action_sign({})
        return sign_request

    def test_signer_receives_a_named_pdf(self):
        sign_request = self._signed_request()
        self.assertEqual(sign_request.state, "2_signed")
        partners = sign_request.signer_ids.partner_id
        mails = self.env["mail.mail"].search(
            [("mail_message_id.partner_ids", "in", partners.ids)]
        )
        # What actually leaves: the names of the files attached to the emails.
        self.assertEqual(
            [
                attachment[0]
                for mail in mails
                for email in mail._prepare_outgoing_list()
                for attachment in email.get("attachments", [])
            ],
            ["Membership 2026-2027.pdf"],
        )

    def test_new_company_sends_the_signed_document(self):
        company = self.env["res.company"].create({"name": "Another association"})
        self.assertTrue(company.sign_oca_send_sign_request_copy)

    def test_thank_you_page_fits_a_phone(self):
        signer = self._signed_request().signer_ids
        page = self.url_open(signer.access_url).text
        self.assertIn('name="viewport"', page)
        self.assertIn("Membership 2026/2027", page)

    def test_french_wording(self):
        self.env["res.lang"]._activate_lang("fr_FR")
        self.env["ir.module.module"].search(
            [("name", "in", ["sign_oca", "sign_oca_fixes"])]
        )._update_translations(["fr_FR"])
        french = self.env(context=dict(self.env.context, lang="fr_FR"))
        self.assertIn(
            "Merci d'avoir signé le document",
            french.ref("sign_oca_fixes.portal_sign_document_signed").arch_db,
        )
        self.assertEqual(
            french["sign.oca.request"].fields_get(["user_id"])["user_id"]["string"],
            "Responsable",
        )
