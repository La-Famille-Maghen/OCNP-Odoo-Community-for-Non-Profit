from odoo import api, fields, models


class SignEsignaturesOwnerMixin(models.AbstractModel):
    """Counter and buttons for any model whose records are sent for signature.

    A module adding a model inherits this mixin and also extends
    `sign.esignatures.envelope._get_allowed_res_models`.
    """

    _name = "sign.esignatures.owner.mixin"
    _description = "Records sent for electronic signature"

    esignature_envelope_count = fields.Integer(
        compute="_compute_esignature_envelope_count",
        # Without the group, envelopes cannot be read: hide the counter too.
        groups="sign_esignatures_com.group_esignature_sender",
    )

    @api.depends()
    def _compute_esignature_envelope_count(self):
        counts = dict(
            self.env["sign.esignatures.envelope"]._read_group(
                [("res_model", "=", self._name), ("res_id", "in", self.ids)],
                ["res_id"],
                ["__count"],
            )
        )
        for record in self:
            record.esignature_envelope_count = counts.get(record.id, 0)

    def _esignature_signer_defaults(self):
        """Signer values proposed by the send wizard for this record."""
        self.ensure_one()
        return {}

    def action_view_esignature_envelopes(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Signature envelopes"),
            "res_model": "sign.esignatures.envelope",
            "view_mode": "list,form",
            "domain": [("res_model", "=", self._name), ("res_id", "=", self.id)],
            "context": {"default_res_model": self._name, "default_res_id": self.id},
        }

    def action_open_esignature_send_wizard(self):
        self.ensure_one()
        context = {"default_res_model": self._name, "default_res_id": self.id}
        context.update(
            {
                f"default_{name}": value
                for name, value in self._esignature_signer_defaults().items()
            }
        )
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Request an electronic signature"),
            "res_model": "sign.esignatures.send.wizard",
            "view_mode": "form",
            "target": "new",
            "context": context,
        }
