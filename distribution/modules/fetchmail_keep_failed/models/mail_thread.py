# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import logging

from odoo import api, models

_logger = logging.getLogger(__name__)


class MailThread(models.AbstractModel):
    _inherit = "mail.thread"

    @api.model
    def message_process(
        self,
        model,
        message,
        custom_values=None,
        save_original=False,
        strip_attachments=False,
        thread_id=None,
    ):
        parent = super()
        arguments = {
            "custom_values": custom_values,
            "save_original": save_original,
            "strip_attachments": strip_attachments,
            "thread_id": thread_id,
        }
        server_id = self.env.context.get("default_fetchmail_server_id")
        # Other callers (mail gateway script, retry) must see the failure
        if not server_id or self.env.context.get("fetchmail_keep_failed_retry"):
            return parent.message_process(model, message, **arguments)
        try:
            with self.env.cr.savepoint():
                return parent.message_process(model, message, **arguments)
        except Exception as error:
            # Fetchmail would only write an INFO line, then mark the message as
            # read (IMAP) or delete it (POP): keep it here instead.
            kept = self.env["fetchmail.failed.message"].sudo()._keep(message, error)
            # No content in the warning, which may be sent to an error tracker
            _logger.error(
                "Incoming message kept after a %s (fetchmail server %s, record %s)",
                type(error).__name__,
                server_id,
                kept.id,
            )
            _logger.info("Processing failure", exc_info=True)
            return False
