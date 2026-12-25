from odoo import models


class HrApplicant(models.Model):
    _name = "hr.applicant"
    _inherit = ["hr.applicant", "sign.esignatures.owner.mixin"]

    def _esignature_signer_defaults(self):
        self.ensure_one()
        return {
            "signer_name": self.partner_name,
            "signer_email": self.email_from,
            "signer_phone": self.partner_phone,
        }
