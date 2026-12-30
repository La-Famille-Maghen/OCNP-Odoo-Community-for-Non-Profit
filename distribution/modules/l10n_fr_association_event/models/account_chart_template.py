# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, models


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    @api.model
    def _set_association_categories(self, company):
        result = super()._set_association_categories(company)
        self._set_category_income_account(
            company, "event_product.product_category_events", "706000"
        )
        return result
