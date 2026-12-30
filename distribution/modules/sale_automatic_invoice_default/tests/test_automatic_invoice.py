# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestAutomaticInvoice(TransactionCase):
    def test_setting_is_on(self):
        settings = self.env["res.config.settings"].create({})
        self.assertTrue(settings.automatic_invoice)
        # Saving the settings turns the invoicing off again with any other policy.
        self.assertEqual(settings.default_invoice_policy, "order")

    def test_invoices_left_unsent_are_sent_later(self):
        self.assertTrue(self.env.ref("sale.send_invoice_cron").active)
