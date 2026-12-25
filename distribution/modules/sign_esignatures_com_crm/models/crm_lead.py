from odoo import api, fields, models


class CrmLead(models.Model):
    _inherit = "crm.lead"

    # The lead is where the request starts from, never the envelope's source
    # record: that one is the contact.
    esignature_envelope_ids = fields.One2many(
        "sign.esignatures.envelope",
        "crm_lead_id",
        string="Signature envelopes",
        groups="sign_esignatures_com.group_esignature_sender",
    )
    esignature_envelope_count = fields.Integer(
        compute="_compute_esignature_envelope_count",
        groups="sign_esignatures_com.group_esignature_sender",
    )

    @api.depends("esignature_envelope_ids")
    def _compute_esignature_envelope_count(self):
        for lead in self:
            lead.esignature_envelope_count = len(lead.esignature_envelope_ids)

    def action_view_esignature_envelopes(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Signature envelopes"),
            "res_model": "sign.esignatures.envelope",
            "view_mode": "list,form",
            "domain": [("crm_lead_id", "=", self.id)],
        }

    def action_open_esignature_send_wizard(self):
        self.ensure_one()
        signer = (
            self.partner_id._esignature_signer_defaults() if self.partner_id else {}
        )
        signer["signer_email"] = signer.get("signer_email") or self.email_from
        context = {f"default_{name}": value for name, value in signer.items()}
        context.update(
            default_crm_lead_id=self.id,
            default_res_model="res.partner",
            default_res_id=self.partner_id.id,
        )
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Request an electronic signature"),
            "res_model": "sign.esignatures.send.wizard",
            "view_mode": "form",
            "target": "new",
            "context": context,
        }
