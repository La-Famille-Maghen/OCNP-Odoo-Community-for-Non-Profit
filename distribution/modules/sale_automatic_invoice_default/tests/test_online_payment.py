# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.fields import Command
from odoo.tests import new_test_user, tagged

from odoo.addons.account_payment.tests.common import AccountPaymentCommon


@tagged("post_install", "-at_install")
class TestOnlinePaymentInvoice(AccountPaymentCommon):
    def test_internal_user_paying_with_an_untrusted_company_account(self):
        """The payment is taken: its invoice must not stay in draft."""
        company = self.dummy_provider.company_id
        bank = (
            self.env["res.partner.bank"]
            .sudo()
            .create({"acc_number": "TEST-0001", "partner_id": company.partner_id.id})
        )
        self.assertFalse(bank.allow_out_payment)
        user = new_test_user(self.env, "member@example.org", groups="base.group_user")
        product = (
            self.env["product.product"]
            .sudo()
            .create({"name": "Ticket", "type": "service", "list_price": 8.0})
        )
        order = (
            self.env["sale.order"]
            .sudo()
            .create(
                {
                    "partner_id": user.partner_id.id,
                    "order_line": [Command.create({"product_id": product.id})],
                    # As an order of the website shop: no signature is asked for.
                    "require_signature": False,
                }
            )
        )
        transaction = self._create_transaction(
            "redirect",
            reference=order.name,
            state="done",
            amount=order.amount_total,
            partner_id=user.partner_id.id,
            sale_order_ids=[Command.set(order.ids)],
        )
        # As on the payment status page: the visitor's user, with system rights.
        transaction.with_user(user).sudo()._post_process()
        invoice = order.invoice_ids
        self.assertEqual(invoice.state, "posted")
        self.assertIn(invoice.payment_state, ("paid", "in_payment"))
        self.assertFalse(invoice.partner_bank_id)
        self.assertFalse(bank.allow_out_payment)
