# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Electronic Signature: applications",
    "summary": "Send documents to an applicant for signature",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Human Resources",
    "website": "https://github.com/OCA/sign",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "depends": ["sign_esignatures_com", "hr_recruitment"],
    "data": [
        "views/hr_applicant_views.xml",
    ],
}
