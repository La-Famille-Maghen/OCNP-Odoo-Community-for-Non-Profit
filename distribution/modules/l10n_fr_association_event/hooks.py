# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.addons.l10n_fr_association.models.account_chart_template import (
    FRENCH_CHARTS,
)


def post_init_hook(env):
    """Complete the companies whose French chart was loaded before this module."""
    charts = env["account.chart.template"]
    for company in env["res.company"].search([("chart_template", "in", FRENCH_CHARTS)]):
        charts.with_company(company)._set_association_categories(company)
