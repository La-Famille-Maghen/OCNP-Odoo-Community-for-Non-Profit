from odoo import fields, models


class ResCompany(models.Model):
    _inherit = "res.company"

    esignature_signer_id = fields.Many2one(
        "res.partner",
        string="Signatory",
        help="Person who signs for the company. Proposed on new envelopes.",
    )
    esignature_place = fields.Char(
        string="Place of signature",
        help="Proposed on new envelopes; the company's city if empty.",
    )
    esignature_payload_retention_months = fields.Integer(
        string="Keep received messages (months)",
        default=12,
        help="Messages received from eSignatures.com are erased from the event log "
        "after this many months; the events themselves stay. 0 keeps the messages.",
    )
    _esignature_payload_retention_positive = models.Constraint(
        "CHECK(esignature_payload_retention_months >= 0)",
        "The retention of received messages cannot be negative.",
    )
