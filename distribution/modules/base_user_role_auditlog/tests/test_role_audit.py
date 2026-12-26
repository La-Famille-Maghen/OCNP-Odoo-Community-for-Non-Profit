# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import Command
from odoo.tests.common import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestRoleAudit(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = new_test_user(cls.env, login="role_audit", groups="base.group_user")
        cls.role = cls.env["res.users.role"].create({"name": "Audited role"})

    def _logs(self, model, res_id, method):
        return self.env["auditlog.log"].search(
            [
                ("model_id.model", "=", model),
                ("res_id", "=", res_id),
                ("method", "=", method),
            ]
        )

    def _assignment(self):
        return self.role.line_ids.filtered(lambda line: line.user_id == self.user)

    def test_assignment_made_on_the_role_is_traced(self):
        self.role.write({"line_ids": [Command.create({"user_id": self.user.id})]})
        line = self._assignment()
        created = self._logs("res.users.role.line", line.id, "create")
        self.assertEqual(len(created), 1)
        values = {log.field_name: log.new_value for log in created.line_ids}
        self.assertIn(self.user.display_name, values["user_id"])
        self.assertIn(self.role.name, values["role_id"])

    def test_end_date_and_removal_are_traced(self):
        self.role.write({"line_ids": [Command.create({"user_id": self.user.id})]})
        line = self._assignment()
        line.date_to = "2030-01-01"
        changed = self._logs("res.users.role.line", line.id, "write")
        self.assertIn("date_to", changed.line_ids.mapped("field_name"))
        line_id = line.id
        line.unlink()
        self.assertEqual(
            len(self._logs("res.users.role.line", line_id, "unlink")), 1
        )

    def test_assignment_made_on_the_user_is_traced(self):
        self.user.write({"role_line_ids": [Command.create({"role_id": self.role.id})]})
        line = self.user.role_line_ids
        self.assertTrue(self._logs("res.users.role.line", line.id, "create"))
        line_id = line.id
        self.user.write({"role_line_ids": [Command.delete(line_id)]})
        self.assertTrue(self._logs("res.users.role.line", line_id, "unlink"))

    def test_role_changes_are_traced(self):
        self.assertTrue(self._logs("res.users.role", self.role.id, "create"))
        self.role.name = "Audited role, renamed"
        self.assertTrue(self._logs("res.users.role", self.role.id, "write"))
