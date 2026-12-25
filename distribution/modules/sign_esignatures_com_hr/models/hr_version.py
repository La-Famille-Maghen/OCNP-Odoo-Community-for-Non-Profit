from odoo import models


class HrVersion(models.Model):
    _name = "hr.version"
    _inherit = ["hr.version", "sign.esignatures.owner.mixin"]

    def _esignature_signer_defaults(self):
        self.ensure_one()
        return self.employee_id._esignature_signer_defaults()
