from odoo import api, fields, models


class SignEsignaturesSendWizard(models.TransientModel):
    _name = "sign.esignatures.send.wizard"
    _description = "Prepare an electronic signature envelope"

    res_model = fields.Selection(
        selection="_selection_res_model", string="Source model", required=True
    )
    res_id = fields.Integer(string="Source ID", required=True)
    template_id = fields.Many2one("sign.esignatures.template", required=True)
    signer_name = fields.Char(required=True)
    signer_email = fields.Char(string="Signer e-mail", required=True)
    signer_address = fields.Char()
    signer_phone = fields.Char()
    send_by_sms = fields.Boolean(string="Also send by SMS")
    sms_code = fields.Boolean(
        string="SMS verification code",
        compute="_compute_sms_code",
        store=True,
        readonly=False,
    )
    sms_code_required = fields.Boolean(related="template_id.sms_code_required")
    third_signer_name = fields.Char(string="Third signer's name")
    third_signer_email = fields.Char(string="Third signer's e-mail")
    total_signers_expected = fields.Integer(
        string="Expected signatures",
        compute="_compute_total_signers_expected",
        store=True,
        precompute=True,
        readonly=False,
        required=True,
    )

    @api.model
    def _selection_res_model(self):
        return self.env["sign.esignatures.envelope"]._get_allowed_res_models()

    @api.depends("template_id")
    def _compute_sms_code(self):
        for wizard in self:
            wizard.sms_code = wizard.template_id.sms_code_required

    @api.depends("third_signer_email")
    def _compute_total_signers_expected(self):
        for wizard in self:
            wizard.total_signers_expected = 3 if wizard.third_signer_email else 2

    def _prepare_envelope_values(self):
        self.ensure_one()
        return {
            "res_model": self.res_model,
            "res_id": self.res_id,
            "template_id": self.template_id.id,
            "signer_name": self.signer_name,
            "signer_email": self.signer_email,
            "signer_address": self.signer_address,
            "signer_phone": self.signer_phone,
            "send_by_sms": self.send_by_sms,
            "sms_code": self.sms_code,
            "third_signer_name": self.third_signer_name,
            "third_signer_email": self.third_signer_email,
            "total_signers_expected": self.total_signers_expected,
        }

    def action_create_draft(self):
        self.ensure_one()
        envelope = self.env["sign.esignatures.envelope"].create(
            self._prepare_envelope_values()
        )
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Signature envelope"),
            "res_model": "sign.esignatures.envelope",
            "view_mode": "form",
            "res_id": envelope.id,
        }
