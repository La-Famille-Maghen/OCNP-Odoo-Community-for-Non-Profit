# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from lxml import etree

from odoo.tests.common import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestPartnerForm(TransactionCase):
    def _open_contact(self, login, groups):
        """Read every field of the contact form, as the web client does."""
        user = new_test_user(self.env, login=login, groups=groups)
        partner = self.env["res.partner"].create({"name": "Contact"})
        view = self.env["res.partner"].with_user(user).get_view(view_type="form")
        names = {
            node.get("name")
            for node in etree.fromstring(view["arch"]).iter("field")
            if not any(parent.tag == "field" for parent in node.iterancestors())
        }
        partner.with_user(user).web_read({name: {} for name in names})
        return names

    def test_user_without_sales_rights_opens_a_contact(self):
        names = self._open_contact("without_sales", "base.group_user")
        self.assertNotIn("subscription_count", names)

    def test_salesperson_keeps_the_subscriptions_button(self):
        names = self._open_contact(
            "with_sales", "base.group_user,sales_team.group_sale_salesman"
        )
        self.assertIn("subscription_count", names)
