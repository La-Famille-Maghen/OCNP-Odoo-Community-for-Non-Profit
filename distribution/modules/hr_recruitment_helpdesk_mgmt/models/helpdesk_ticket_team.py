# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import fields, models

# What is written to a data protection address is confidential and bound to
# legal deadlines: it stays there, whatever the setting.
DATA_PROTECTION_ALIASES = ("dpo", "privacy")


class HelpdeskTicketTeam(models.Model):
    _inherit = "helpdesk.ticket.team"

    no_recruitment_forward = fields.Boolean(
        string="Never Forward to Recruitment",
        help="Tickets of this team stay here even when they look like job "
        "applications. Teams whose e-mail alias is dpo or privacy are never "
        "forwarded, ticked or not.",
    )

    def _is_excluded_from_recruitment(self):
        self.ensure_one()
        return (
            self.no_recruitment_forward
            or (self.alias_id.alias_name or "").lower() in DATA_PROTECTION_ALIASES
        )
