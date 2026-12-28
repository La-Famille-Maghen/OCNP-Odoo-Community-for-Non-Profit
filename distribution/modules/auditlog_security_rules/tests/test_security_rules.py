# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from unittest.mock import MagicMock, patch

from odoo import Command
from odoo.tests.common import TransactionCase, tagged

SECRET = "Sup3r-Secret-Value-For-Test!"  # verifier-secrets: ignorer
SESSION = "abcdef-session-identifier-for-test"


@tagged("post_install", "-at_install")
class TestSecurityRules(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.group = cls.env["res.groups"].create({"name": "Audited group"})
        cls.user = cls.env["res.users"].create(
            {"name": "Audited", "login": "audited", "password": SECRET}
        )

    def _logs(self, model, res_id, method=None):
        domain = [("model_id.model", "=", model), ("res_id", "=", res_id)]
        if method:
            domain.append(("method", "=", method))
        return self.env["auditlog.log"].search(domain)

    def _assert_no_secret(self, *secrets):
        self.env.flush_all()
        self.env.cr.execute(
            "SELECT old_value, new_value, old_value_text, new_value_text"
            "  FROM auditlog_log_line"
        )
        rows = self.env.cr.fetchall()
        self.assertTrue(rows)
        recorded = repr(rows)
        for secret in secrets:
            self.assertNotIn(secret, recorded)

    def test_rules_are_active_and_logs_are_purged(self):
        models = (
            self.env["auditlog.rule"]
            .search([("state", "=", "confirmed")])
            .mapped("model_model")
        )
        for model in ("res.users", "res.groups", "ir.model.access", "ir.rule"):
            self.assertIn(model, models)
        self.assertTrue(self.env.ref("auditlog.ir_cron_auditlog_autovacuum").active)

    def test_group_membership_is_traced_from_both_sides(self):
        self.user.write({"group_ids": [Command.link(self.group.id)]})
        lines = self._logs("res.users", self.user.id, "write").line_ids
        self.assertIn("group_ids", lines.mapped("field_name"))
        self.group.write({"user_ids": [Command.unlink(self.user.id)]})
        lines = self._logs("res.groups", self.group.id, "write").line_ids
        self.assertIn("user_ids", lines.mapped("field_name"))

    def test_password_is_never_recorded(self):
        self.user.write({"password": SECRET + "2", "name": "Audited again"})
        self.assertEqual(
            len(self._logs("res.users", self.user.id, "password_change")), 2
        )
        self._assert_no_secret(SECRET)

    def test_password_is_not_recorded_by_a_fast_rule(self):
        rule = self.env.ref("auditlog_security_rules.auditlog_rule_res_users")
        rule.set_to_draft()
        rule.log_type = "fast"
        rule.set_to_confirmed()

        def restore():
            # The rollback does not bring the patches back: the tests that
            # follow would run without the rule on users.
            rule.set_to_draft()
            rule.log_type = "full"
            rule.set_to_confirmed()

        self.addCleanup(restore)
        user = self.env["res.users"].create(
            {"name": "Fast", "login": "fast", "password": SECRET + "3"}
        )
        user.write({"password": SECRET + "4"})
        self.assertTrue(self._logs("res.users", user.id, "create"))
        self._assert_no_secret(SECRET)

    def test_second_factor_is_traced_without_its_secret(self):
        secret = "ABCDEFGH" * 4  # any base32 value, verifier-secrets: ignorer
        self.user.sudo().totp_secret = secret
        self.user.sudo().write({"totp_secret": False})
        for event in ("two_factor_enabled", "two_factor_disabled"):
            self.assertEqual(len(self._logs("res.users", self.user.id, event)), 1)
        self._assert_no_secret(secret)

    def test_sign_in_is_traced(self):
        uid = self.env["res.users"].authenticate(
            {"type": "password", "login": "audited", "password": SECRET},
            {"interactive": False},
        )["uid"]
        self.assertEqual(uid, self.user.id)
        log = self._logs("res.users", self.user.id, "sign_in")
        self.assertEqual(len(log), 1)
        self.assertEqual(log.user_id, self.user)

    def test_nothing_recorded_once_the_rule_on_users_is_stopped(self):
        rule = self.env.ref("auditlog_security_rules.auditlog_rule_res_users")
        rule.set_to_draft()
        self.addCleanup(rule.set_to_confirmed)
        self.user._log_security_event("sign_in")
        self.assertFalse(self._logs("res.users", self.user.id, "sign_in"))

    def test_session_identifier_is_not_stored(self):
        request = MagicMock()
        request.env = self.env
        request.session.sid = SESSION
        sessions = self.env["auditlog.http.session"]
        with patch(
            "odoo.addons.auditlog_security_rules.models.auditlog_http_session.request",
            request,
        ):
            first = sessions.current_http_session()
            second = sessions.current_http_session()
        self.assertEqual(first, second)
        name = sessions.browse(first).name
        self.assertTrue(name.startswith("sha256:"))
        self.assertNotIn(SESSION, name)
