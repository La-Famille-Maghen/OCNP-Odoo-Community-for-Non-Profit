from odoo import fields, models


class SignEsignaturesEnvelope(models.Model):
    _inherit = "sign.esignatures.envelope"

    crm_lead_id = fields.Many2one(
        "crm.lead", string="Originating opportunity", index="btree_not_null"
    )
