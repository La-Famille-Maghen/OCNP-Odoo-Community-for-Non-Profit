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
            "sign.oca.template",
            "sign.oca.request",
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
        for model in (
            "sale.order",
            "account.move",
            "helpdesk.ticket",
            "sign.oca.template",
        ):
            with self.assertRaises(AccessError):
                env[model].check_access("create")

    def _sale_order(self):
        product = self.env["product.product"].create(
            {"name": "Membership fee", "type": "service"}
        )
        partner = self.env["res.partner"].create({"name": "Member"})
        return self.env["sale.order"].create(
            {
                "partner_id": partner.id,
                "order_line": [Command.create({"product_id": product.id})],
            }
        )

    def test_volunteer_does_not_read_sales_documents(self):
        order = self._sale_order()
        env = self.env(user=self._user_with("volunteer", "role_volunteer"))
        self.assertFalse(env["sale.order"].search([("id", "=", order.id)]))
        self.assertFalse(env["sale.order.line"].search([("order_id", "=", order.id)]))
        with self.assertRaises(AccessError):
            order.with_env(env).read(["amount_total"])

    def test_other_rights_still_open_sales_documents(self):
        order = self._sale_order()
        for login, roles in (
            ("volunteer_secretary", ("role_volunteer", "role_secretary")),
            ("volunteer_treasurer", ("role_volunteer", "role_treasurer")),
        ):
            env = self.env(user=self._user_with(login, *roles))
            self.assertTrue(env["sale.order"].search([("id", "=", order.id)]), login)
        # Without the volunteer role, a project user keeps the standard behaviour.
        user = new_test_user(
            self.env,
            login="project",
            groups="base.group_user,project.group_project_user",
        )
        orders = self.env(user=user)["sale.order"]
        self.assertTrue(orders.search([("id", "=", order.id)]))

    def test_volunteer_works_on_a_mission_sold_to_someone(self):
        if "sale_line_id" not in self.env["project.task"]._fields:
            self.skipTest("sale_project is not installed")
        order = self._sale_order()
        project = self.env["project.project"].create(
            {"name": "Missions", "allow_billable": True}
        )
        task = self.env["project.task"].create(
            {
                "name": "Bar",
                "project_id": project.id,
                "sale_line_id": order.order_line.id,
            }
        )
        mission = task.with_user(self._user_with("volunteer", "role_volunteer"))
        mission.web_read(
            {"name": {}, "sale_line_id": {"fields": {"display_name": {}}}}
        )
        mission.write({"name": "Evening bar"})
        self.assertEqual(task.name, "Evening bar")

    def test_volunteer_checks_in_a_paid_registration(self):
        if "sale_order_id" not in self.env["event.registration"]._fields:
            self.skipTest("event_sale is not installed")
        event = self.env["event.event"].create(
            {
                "name": "General meeting",
                "date_begin": "2030-01-01 10:00:00",
                "date_end": "2030-01-01 12:00:00",
            }
        )
        product = self.env["product.product"].create(
            {"name": "Ticket", "type": "service", "service_tracking": "event"}
        )
        ticket = self.env["event.event.ticket"].create(
            {"name": "Seat", "event_id": event.id, "product_id": product.id}
        )
        partner = self.env["res.partner"].create({"name": "Guest"})
        line = {
            "product_id": product.id,
            "event_id": event.id,
            "event_ticket_id": ticket.id,
        }
        order = self.env["sale.order"].create(
            {"partner_id": partner.id, "order_line": [Command.create(line)]}
        )
        registration = self.env["event.registration"].create(
            {
                "event_id": event.id,
                "name": "Camille",
                "sale_order_id": order.id,
                "sale_order_line_id": order.order_line.id,
            }
        )
        order.action_confirm()
        user = self._user_with("volunteer", "role_volunteer")
        desk = self.env(user=user)["event.registration"]
        summary = desk.register_attendee(registration.barcode, event.id)
        self.assertEqual(summary["status"], "confirmed_registration")
        self.assertEqual(registration.state, "done")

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
