# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Electronic Signature with eSignatures.com",
    "summary": "Send documents for signature through eSignatures.com and follow them",
    "version": "19.0.1.1.2",
    "development_status": "Alpha",
    "category": "Productivity",
    "website": "https://github.com/OCA/sign",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": ["mail"],
    "data": [
        "security/security.xml",
        "security/ir.model.access.csv",
        "data/ir_sequence.xml",
        "data/ir_cron.xml",
        "views/sign_esignatures_envelope_views.xml",
        "views/sign_esignatures_template_views.xml",
        "views/sign_esignatures_send_wizard_views.xml",
        "views/res_partner_views.xml",
        "views/res_company_views.xml",
        "views/menus.xml",
    ],
}
