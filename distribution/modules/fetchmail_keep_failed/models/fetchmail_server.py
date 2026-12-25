# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import fields, models


class FetchmailServer(models.Model):
    _inherit = "fetchmail.server"

    failed_message_count = fields.Integer(compute="_compute_failed_message_count")

    def _compute_failed_message_count(self):
        groups = self.env["fetchmail.failed.message"]._read_group(
            [("server_id", "in", self.ids)], ["server_id"], ["__count"]
        )
        counts = {server.id: count for server, count in groups}
        for server in self:
            server.failed_message_count = counts.get(server.id, 0)

    def action_open_failed_messages(self):
        self.ensure_one()
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "fetchmail_keep_failed.fetchmail_failed_message_action"
        )
        action["domain"] = [("server_id", "=", self.id)]
        return action
