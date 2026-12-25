# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Recruitment Mail Triage",
    "summary": "Sort applications received by e-mail and acknowledge the real ones",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Human Resources/Recruitment",
    "website": "https://github.com/OCA/hr",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": ["hr_recruitment", "mail_gateway_no_echo"],
    "data": [
        "data/hr_applicant_category_data.xml",
        "data/mail_template_data.xml",
    ],
}
