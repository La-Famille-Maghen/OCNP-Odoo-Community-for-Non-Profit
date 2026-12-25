from odoo import _, api, models


class SignEsignaturesEnvelope(models.Model):
    _inherit = "sign.esignatures.envelope"

    @api.model
    def _get_allowed_res_models(self):
        return super()._get_allowed_res_models() + [
            ("hr.employee", _("Employee")),
            ("hr.version", _("Employee version")),
        ]
