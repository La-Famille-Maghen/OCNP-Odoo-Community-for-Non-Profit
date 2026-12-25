# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Recruitment AI Screening",
    "summary": "Optional AI assessment of résumés, identifiers removed, off by default",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Human Resources/Recruitment",
    "website": "https://github.com/OCA/hr",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": ["hr_recruitment", "mail_gateway_no_echo"],
    "external_dependencies": {"python": ["pdfminer.six", "requests"]},
    "data": ["data/ir_cron.xml"],
}
