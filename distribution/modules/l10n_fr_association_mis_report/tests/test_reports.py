# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import Command
from odoo.tests.common import TransactionCase, tagged

from odoo.addons.mis_builder.models.accounting_none import AccountingNone

ACCOUNT_TYPES = {
    "asset_cash": ("512000", "512100", "530000"),
    "asset_current": ("370000", "409100", "445660", "491000", "503000"),
    "asset_fixed": ("205000", "218300", "281830"),
    "asset_non_current": ("275000",),
    "asset_prepayments": ("486000",),
    "asset_receivable": ("411000",),
    "equity": ("102000", "103000", "106000", "110000", "120000", "131000", "145000"),
    "equity_unaffected": ("999999",),
    "expense": (
        "607000",
        "615000",
        "631000",
        "641000",
        "658000",
        "661000",
        "666000",
        "671000",
        "681100",
        "681700",
        "682000",
        "686000",
        "687000",
        "689400",
        "695000",
    ),
    "income": (
        "701000",
        "740000",
        "754000",
        "755000",
        "756000",
        "758000",
        "766000",
        "771000",
        "781500",
        "786000",
        "787000",
        "789400",
        "791000",
    ),
    "liability_current": ("445200", "487000", "519000"),
    "liability_non_current": ("151000", "164000", "194000"),
    "liability_payable": ("401000",),
    "off_balance": ("860000", "870000"),
}

# (debit, credit, amount)
ENTRIES = [
    # Income received on the bank account
    *[
        ("512000", code, amount)
        for code, amount in (
            ("756000", 1000),
            ("701000", 200),
            ("740000", 300),
            ("754000", 400),
            ("755000", 50),
            ("781500", 60),
            ("758000", 80),
            ("791000", 5),
            ("766000", 11),
            ("786000", 12),
            ("771000", 13),
            ("787000", 14),
        )
    ],
    # Expenses paid by the bank account
    *[
        (code, "512000", amount)
        for code, amount in (
            ("607000", 100),
            ("615000", 110),
            ("631000", 20),
            ("641000", 150),
            ("658000", 30),
            ("682000", 3),
            ("661000", 21),
            ("666000", 22),
            ("686000", 23),
            ("671000", 24),
            ("687000", 25),
            ("695000", 9),
        )
    ],
    # Resources received
    *[
        ("512000", code, amount)
        for code, amount in (
            ("102000", 5000),
            ("103000", 800),
            ("106000", 600),
            ("110000", 90),
            ("120000", 27),
            ("131000", 700),
            ("145000", 35),
            ("151000", 65),
            ("164000", 2000),
            ("487000", 55),
            ("519000", 90),
        )
    ],
    # Assets bought
    *[
        (code, "512000", amount)
        for code, amount in (
            ("205000", 150),
            ("275000", 75),
            ("370000", 33),
            ("409100", 17),
            ("486000", 44),
            ("503000", 120),
            ("530000", 25),
        )
    ],
    ("218300", "401000", 900),  # asset bought on credit
    ("681100", "281830", 40),  # depreciation
    ("681700", "491000", 16),  # doubtful receivable
    ("411000", "756000", 150),  # fee to be received
    ("445660", "445200", 13),  # reverse charge VAT
    ("615000", "512100", 210),  # overdrawn bank account
    ("689400", "194000", 300),  # restricted funds set aside
    ("194000", "789400", 70),  # restricted funds used
    ("860000", "870000", 500),  # voluntary contributions in kind
]

INCOME_STATEMENT = {
    "cotisations": 1150,
    "ventes": 200,
    "concours_subventions": 300,
    "generosite": 400,
    "contributions_financieres": 50,
    "reprises": 65,
    "fonds_dedies_utilises": 70,
    "autres_produits": 80,
    "produits_exploitation": 2315,
    "achats": 100,
    "services_exterieurs": 320,
    "impots_taxes": 20,
    "personnel": 150,
    "autres_gestion": 30,
    "dotations": 56,
    "reports_fonds_dedies": 300,
    "autres_charges": 3,
    "charges_exploitation": 979,
    "resultat_exploitation": 1336,
    "produits_financiers": 23,
    "charges_financieres": 66,
    "resultat_financier": -43,
    "produits_exceptionnels": 27,
    "charges_exceptionnelles": 49,
    "resultat_exceptionnel": -22,
    "impots_benefices": 9,
    "produits": 2365,
    "charges": 1103,
    "resultat": 1262,
    "contributions_volontaires": 500,
    "charges_contributions": 500,
}

BALANCE_SHEET = {
    "immo_incorporelles": 150,
    "immo_corporelles": 860,
    "immo_financieres": 75,
    "autres_immobilisations": 0,
    "actif_immobilise": 1085,
    "stocks": 33,
    "creances": 164,
    "vmp": 120,
    "disponibilites": 11630,
    "charges_constatees_avance": 44,
    "actif_circulant": 11991,
    "actif": 13076,
    "fonds_sans_reprise": 5000,
    "fonds_avec_reprise": 800,
    "reserves": 600,
    "autres_fonds": 0,
    "report_a_nouveau": 90,
    "resultats_a_affecter": 1026,
    "excedent_exercice": 1262,
    "subventions_investissement": 700,
    "provisions_reglementees": 35,
    "fonds_propres": 9513,
    "fonds_reportes_dedies": 230,
    "provisions": 65,
    "emprunts": 2000,
    "concours_bancaires": 300,
    "dettes_exploitation": 913,
    "produits_constates_avance": 55,
    "dettes": 3268,
    "passif": 13076,
    "ecart": 0,
}


@tagged("post_install", "-at_install")
class TestAssociationReports(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        company = cls.env["res.company"].create(
            {"name": "Reporting test", "currency_id": cls.env.ref("base.EUR").id}
        )
        cls.env = cls.env(
            context=dict(cls.env.context, allowed_company_ids=company.ids)
        )
        cls.company = cls.env["res.company"].browse(company.id)
        cls.accounts = {
            code: cls.env["account.account"].create(
                {"code": code, "name": code, "account_type": account_type}
            )
            for account_type, codes in ACCOUNT_TYPES.items()
            for code in codes
        }
        cls.journal = cls.env["account.journal"].create(
            {"name": "Reporting", "code": "RPT", "type": "general"}
        )
        # Result of the previous year, not allocated by any entry
        cls._post("512000", "756000", 999, "2025-03-01")
        for debit, credit, amount in ENTRIES:
            cls._post(debit, credit, amount, "2026-06-30")

    @classmethod
    def _post(cls, debit, credit, amount, date):
        cls.env["account.move"].create(
            {
                "journal_id": cls.journal.id,
                "date": date,
                "line_ids": [
                    Command.create(
                        {"account_id": cls.accounts[debit].id, "debit": amount}
                    ),
                    Command.create(
                        {"account_id": cls.accounts[credit].id, "credit": amount}
                    ),
                ],
            }
        ).action_post()

    def _evaluate(self, xmlid):
        report = self.env.ref("l10n_fr_association_mis_report." + xmlid)
        aep = report._prepare_aep(self.company)
        values = report.evaluate(aep, "2026-01-01", "2026-12-31")
        return {
            kpi.name: 0.0
            if values[kpi.name] is AccountingNone
            else round(values[kpi.name], 2)
            for kpi in report.kpi_ids
        }

    def test_income_statement(self):
        values = self._evaluate("mis_report_income_statement")
        self.assertEqual(values, INCOME_STATEMENT)

    def test_balance_sheet_balances_and_agrees_with_income_statement(self):
        values = self._evaluate("mis_report_balance_sheet")
        self.assertEqual(values, BALANCE_SHEET)
        income = self._evaluate("mis_report_income_statement")
        self.assertEqual(values["excedent_exercice"], income["resultat"])
