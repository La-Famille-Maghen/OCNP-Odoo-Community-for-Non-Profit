# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Fetchmail Certificate Verification",
    "summary": "Verify the TLS certificate of incoming mail servers",
    "version": "19.0.1.0.0",
    "development_status": "Alpha",
    "category": "Discuss",
    "website": "https://github.com/OCA/server-tools",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "depends": ["mail"],
    "data": ["views/fetchmail_server_views.xml"],
}
