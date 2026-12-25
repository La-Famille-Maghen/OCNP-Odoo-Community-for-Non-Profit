# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import base64
from unittest.mock import patch

from odoo import SUPERUSER_ID
from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged

LOGGER = "odoo.addons.fetchmail_keep_failed.models.mail_thread"
RAW = (
    b"From: Jane <jane@example.com>\r\n"
    b"To: inbox@example.com\r\n"
    b"Subject: Application\r\n"
    b"Message-Id: <keep-failed-1@example.com>\r\n"
    b"\r\n"
    b"Hello\r\n"
)


def failing_message_new(model, msg_dict, custom_values=None):
    model.env["res.partner"].create({"name": "Half done"})
    raise ValueError("boom")


@tagged("post_install", "-at_install")
class TestFetchmailKeepFailed(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.server = cls.env["fetchmail.server"].create(
            {"name": "Inbox", "server_type": "imap", "server": "imap.example.com"}
        )
        cls.Failed = cls.env["fetchmail.failed.message"]

    def _process(self, raw=RAW):
        return (
            self.env["mail.thread"]
            .with_user(SUPERUSER_ID)
            .with_context(default_fetchmail_server_id=self.server.id)
            .message_process("res.partner", raw)
        )

    def _failing(self):
        return patch.object(
            type(self.env["res.partner"]), "message_new", failing_message_new
        )

    def _fail(self, raw=RAW):
        with self._failing(), self.assertLogs(LOGGER, "ERROR") as logs:
            self.assertFalse(self._process(raw))
        return logs

    def _kept(self):
        return self.Failed.search([("server_id", "=", self.server.id)])

    def _partners(self, name):
        return self.env["res.partner"].search_count([("name", "=", name)])

    def test_processed_message_is_not_kept(self):
        self.assertTrue(self._process())
        self.assertFalse(self._kept())

    def test_failed_message_is_kept_and_nothing_half_done(self):
        logs = self._fail()
        kept = self._kept()
        self.assertEqual(len(kept), 1)
        self.assertEqual(kept.subject, "Application")
        self.assertEqual(kept.email_from, "Jane <jane@example.com>")
        self.assertEqual(kept.message_id, "<keep-failed-1@example.com>")
        self.assertEqual(kept.error, "ValueError: boom")
        self.assertEqual(base64.b64decode(kept.raw_message), RAW)
        self.assertEqual(self.server.failed_message_count, 1)
        self.assertEqual(self._partners("Half done"), 0)
        # Nothing of the message in the error line
        self.assertNotIn("jane@example.com", "".join(logs.output))
        self.assertNotIn("Application", "".join(logs.output))

    def test_same_message_is_kept_once(self):
        self._fail()
        self._fail()
        self.assertEqual(len(self._kept()), 1)

    def test_unreadable_header_does_not_lose_the_message(self):
        self._fail(b"Subject: =?unknown?q?x?=\r\nFrom: <<<\r\n\r\nHello\r\n")
        self.assertEqual(len(self._kept()), 1)

    def test_other_callers_still_get_the_error(self):
        with self._failing(), self.assertRaisesRegex(ValueError, "boom"):
            self.env["mail.thread"].message_process("res.partner", RAW)
        self.assertFalse(self._kept())

    def test_retry(self):
        self._fail()
        self.server.object_id = self.env.ref("base.model_res_partner")
        kept = self._kept()
        with self._failing(), self.assertRaisesRegex(ValueError, "boom"):
            kept.action_retry()
        self.assertTrue(kept.exists())
        before = self.env["res.partner"].search_count([])
        kept.action_retry()
        self.assertFalse(kept.exists())
        self.assertEqual(self.env["res.partner"].search_count([]), before + 1)

    def test_reserved_to_administrators(self):
        self._fail()
        user = new_test_user(self.env, login="keep_failed_user")
        kept = self._kept().with_user(user)
        with self.assertRaises(AccessError):
            kept.read(["subject"])
        with self.assertRaises(AccessError):
            kept.action_retry()

    def test_old_messages_are_deleted(self):
        self._fail()
        kept = self._kept()
        self.Failed._gc_old_messages()
        self.assertTrue(kept.exists())
        self.env.cr.execute(
            "UPDATE fetchmail_failed_message "
            "SET create_date = create_date - interval '91 days' WHERE id = %s",
            [kept.id],
        )
        kept.invalidate_recordset()
        self.env["ir.config_parameter"].sudo().set_param(
            "fetchmail_keep_failed.retention_days", 0
        )
        self.Failed._gc_old_messages()
        self.assertTrue(kept.exists())
        self.env["ir.config_parameter"].sudo().set_param(
            "fetchmail_keep_failed.retention_days", 90
        )
        self.Failed._gc_old_messages()
        self.assertFalse(kept.exists())
