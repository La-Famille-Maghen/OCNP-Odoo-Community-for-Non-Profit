# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import fields, models


class AccountPayment(models.Model):
    _inherit = "account.payment"

    donation_designation_id = fields.Many2one(
        related="payment_transaction_id.donation_designation_id",
        store=True,
        index="btree_not_null",
    )

    def _prepare_move_lines_per_type(
        self, write_off_line_vals=None, force_balance=None
    ):
        lines = super()._prepare_move_lines_per_type(
            write_off_line_vals=write_off_line_vals, force_balance=force_balance
        )
        designation = self.donation_designation_id
        if designation:
            # The counterpart line carries what was given, so the analytic account
            # shows donations received against the expenses booked on it.
            for values in lines["counterpart_lines"]:
                values["analytic_distribution"] = {str(designation.id): 100}
        return lines
