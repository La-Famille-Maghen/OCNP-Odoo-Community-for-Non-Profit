# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestEventAccount(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env["res.company"].create(
            {"name": "Test association", "country_id": cls.env.ref("base.fr").id}
        )
        cls.charts = cls.env["account.chart.template"]
        cls.charts.try_loading("fr", company=cls.company, install_demo=False)
        category = cls.env.ref("event_product.product_category_events")
        cls.category = category.with_company(cls.company)

    def _account(self, code):
        accounts = self.env["account.account"].with_company(self.company)
        return accounts.search(
            [*accounts._check_company_domain(self.company), ("code", "=", code)]
        )

    def test_tickets_are_services(self):
        self.assertEqual(
            self.category.property_account_income_categ_id, self._account("706000")
        )

    def test_ticket_product_is_in_the_category(self):
        ticket = self.env.ref("event_product.product_product_event")
        self.assertEqual(ticket.categ_id, self.category)

    def test_a_chosen_account_is_kept(self):
        chosen = self._account("756200")
        self.assertTrue(chosen)
        self.category.property_account_income_categ_id = chosen
        self.charts._set_association_categories(self.company)
        self.assertEqual(self.category.property_account_income_categ_id, chosen)
