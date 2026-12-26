# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Audit Log for User Roles",
    "summary": "Record who is given which role, and until when",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Tools",
    "website": "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "auto_install": True,
    "depends": ["auditlog_security_rules", "base_user_role"],
    "data": ["data/auditlog_rule.xml"],
}
