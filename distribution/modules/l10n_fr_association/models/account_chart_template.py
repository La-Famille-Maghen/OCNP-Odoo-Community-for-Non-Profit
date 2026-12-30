# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import api, models

from odoo.addons.account.models.chart_template import template

# Odoo's French charts (mainland and overseas) that receive the accounts.
FRENCH_CHARTS = ("fr", "gf", "gp", "mq", "re", "yt")

# Product category -> income account.
CATEGORY_ACCOUNTS = {
    "product_category_donation": "754100",
    "product_category_membership": "756100",
}

# External ids of the added accounts; the other CSV rows rename an Odoo account.
ADDED_PREFIX = "asso_"


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    @template("fr", "account.account")
    def _get_fr_association_accounts(self):
        # Odoo does not pass the chart code to a function declared for one template.
        return self._parse_csv("fr", "account.account", module="l10n_fr_association")

    def _post_load_data(self, template_code, company, template_data):
        result = super()._post_load_data(template_code, company, template_data)
        if template_code in FRENCH_CHARTS:
            self._set_association_categories(company or self.env.company)
        return result

    @api.model
    def _association_account(self, company, code):
        accounts = self.env["account.account"].sudo().with_company(company)
        return accounts.search(
            [*accounts._check_company_domain(company), ("code", "=", code)], limit=1
        )

    @api.model
    def _association_labels(self, values):
        """Account name for each installed language, French where it applies."""
        codes = {
            "en_US",
            *(code for code, _name in self.env["res.lang"].get_installed()),
        }
        return {
            code: values["name@fr"] if code.startswith("fr") else values["name"]
            for code in codes
        }

    @api.model
    def _set_category_income_account(self, company, xmlid, code):
        """Give the category the account, unless another one was chosen."""
        category = self.env.ref(xmlid, raise_if_not_found=False)
        account = self._association_account(company, code)
        if not (category and account):
            return
        category = category.sudo().with_company(company)
        current = category.property_account_income_categ_id
        # Never empty: Odoo serves the company default. Keep any other account.
        field = category._fields["property_account_income_categ_id"]
        if not current or current == field.get_company_dependent_fallback(category):
            category.property_account_income_categ_id = account

    @api.model
    def _set_association_categories(self, company):
        for xmlid, code in CATEGORY_ACCOUNTS.items():
            self._set_category_income_account(
                company, f"l10n_fr_association.{xmlid}", code
            )

    @api.model
    def _add_association_accounts(self):
        """Complete the companies whose French chart was loaded before this module."""
        companies = self.env["res.company"].search(
            [("chart_template", "in", FRENCH_CHARTS)]
        )
        for company in companies:
            chart = self.sudo().with_company(company)
            missing, renamed = {}, {}
            for xmlid, values in chart._get_fr_association_accounts().items():
                account = self._association_account(company, values["code"])
                if not xmlid.startswith(ADDED_PREFIX):
                    if account:
                        renamed[values["code"]] = values
                elif not account:
                    missing[xmlid] = values
            if missing:
                chart._load_data({"account.account": missing})
            for values in [*missing.values(), *renamed.values()]:
                account = self._association_account(company, values["code"])
                account.update_field_translations(
                    "name", self._association_labels(values)
                )
            chart._set_association_categories(company)
