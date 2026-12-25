from odoo import models


class HrEmployee(models.Model):
    _name = "hr.employee"
    _inherit = ["hr.employee", "sign.esignatures.owner.mixin"]

    def _esignature_signer_defaults(self):
        self.ensure_one()
        # A new employee has no work address yet; private fields are for HR only.
        email = self.work_email
        if self.env.user.has_group("hr.group_hr_user"):
            email = self.private_email or email
        return {
            "signer_name": self.name,
            "signer_email": email,
            "signer_phone": self.mobile_phone,
        }
