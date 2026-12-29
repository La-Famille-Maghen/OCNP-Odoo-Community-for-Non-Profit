# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "User Roles for Associations",
    "summary": "Secretary, volunteer and treasurer roles",
    "version": "19.0.1.2.0",
    "development_status": "Alpha",
    "category": "Tools",
    "website": "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "depends": [
        "account_group_treasurer",
        "base_user_role",
        "document_knowledge",
        "document_page",
        "event",
        "helpdesk_mgmt",
        "mass_mailing",
        "project",
        "sale_management",
        "sign_oca",
    ],
    "data": ["data/res_users_role.xml", "security/ir_rule.xml"],
}
