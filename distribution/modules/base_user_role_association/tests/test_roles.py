# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import Command
from odoo.exceptions import AccessError
from odoo.tests.common import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestAssociationRoles(TransactionCase):
    def _user_with(self, login, *roles):
        user = new_test_user(self.env, login=login, groups="base.group_user")
        user.role_line_ids = [
            Command.create(
                {"role_id": self.env.ref(f"base_user_role_association.{role}").id}
            )
            for role in roles
        ]
        user.set_groups_from_roles()
        return user

    def test_secretary_keeps_the_register_but_not_the_accounts(self):
        user = self._user_with("secretary", "role_secretary")
        env = self.env(user=user)
        self.assertTrue(env.user._is_internal())
        for model in (
            "res.partner",
            "sale.order",
            "event.event",
            "helpdesk.ticket",
            "document.page",
            "mailing.mailing",
            "project.task",
        ):
            env[model].check_access("create")
        for model in ("account.bank.statement.line", "hr.applicant"):
            if model in env:
                with self.assertRaises(AccessError):
                    env[model].check_access("create")

    def test_volunteer_follows_missions_only(self):
        env = self.env(user=self._user_with("volunteer", "role_volunteer"))
        env["project.task"].check_access("create")
        env["event.registration"].check_access("write")
        for model in ("sale.order", "account.move", "helpdesk.ticket"):
            with self.assertRaises(AccessError):
                env[model].check_access("create")

    def test_secretary_and_treasurer_add_up(self):
        user = self._user_with("both", "role_secretary", "role_treasurer")
        for group in (
            "account_group_treasurer.group_treasurer",
            "event.group_event_user",
        ):
            self.assertTrue(user.has_group(group), group)

    def test_french_names(self):
        self.env["res.lang"]._activate_lang("fr_FR")
        self.env.ref("base.module_base_user_role_association")._update_translations(
            "fr_FR"
        )
        names = [
            self.env.ref(f"base_user_role_association.{role}")
            .with_context(lang="fr_FR")
            .name
            for role in ("role_secretary", "role_volunteer", "role_treasurer")
        ]
        self.assertEqual(names, ["Secrétaire", "Bénévole", "Trésorier"])
