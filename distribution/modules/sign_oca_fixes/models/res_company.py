# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    # The page shown to signers announces the email with the final document.
    sign_oca_send_sign_request_copy = fields.Boolean(default=True)
