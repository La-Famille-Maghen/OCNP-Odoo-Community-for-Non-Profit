# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Electronic Signature: opportunities",
    "summary": "Ask the contact of an opportunity to sign",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Sales/CRM",
    "website": "https://github.com/OCA/sign",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "depends": ["sign_esignatures_com", "crm"],
    "data": [
        "views/crm_lead_views.xml",
        "views/sign_esignatures_envelope_views.xml",
    ],
}
