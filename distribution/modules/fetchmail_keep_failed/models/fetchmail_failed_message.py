# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import base64
import email
import email.policy
import xmlrpc.client as xmlrpclib
from datetime import timedelta

from odoo import SUPERUSER_ID, api, fields, models

RETENTION_PARAM = "fetchmail_keep_failed.retention_days"
RETENTION_DAYS = 90
HEADERS = (("subject", "Subject"), ("email_from", "From"), ("message_id", "Message-Id"))


class FetchmailFailedMessage(models.Model):
    _name = "fetchmail.failed.message"
    _description = "Incoming Message Kept After a Failure"
    _order = "id desc"
    _rec_name = "subject"

    server_id = fields.Many2one(
        "fetchmail.server",
        string="Incoming Mail Server",
        ondelete="set null",
        index=True,
        readonly=True,
    )
    subject = fields.Char(readonly=True)
    email_from = fields.Char(string="From", readonly=True)
    message_id = fields.Char(string="Message-Id", index=True, readonly=True)
    error = fields.Text(readonly=True)
    raw_message = fields.Binary(
        string="Message", attachment=True, required=True, readonly=True
    )
    raw_filename = fields.Char(compute="_compute_raw_filename")

    def _compute_raw_filename(self):
        for message in self:
            message.raw_filename = f"message-{message.id}.eml"

    @api.model
    def _read_headers(self, message):
        parsed = email.message_from_bytes(message, policy=email.policy.SMTP)
        headers = {}
        for field_name, header in HEADERS:
            try:
                headers[field_name] = str(parsed.get(header) or "").strip()[:500]
            except Exception:  # a malformed header must not lose the message
                headers[field_name] = False
        return headers

    @api.model
    def _keep(self, message, error):
        """Store a message that could not be processed, once."""
        if isinstance(message, xmlrpclib.Binary):
            message = bytes(message.data)
        if isinstance(message, str):
            message = message.encode()
        server_id = self.env.context.get("default_fetchmail_server_id")
        headers = self._read_headers(message)
        reason = f"{type(error).__name__}: {error}"
        if headers["message_id"]:
            known = self.search(
                [
                    ("message_id", "=", headers["message_id"]),
                    ("server_id", "=", server_id),
                ],
                limit=1,
            )
            if known:
                known.error = reason
                return known
        return self.create(
            dict(
                headers,
                server_id=server_id,
                error=reason,
                raw_message=base64.b64encode(message),
            )
        )

    def action_retry(self):
        """Process the message again, as the scheduled action would.

        A failure is raised to the user and the message stays here.
        """
        self.check_access("write")
        for failed in self:
            server = failed.server_id
            self.env["mail.thread"].with_user(SUPERUSER_ID).with_context(
                default_fetchmail_server_id=server.id,
                fetchmail_keep_failed_retry=True,
            ).message_process(
                server.object_id.model,
                base64.b64decode(failed.raw_message),
                save_original=server.original,
                strip_attachments=bool(server) and not server.attach,
            )
        self.unlink()
        action = self.env["ir.actions.act_window"]._for_xml_id(
            "fetchmail_keep_failed.fetchmail_failed_message_action"
        )
        action["target"] = "main"
        return action

    @api.autovacuum
    def _gc_old_messages(self):
        days = int(
            self.env["ir.config_parameter"]
            .sudo()
            .get_param(RETENTION_PARAM, RETENTION_DAYS)
        )
        if days > 0:
            deadline = fields.Datetime.now() - timedelta(days=days)
            self.search([("create_date", "<", deadline)]).unlink()
