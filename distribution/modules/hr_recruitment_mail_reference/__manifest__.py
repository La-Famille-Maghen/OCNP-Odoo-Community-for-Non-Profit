# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Recruitment Mail Reference",
    "summary": "Link applications received by e-mail to the job position they quote",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Human Resources/Recruitment",
    "website": "https://github.com/OCA/hr",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": ["hr_recruitment"],
    "data": [
        "data/hr_applicant_category_data.xml",
        "views/hr_job_views.xml",
    ],
}
