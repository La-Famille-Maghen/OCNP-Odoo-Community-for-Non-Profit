# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import models
from odoo.tools import email_split


class MailThread(models.AbstractModel):
    _inherit = "mail.thread"

    def _notify_get_recipients(self, message, msg_vals=False, **kwargs):
        recipients = super()._notify_get_recipients(
            message, msg_vals=msg_vals, **kwargs
        )
        if self._is_already_addressed_outside(message, msg_vals):
            return [r for r in recipients if not r.get("share")]
        return recipients

    def _is_already_addressed_outside(self, message, msg_vals):
        """Whether this is an incoming e-mail whose sender already chose outside
        recipients. A copy from Odoo would then reach people who were left out,
        for instance the job board that relayed an application.

        A message addressed only to our own domains still reaches the external
        followers: this is how a reply to a notification is passed on."""
        values = msg_vals or {}
        if (values.get("message_type") or message.message_type) != "email":
            return False
        own_domains = self.env["mail.alias.domain"]._get_own_domains()
        if not own_domains:
            # Nothing tells outsiders apart: keep the standard behaviour.
            return False
        addressed = ",".join(
            values.get(name) or message.sudo()[name] or ""
            for name in ("incoming_email_to", "incoming_email_cc")
        )
        return any(
            address.lower().rsplit("@", 1)[-1] not in own_domains
            for address in email_split(addressed)
        )
