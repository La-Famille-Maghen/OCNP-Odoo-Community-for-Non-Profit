from odoo.tests import TransactionCase, tagged

from ..models.account_chart_template import ACCOUNTS, CATEGORY_ACCOUNTS


@tagged("post_install", "-at_install")
class TestAssociationChart(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env["res.company"].create(
            {"name": "Association d'essai", "country_id": cls.env.ref("base.fr").id}
        )
        cls.chart = cls.env["account.chart.template"]
        cls.chart.try_loading("fr", company=cls.company, install_demo=False)

    def _account(self, code):
        accounts = self.env["account.account"].with_company(self.company)
        return accounts.search([*accounts._check_company_domain(self.company), ("code", "=", code)])

    def test_new_company_gets_the_accounts(self):
        for code, _name, account_type in ACCOUNTS:
            self.assertEqual(self._account(code).mapped("account_type"), [account_type], code)

    def test_categories_use_their_account(self):
        for xmlid, code in CATEGORY_ACCOUNTS.items():
            category = self.env.ref(f"l10n_fr_association.{xmlid}").with_company(self.company)
            self.assertEqual(category.property_account_income_categ_id, self._account(code), xmlid)

    def _donation_category(self):
        return self.env.ref("l10n_fr_association.product_category_donation").with_company(self.company)

    def test_hook_replaces_the_company_default(self):
        category = self._donation_category()
        field = category._fields["property_account_income_categ_id"]
        category.property_account_income_categ_id = field.get_company_dependent_fallback(category)
        self.chart._add_association_accounts()
        self.assertEqual(category.property_account_income_categ_id, self._account("754100"))

    def test_hook_keeps_a_chosen_account(self):
        category = self._donation_category()
        category.property_account_income_categ_id = self._account("754900")
        self.chart._add_association_accounts()
        self.assertEqual(category.property_account_income_categ_id, self._account("754900"))

    def test_hook_completes_without_duplicating(self):
        self._account("875000").unlink()
        self.chart._add_association_accounts()
        self.chart._add_association_accounts()
        for code, _name, _account_type in ACCOUNTS:
            self.assertEqual(len(self._account(code)), 1, code)
