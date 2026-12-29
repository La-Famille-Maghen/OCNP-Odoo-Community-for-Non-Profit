# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import Command, fields
from odoo.tests.common import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon

from ..hooks import post_init_hook


@tagged("post_install", "-at_install")
class TestSubscriptionFixes(AccountTestInvoicingCommon):
    def test_invoice_without_product_income_account(self):
        # The accountant of this test class has no sales rights.
        self.env = self.env(su=True)
        category = self.env["product.category"].create({"name": "No account"})
        category.property_account_income_categ_id = False
        product = self.env["product.product"].create(
            {"name": "Recurring donation", "type": "service", "categ_id": category.id}
        )
        template = self.env["sale.subscription.template"].create(
            {"name": "Monthly", "recurring_rule_type": "months"}
        )
        journal = self.company_data["default_journal_sale"]
        subscription = self.env["sale.subscription"].create(
            {
                "partner_id": self.partner_a.id,
                "template_id": template.id,
                "pricelist_id": self.env["product.pricelist"]
                .create({"name": "Donations"})
                .id,
                "journal_id": journal.id,
                "date_start": fields.Date.today(),
                "sale_subscription_line_ids": [
                    Command.create({"product_id": product.id})
                ],
            }
        )
        invoice = subscription.create_invoice()
        self.assertEqual(
            invoice.invoice_line_ids.account_id, journal.default_account_id
        )

    def test_french_stage_name(self):
        self.env = self.env(su=True)
        self.env["res.lang"]._activate_lang("fr_FR")
        stage = self.env.ref("subscription_oca.subscription_stage_ready").with_context(
            lang="fr_FR"
        )
        stage.name = "Raison"
        post_init_hook(self.env)
        self.assertEqual(stage.name, "Prêt à démarrer")
        stage.name = "Chosen by the association"
        post_init_hook(self.env)
        self.assertEqual(stage.name, "Chosen by the association")
