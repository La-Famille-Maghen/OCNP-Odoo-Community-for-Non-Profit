# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Recruitment from Helpdesk Tickets",
    "summary": "Forward to recruitment the applications sent to the helpdesk",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Human Resources/Recruitment",
    "website": "https://github.com/OCA/helpdesk",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "helpdesk_mgmt",
        "hr_recruitment_mail_reference",
        "hr_recruitment_mail_triage",
    ],
    "data": [
        "data/hr_applicant_category_data.xml",
        "views/helpdesk_ticket_team_views.xml",
    ],
}
