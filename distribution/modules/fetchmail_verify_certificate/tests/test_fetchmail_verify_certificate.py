# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import ssl
from unittest.mock import patch

from odoo.exceptions import UserError
from odoo.tests import TransactionCase

_MODULE = "odoo.addons.fetchmail_verify_certificate.models.fetchmail_server"
_MAIL = "odoo.addons.mail.models.fetchmail"


class TestFetchmailVerifyCertificate(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.server = cls.env["fetchmail.server"].create(
            {
                "name": "Test",
                "server_type": "imap",
                "server": "imap.example.org",
                "port": 993,
                "is_ssl": True,
                "user": "user@example.org",
                "password": "test",
            }
        )

    def _assert_verifying(self, context):
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertTrue(context.check_hostname)

    def test_imap_verifies_by_default(self):
        with patch(f"{_MODULE}.OdooIMAP4_SSL") as imap:
            self.server._connect__()
        self._assert_verifying(imap.call_args.kwargs["ssl_context"])
        imap.return_value.login.assert_called_once_with("user@example.org", "test")

    def test_pop_verifies_by_default(self):
        self.server.write({"server_type": "pop", "port": 995})
        with patch(f"{_MODULE}.OdooPOP3_SSL") as pop:
            self.server._connect__()
        self._assert_verifying(pop.call_args.kwargs["context"])
        pop.return_value.pass_.assert_called_once_with("test")

    def test_verification_can_be_disabled(self):
        self.server.verify_certificate = False
        with patch(f"{_MAIL}.OdooIMAP4_SSL") as imap:
            self.server._connect__()
        self.assertNotIn("ssl_context", imap.call_args.kwargs)

    def test_untrusted_certificate_is_reported(self):
        error = ssl.SSLCertVerificationError("certificate verify failed")
        with patch(f"{_MODULE}.OdooIMAP4_SSL", side_effect=error):
            with self.assertRaisesRegex(UserError, "certificate verify failed"):
                self.server.button_confirm_login()
        self.assertEqual(self.server.state, "draft")

    def test_archived_server_is_refused(self):
        self.server.active = False
        with patch(f"{_MODULE}.OdooIMAP4_SSL") as imap:
            with self.assertRaises(UserError):
                self.server._connect__()
        imap.assert_not_called()
