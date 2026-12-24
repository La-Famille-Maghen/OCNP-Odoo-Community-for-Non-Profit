from odoo import api, models

from odoo.addons.account.models.chart_template import template

# Plans français d'Odoo (métropole et outre-mer) auxquels les comptes s'ajoutent.
FRENCH_CHARTS = ("fr", "gf", "gp", "mq", "re", "yt")

# Catégorie d'articles → compte de produit.
CATEGORY_ACCOUNTS = {
    "product_category_donation": "754100",
    "product_category_membership": "756100",
}

# Identifiants des comptes ajoutés ; les autres lignes du fichier renomment un compte d'Odoo.
ADDED_PREFIX = "asso_"


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    @template("fr", "account.account")
    def _get_fr_association_accounts(self):
        # Odoo n'envoie pas le code du plan à une fonction déclarée pour un gabarit précis.
        return self._parse_csv("fr", "account.account", module="l10n_fr_association")

    def _post_load_data(self, template_code, company, template_data):
        result = super()._post_load_data(template_code, company, template_data)
        if template_code in FRENCH_CHARTS:
            self._set_association_categories(company or self.env.company)
        return result

    @api.model
    def _association_account(self, company, code):
        accounts = self.env["account.account"].sudo().with_company(company)
        return accounts.search([*accounts._check_company_domain(company), ("code", "=", code)], limit=1)

    @api.model
    def _set_association_categories(self, company):
        for xmlid, code in CATEGORY_ACCOUNTS.items():
            category = self.env.ref(f"l10n_fr_association.{xmlid}", raise_if_not_found=False)
            account = self._association_account(company, code)
            if category and account:
                category = category.sudo().with_company(company)
                current = category.property_account_income_categ_id
                # Jamais vide : Odoo sert le compte par défaut de la société. Un autre compte a été choisi.
                field = category._fields["property_account_income_categ_id"]
                if not current or current == field.get_company_dependent_fallback(category):
                    category.property_account_income_categ_id = account

    @api.model
    def _add_association_accounts(self):
        """Sociétés dont le plan français était déjà chargé avant ce module."""
        languages = ["en_US", *(code for code, _name in self.env["res.lang"].get_installed())]
        for company in self.env["res.company"].search([("chart_template", "in", FRENCH_CHARTS)]):
            chart = self.sudo().with_company(company)
            missing, renamed = {}, []
            for xmlid, values in chart._get_fr_association_accounts().items():
                account = self._association_account(company, values["code"])
                if xmlid.startswith(ADDED_PREFIX):
                    if not account:
                        missing[xmlid] = values
                elif account:
                    renamed.append((account, values["name"]))
            if missing:
                chart._load_data({"account.account": missing})
            for account, label in renamed:
                account.update_field_translations("name", dict.fromkeys(languages, label))
            chart._set_association_categories(company)
