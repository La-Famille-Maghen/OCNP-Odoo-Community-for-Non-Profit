# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import logging
import re

from odoo import api, models
from odoo.tools.mail import (
    decode_message_header,
    email_normalize,
    email_split_and_format,
)

_logger = logging.getLogger(__name__)


class MailThread(models.AbstractModel):
    _inherit = "mail.thread"

    @api.model
    def message_parse(self, message, save_original=False):
        msg_dict = super().message_parse(message, save_original=save_original)
        original = self._mail_gateway_get_original_sender(message, msg_dict)
        if original:
            _logger.info(
                "Message %s relayed by a mailing list: original sender restored",
                msg_dict.get("message_id"),
            )
            msg_dict["email_from"] = msg_dict["from"] = original
        return msg_dict

    @api.model
    def _mail_gateway_get_list_domains(self):
        """Your own domains: the alias domains, plus those listed in the
        ``mail_gateway_original_sender.list_domains`` system parameter."""
        # A configuration table: every row is needed.
        # pylint: disable-next=no-search-all
        domains = self.env["mail.alias.domain"].sudo().search([]).mapped("name")
        parameters = self.env["ir.config_parameter"].sudo()
        extra = parameters.get_param("mail_gateway_original_sender.list_domains")
        domains += (extra or "").split(",")
        return {name.strip().lower() for name in domains if name.strip()}

    @api.model
    def _mail_gateway_get_original_sender(self, message, msg_dict):
        """Return the real author of a message rewritten by one of our lists.

        Lists such as Google Groups or Mailman replace ``From`` with their own
        address when the author's domain enforces DMARC. Odoo then sees a
        single sender for all those messages. ``False`` is returned whenever the
        rewrite cannot be established safely, so ``From`` is kept.
        """
        list_id = decode_message_header(message, "List-ID")
        header = decode_message_header(message, "X-Original-From")
        relay = email_normalize(msg_dict.get("email_from"))
        if not (list_id and header and relay):
            return False

        # The relay must be the list itself: list@domain <-> List-ID list.domain
        local_part, domain = relay.rsplit("@", 1)
        bracketed = re.search(r"<([^<>]*)>\s*$", list_id)
        list_name = (bracketed.group(1) if bracketed else list_id).strip().lower()
        if list_name != f"{local_part}.{domain}":
            return False

        # Only lists hosted on our own domains are trusted
        own_domains = self._mail_gateway_get_list_domains()
        if domain not in own_domains:
            return False

        candidates = email_split_and_format(header)
        address = len(candidates) == 1 and email_normalize(candidates[0])
        if not address:
            return False
        sender = decode_message_header(message, "X-Original-Sender")
        if sender and email_normalize(sender) != address:
            return False

        # A header must never grant the identity of a colleague
        if address.rsplit("@", 1)[1] in own_domains:
            return False
        internal_users = self.env["res.users"].sudo()
        if internal_users.search_count(
            [("share", "=", False), ("email_normalized", "=", address)], limit=1
        ):
            return False
        return candidates[0]
