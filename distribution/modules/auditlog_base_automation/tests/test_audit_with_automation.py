# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestAuditWithAutomation(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.model = cls.env["ir.model"]._get("res.partner.category")

    def setUp(self):
        super().setUp()
        rule = self.env["auditlog.rule"].create(
            {
                "name": "Audited categories",
                "model_id": self.model.id,
                "log_type": "full",
                "log_read": False,
                "log_export_data": False,
            }
        )
        rule.set_to_confirmed()

    def _assert_each_change_is_logged_once(self):
        category = self.env["res.partner.category"].create({"name": "Audited"})
        category.name = "Audited, renamed"
        res_id = category.id
        category.unlink()
        for method in ("create", "write", "unlink"):
            logs = self.env["auditlog.log"].search(
                [
                    ("model_id", "=", self.model.id),
                    ("res_id", "=", res_id),
                    ("method", "=", method),
                ]
            )
            self.assertEqual(len(logs), 1, method)

    def test_still_logged_after_an_automation_rule_is_saved(self):
        automation = self.env["base.automation"].create(
            {
                "name": "Any rule",
                "model_id": self.model.id,
                "trigger": "on_create_or_write",
            }
        )
        self._assert_each_change_is_logged_once()
        automation.name = "Any rule, renamed"
        self._assert_each_change_is_logged_once()
        automation.unlink()
        self._assert_each_change_is_logged_once()

    def test_still_logged_after_the_models_are_set_up_again(self):
        # What adding a custom field does
        self.env.registry._setup_models__(self.env.cr, [])
        self._assert_each_change_is_logged_once()
