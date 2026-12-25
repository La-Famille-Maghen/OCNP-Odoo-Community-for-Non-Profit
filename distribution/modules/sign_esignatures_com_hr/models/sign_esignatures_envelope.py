from odoo import api, models


class SignEsignaturesEnvelope(models.Model):
    _inherit = "sign.esignatures.envelope"

    @api.model
    def _get_allowed_res_models(self):
        return super()._get_allowed_res_models() + [
            ("hr.employee", self.env._("Employee")),
            ("hr.version", self.env._("Employee version")),
        ]
