# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import api, fields, models


class AccountAnalyticAccount(models.Model):
    _inherit = "account.analytic.account"

    donation_designation = fields.Boolean(
        string="Proposed to Donors",
        help="Online donors can choose this account as what their donation is for. "
        "Its name is shown to them.",
    )
    donation_sequence = fields.Integer(string="Donation Order", default=10)

    @api.model
    def default_get(self, fields_list):
        """Whoever adds a designation should not have to know about analytic plans.

        The field is required, and an invoicing manager may not even list the plans.
        """
        values = super().default_get(fields_list)
        if (
            "plan_id" in fields_list
            and not values.get("plan_id")
            and self.env.context.get("default_donation_designation")
        ):
            project_plan, _other_plans = self.env[
                "account.analytic.plan"
            ]._get_all_plans()
            values["plan_id"] = project_plan.id
        return values

    @api.model
    def _get_donation_designations(self, company):
        """Accounts a public visitor may choose on the website of ``company``."""
        return self.sudo().search(
            [
                ("donation_designation", "=", True),
                ("company_id", "in", [False, company.id]),
            ],
            order="donation_sequence, id",
        )
