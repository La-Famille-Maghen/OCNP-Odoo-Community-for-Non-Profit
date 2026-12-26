# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Subscriptions on Contacts: Sales Access Only",
    "summary": "Let users without sales rights open a contact",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Subscription Management",
    "website": "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "auto_install": True,
    "depends": ["subscription_oca"],
    "data": ["views/res_partner_views.xml"],
}
