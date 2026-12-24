# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import Command
from odoo.exceptions import AccessError
from odoo.tests.common import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestTreasurer(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env["res.company"].create({"name": "Treasury test"})
        env = cls.env(context={"allowed_company_ids": cls.company.ids})
        cls.bank = env["account.account"].create(
            {"code": "512900", "name": "Bank", "account_type": "asset_cash"}
        )
        suspense = env["account.account"].create(
            {"code": "471900", "name": "Suspense", "account_type": "asset_current"}
        )
        cls.company.account_journal_suspense_account_id = suspense
        cls.journal = env["account.journal"].create(
            {
                "name": "Bank",
                "code": "BNKT",
                "type": "bank",
                "default_account_id": cls.bank.id,
                "suspense_account_id": suspense.id,
            }
        )

    def _user(self, login, groups):
        return new_test_user(
            self.env,
            login=login,
            groups=groups,
            company_id=self.company.id,
            company_ids=[Command.set(self.company.ids)],
        )

    def _record_line(self, user):
        lines = self.env["account.bank.statement.line"].with_user(user)
        return lines.with_company(self.company).create(
            {"journal_id": self.journal.id, "payment_ref": "Gift", "amount": 10.0}
        )

    def test_treasurer_records_a_statement_line(self):
        user = self._user(
            "treasurer", "base.group_user,account_group_treasurer.group_treasurer"
        )
        self.assertEqual(self._record_line(user).amount, 10.0)
        self.assertTrue(user.has_group("account.group_account_basic"))
        if "account.statement.import" in self.env:
            wizard = self.env["account.statement.import"].with_user(user)
            self.assertTrue(wizard.has_access("create"))

    def test_invoicing_alone_cannot(self):
        user = self._user("biller", "base.group_user,account.group_account_invoice")
        with self.assertRaises(AccessError):
            self._record_line(user)

    def test_role_is_offered_on_the_user_form_and_given_to_nobody(self):
        group = self.env.ref("account_group_treasurer.group_treasurer")
        self.assertTrue(group.privilege_id)
        self.assertFalse(group.user_ids)
