from odoo import fields, models


class SignEsignaturesSendWizard(models.TransientModel):
    _inherit = "sign.esignatures.send.wizard"

    crm_lead_id = fields.Many2one("crm.lead", string="Originating opportunity")

    def _prepare_envelope_values(self):
        values = super()._prepare_envelope_values()
        values["crm_lead_id"] = self.crm_lead_id.id
        return values
