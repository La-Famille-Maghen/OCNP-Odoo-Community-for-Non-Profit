# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import ssl

from odoo import fields, models
from odoo.exceptions import UserError

from odoo.addons.mail.models.fetchmail import MAIL_TIMEOUT, OdooIMAP4_SSL, OdooPOP3_SSL


class FetchmailServer(models.Model):
    _inherit = "fetchmail.server"

    verify_certificate = fields.Boolean(
        default=True,
        help="Refuse the connection when the server certificate is not issued "
        "by a trusted authority or does not match the server name.",
    )

    def _connect__(self, allow_archived=False):  # noqa: PLW3201
        # Odoo passes no SSL context, and the imaplib / poplib default one
        # accepts any certificate.
        self.ensure_one()
        connection_type = self._get_connection_type()
        if not (
            self.is_ssl
            and self.verify_certificate
            and connection_type in ("imap", "pop")
        ):
            return super()._connect__(allow_archived=allow_archived)
        if not allow_archived and not self.active:
            raise UserError(
                self.env._(
                    'The server "%s" cannot be used because it is archived.',
                    self.display_name,
                )
            )
        context = ssl.create_default_context()
        if connection_type == "imap":
            connection = OdooIMAP4_SSL(
                self.server,
                int(self.port),
                ssl_context=context,
                timeout=MAIL_TIMEOUT,
            )
            self._imap_login__(connection)
        else:
            connection = OdooPOP3_SSL(
                self.server, int(self.port), context=context, timeout=MAIL_TIMEOUT
            )
            connection.user(self.user)
            connection.pass_(self.password)
        return connection
