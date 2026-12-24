from odoo import api, models

from odoo.addons.account.models.chart_template import template

# Plans français d'Odoo (métropole et outre-mer) auxquels les comptes s'ajoutent.
FRENCH_CHARTS = ("fr", "gf", "gp", "mq", "re", "yt")

# Comptes propres au secteur non lucratif (règlement ANC n° 2018-06, article 320-2).
# Les comptes liés aux legs, aux titres associatifs et aux parrainages ne sont pas repris.
ACCOUNTS = (
    ("102400", "Autres fonds propres sans droit de reprise", "equity"),
    ("103400", "Autres fonds propres avec droit de reprise", "equity"),
    ("194000", "Fonds dédiés sur subventions d'exploitation", "liability_non_current"),
    ("195000", "Fonds dédiés sur contributions financières d'autres organismes", "liability_non_current"),
    ("196000", "Fonds dédiés sur ressources liées à la générosité du public", "liability_non_current"),
    ("653100", "Autres charges sur legs ou donations", "expense"),
    ("657100", "Aides financières octroyées", "expense"),
    ("657200", "Quotes-parts de générosité reversée", "expense"),
    ("657300", "Apports ou affectations en numéraire", "expense"),
    ("689100", "Reports en fonds reportés", "expense"),
    ("689400", "Reports en fonds dédiés sur subventions d'exploitation", "expense"),
    ("689500", "Reports en fonds dédiés sur contributions financières d'autres organismes", "expense"),
    ("689600", "Reports en fonds dédiés sur ressources liées à la générosité du public", "expense"),
    ("754100", "Dons manuels", "income"),
    ("754120", "Abandons de frais par les bénévoles", "income"),
    ("754200", "Mécénat", "income"),
    ("754300", "Legs, donations et assurances-vie", "income"),
    ("754900", "Autres ressources liées à la générosité du public", "income"),
    ("755200", "Contributions financières d'autres organismes", "income"),
    ("755300", "Quotes-parts de générosité reçues", "income"),
    ("756100", "Cotisations sans contrepartie", "income"),
    ("756200", "Cotisations avec contrepartie", "income"),
    ("789100", "Utilisations de fonds reportés", "income"),
    ("789400", "Utilisations des fonds dédiés sur subventions d'exploitation", "income"),
    ("789500", "Utilisations des fonds dédiés sur contributions financières d'autres organismes", "income"),
    ("789600", "Utilisations des fonds dédiés sur ressources liées à la générosité du public", "income"),
    ("860000", "Secours en nature", "expense_other"),
    ("861000", "Mises à disposition gratuite de biens", "expense_other"),
    ("862000", "Prestations en nature reçues", "expense_other"),
    ("864000", "Personnel bénévole", "expense_other"),
    ("870000", "Dons en nature", "income_other"),
    ("871000", "Prestations en nature données", "income_other"),
    ("875000", "Bénévolat", "income_other"),
)

# Catégorie d'articles → compte de produit.
CATEGORY_ACCOUNTS = {
    "product_category_donation": "754100",
    "product_category_membership": "756100",
}


class AccountChartTemplate(models.AbstractModel):
    _inherit = "account.chart.template"

    @template("fr", "account.account")
    def _get_fr_association_accounts(self):
        return {
            f"asso_{code}": {"code": code, "name": name, "account_type": account_type}
            for code, name, account_type in ACCOUNTS
        }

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
        for company in self.env["res.company"].search([("chart_template", "in", FRENCH_CHARTS)]):
            chart = self.sudo().with_company(company)
            missing = {
                xmlid: values
                for xmlid, values in chart._get_fr_association_accounts().items()
                if not self._association_account(company, values["code"])
            }
            if missing:
                chart._load_data({"account.account": missing})
            chart._set_association_categories(company)
