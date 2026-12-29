# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).


def post_init_hook(env):
    env["res.company"].search([]).write({"sign_oca_send_sign_request_copy": True})
