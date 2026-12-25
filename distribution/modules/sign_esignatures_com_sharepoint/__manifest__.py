# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Electronic Signature: copy to SharePoint",
    "summary": "Copy signed documents to a SharePoint document library",
    "version": "19.0.1.0.1",
    "development_status": "Alpha",
    "category": "Productivity",
    "website": "https://github.com/OCA/sign",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "depends": ["sign_esignatures_com"],
    "data": [
        "views/sign_esignatures_envelope_views.xml",
    ],
}
