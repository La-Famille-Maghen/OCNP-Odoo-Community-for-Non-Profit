from odoo import models


class ResPartner(models.Model):
    _name = "res.partner"
    _inherit = ["res.partner", "sign.esignatures.owner.mixin"]

    def _esignature_signer_defaults(self):
        self.ensure_one()
        # One line, without the blanks left by empty address parts.
        lines = self._display_address(without_company=True).split("\n")
        address = ", ".join(" ".join(line.split()) for line in lines if line.strip())
        return {
            "signer_name": self.name,
            "signer_email": self.email,
            "signer_phone": self.phone,
            "signer_address": address,
        }
