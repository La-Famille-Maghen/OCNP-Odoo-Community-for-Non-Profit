# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
{
    "name": "Sign OCA Fixes",
    "summary": "Signer pages on phones, signed document name and French wording",
    "version": "19.0.1.1.0",
    "development_status": "Alpha",
    "category": "Sign",
    "website": "https://github.com/La-Famille-Maghen/OCNP-Odoo-Community-for-Non-Profit",
    "author": "La Famille Maghen, Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "auto_install": True,
    "depends": ["sign_oca"],
    "data": ["views/portal_templates.xml"],
    "assets": {
        "oca_sign.assets_frontend_sign": [
            "sign_oca_fixes/static/src/scss/sign_pages.scss",
        ],
    },
    "post_init_hook": "post_init_hook",
}
