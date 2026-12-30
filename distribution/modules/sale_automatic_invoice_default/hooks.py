# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).


def post_init_hook(env):
    """Turn on Odoo's "Automatic Invoice" setting, once.

    The setting stays the user's: an upgrade does not undo unchecking it. The scheduled
    action goes with it, as when the setting is saved on the screen.
    """
    env["ir.config_parameter"].sudo().set_param("sale.automatic_invoice", True)
    cron = env.ref("sale.send_invoice_cron", raise_if_not_found=False)
    if cron:
        cron.active = True
