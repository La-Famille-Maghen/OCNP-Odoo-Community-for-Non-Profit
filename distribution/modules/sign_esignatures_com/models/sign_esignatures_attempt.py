from odoo import fields, models


class SignEsignaturesAttempt(models.Model):
    _name = "sign.esignatures.attempt"
    _description = "Electronic signature send attempt"
    _order = "id desc"

    envelope_id = fields.Many2one(
        "sign.esignatures.envelope", required=True, ondelete="cascade", index=True
    )
    correlation_token = fields.Char(required=True, index=True)
    provider_document_id = fields.Char(string="Contract ID", index=True)
    requested_at = fields.Datetime(default=fields.Datetime.now, required=True)
    responded_at = fields.Datetime()
    http_status_code = fields.Integer(string="HTTP status")
    result = fields.Selection([("success", "Success"), ("error", "Error")])
    error_message = fields.Text()
    created_by_id = fields.Many2one("res.users", string="Sent by", required=True)
