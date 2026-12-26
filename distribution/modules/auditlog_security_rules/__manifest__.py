# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Audit Log Security Rules",
    "summary": "Trace sign-ins and access right changes without recording secrets",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Tools",
    "website": "https://github.com/OCA/server-tools",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": ["auditlog", "auth_totp"],
    "data": [
        "data/auditlog_rule.xml",
    ],
    "post_init_hook": "post_init_hook",
}
