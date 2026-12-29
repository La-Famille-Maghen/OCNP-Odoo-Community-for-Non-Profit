# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models


class SignOcaRequest(models.Model):
    _inherit = "sign.oca.request"

    def action_send_signed_request(self):
        self.ensure_one()
        if self.state == "2_signed":
            self._name_signed_document()
        return super().action_send_signed_request()

    def _name_signed_document(self):
        # The attachment of a binary field is named after the field: signers
        # received a file called "data", that nothing knew how to open.
        name = (self.name or "document").replace("/", "-").replace("\\", "-")
        if not name.lower().endswith(".pdf"):
            name = f"{name}.pdf"
        self.env["ir.attachment"].sudo().search(
            [
                ("res_model", "=", self._name),
                ("res_id", "=", self.id),
                ("res_field", "=", "data"),
            ]
        ).write({"name": name})
