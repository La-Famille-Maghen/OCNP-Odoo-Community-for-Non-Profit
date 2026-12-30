# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Online Donation Designation",
    "summary": "Let donors choose what their online donation is for",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Website/Website",
    "website": "https://github.com/OCA/donation",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "depends": ["website_payment", "analytic"],
    "data": [
        "security/ir.model.access.csv",
        "views/account_analytic_account_views.xml",
        "views/account_payment_views.xml",
        "views/payment_transaction_views.xml",
        "views/donation_templates.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "website_payment_donation_designation/static/src/interactions/*",
        ],
    },
}
