# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase, tagged

from ..models.account_chart_template import ADDED_PREFIX, CATEGORY_ACCOUNTS


@tagged("post_install", "-at_install")
class TestAssociationChart(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env["res.company"].create(
            {"name": "Test association", "country_id": cls.env.ref("base.fr").id}
        )
        cls.chart = cls.env["account.chart.template"]
        cls.chart.try_loading("fr", company=cls.company, install_demo=False)
        installed = [code for code, _name in cls.env["res.lang"].get_installed()]
        cls.languages = sorted({"en_US", *installed})

    def _data(self):
        return self.chart._get_fr_association_accounts()

    def _account(self, code):
        accounts = self.env["account.account"].with_company(self.company)
        return accounts.search(
            [*accounts._check_company_domain(self.company), ("code", "=", code)]
        )

    def _assert_labels(self, account, values):
        for lang in self.languages:
            expected = values["name@fr"] if lang.startswith("fr") else values["name"]
            self.assertEqual(
                account.with_context(lang=lang).name, expected, f"{account.code} {lang}"
            )

    def test_new_company_gets_the_accounts(self):
        data = self._data()
        self.assertTrue(data)
        for xmlid, values in data.items():
            account = self._account(values["code"])
            self.assertEqual(len(account), 1, values["code"])
            self._assert_labels(account, values)
            if xmlid.startswith(ADDED_PREFIX):
                self.assertEqual(
                    account.account_type, values["account_type"], values["code"]
                )

    def test_categories_use_their_account(self):
        for xmlid, code in CATEGORY_ACCOUNTS.items():
            category = self.env.ref(f"l10n_fr_association.{xmlid}")
            category = category.with_company(self.company)
            self.assertEqual(
                category.property_account_income_categ_id, self._account(code), xmlid
            )

    def _donation_category(self):
        category = self.env.ref("l10n_fr_association.product_category_donation")
        return category.with_company(self.company)

    def test_hook_replaces_the_company_default(self):
        category = self._donation_category()
        field = category._fields["property_account_income_categ_id"]
        category.property_account_income_categ_id = (
            field.get_company_dependent_fallback(category)
        )
        self.chart._add_association_accounts()
        self.assertEqual(
            category.property_account_income_categ_id, self._account("754100")
        )

    def test_hook_keeps_a_chosen_account(self):
        category = self._donation_category()
        category.property_account_income_categ_id = self._account("754900")
        self.chart._add_association_accounts()
        self.assertEqual(
            category.property_account_income_categ_id, self._account("754900")
        )

    def test_hook_completes_an_existing_chart(self):
        self._account("875000").unlink()
        renamed = self._account("106800")
        renamed.update_field_translations(
            "name", dict.fromkeys(self.languages, "Other reserves")
        )
        self.chart._add_association_accounts()
        self.chart._add_association_accounts()
        data = self._data()
        for values in data.values():
            self.assertEqual(len(self._account(values["code"])), 1, values["code"])
        self.env.invalidate_all()
        self._assert_labels(renamed, data["pcg_1068"])
        self._assert_labels(self._account("875000"), data["asso_875000"])
