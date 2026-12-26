# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import models


class ResUsers(models.Model):
    _inherit = "res.users"

    def _update_last_login(self):
        # Called once the password (or external provider) has been accepted
        result = super()._update_last_login()
        self.env.user._log_security_event("sign_in")
        return result

    def _set_password(self):
        result = super()._set_password()
        for user in self:
            user._log_security_event("password_change")
        return result

    def _inverse_token(self):
        # Second factor (auth_totp): a computed field, which Audit Log skips.
        # Not hooked on write(): Audit Log replaces that method on the model.
        result = super()._inverse_token()
        for user in self:
            state = "enabled" if user.sudo().totp_secret else "disabled"
            user._log_security_event(f"two_factor_{state}")
        return result

    def _log_security_event(self, event):
        """Record an event that no field change shows. Never any value.

        Recorded as long as the rule on users is confirmed.
        """
        self.ensure_one()
        rule = (
            self.env["auditlog.rule"]
            .sudo()
            .search(
                [("model_model", "=", "res.users"), ("state", "=", "confirmed")],
                limit=1,
            )
        )
        if rule:
            self.env["auditlog.log"].sudo().create(
                {
                    "model_id": rule.model_id.id,
                    "res_id": self.id,
                    "name": self.sudo().display_name,
                    "method": event,
                    "user_id": self.env.uid,
                }
            )
