# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import fields, models


class PaymentTransaction(models.Model):
    _inherit = "payment.transaction"

    donation_receipt_requested = fields.Boolean(string="Tax Receipt Requested")

    def _get_donor(self):
        """Give the donor the address typed to get a receipt.

        Only a contact without any address receives it: a visitor must not be able to
        rewrite the address of a known contact by typing its email.
        """
        donor = super()._get_donor()
        typed = self.source_transaction_id or self
        contact = donor.sudo()
        if typed.donation_receipt_requested and not (
            contact.street or contact.zip or contact.city
        ):
            contact.write(
                {
                    "street": typed.partner_address,
                    "zip": typed.partner_zip,
                    "city": typed.partner_city,
                }
            )
        return donor
