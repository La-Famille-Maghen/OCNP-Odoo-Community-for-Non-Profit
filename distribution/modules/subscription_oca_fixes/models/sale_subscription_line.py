# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models


class SaleSubscriptionLine(models.Model):
    _inherit = "sale.subscription.line"

    def _prepare_account_move_line(self):
        values = super()._prepare_account_move_line()
        if not values.get("account_id"):
            # Without the key, Odoo takes the account of the sales journal.
            values.pop("account_id", None)
        return values
