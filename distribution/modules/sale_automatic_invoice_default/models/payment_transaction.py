# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models


class PaymentTransaction(models.Model):
    _inherit = "payment.transaction"

    def _invoice_sale_orders(self):
        """Leave an untrusted bank account off the invoice of an online payment.

        Odoo does so itself when a visitor or a portal user pays, but refuses to post
        the invoice when an internal user does: the payment is taken and the order
        stays unconfirmed until the scheduled post-processing. The invoice is already
        paid, so it needs no bank account, and the account is not trusted for that.
        """
        result = super()._invoice_sale_orders()
        self.invoice_ids.filtered(
            lambda move: move.state == "draft"
            and not move.partner_bank_id.allow_out_payment
        ).partner_bank_id = False
        return result
