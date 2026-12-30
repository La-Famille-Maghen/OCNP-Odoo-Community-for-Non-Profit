# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "France - Tax Receipts for Website Donations",
    "version": "19.0.1.0.0",
    "summary": "Yearly tax receipts for the donations made on the website",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "website": "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit",
    "license": "AGPL-3",
    "category": "Accounting/Localizations/Account Charts",
    "development_status": "Alpha",
    "depends": ["l10n_fr_association_website_donation", "donation_base"],
    "data": [
        "report/report_donationtax.xml",
        "views/donation_templates.xml",
        "views/menus.xml",
        "views/payment_transaction_views.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "l10n_fr_association_donation_tax_receipt/static/src/interactions/*",
        ],
    },
}
