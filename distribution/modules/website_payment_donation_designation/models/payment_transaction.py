# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import fields, models


class PaymentTransaction(models.Model):
    _inherit = "payment.transaction"

    donation_designation_id = fields.Many2one(
        comodel_name="account.analytic.account",
        ondelete="restrict",
        index="btree_not_null",
        readonly=True,
    )

    def _create_child_transaction(
        self, amount, is_refund=False, **custom_create_values
    ):
        # A refund or a partial capture stays with what the donation was for.
        if self.donation_designation_id:
            custom_create_values.setdefault(
                "donation_designation_id", self.donation_designation_id.id
            )
        return super()._create_child_transaction(
            amount, is_refund=is_refund, **custom_create_values
        )
