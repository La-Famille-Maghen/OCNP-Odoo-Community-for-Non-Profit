# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "France - MIS report templates for associations",
    "summary": "Income statement and balance sheet of French non-profit organizations",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Accounting/Localizations",
    "website": "https://github.com/OCA/l10n-france",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": ["mis_builder", "l10n_fr_account"],
    "data": [
        "data/mis_report_styles.xml",
        "data/mis_report_income_statement.xml",
        "data/mis_report_balance_sheet.xml",
    ],
}
