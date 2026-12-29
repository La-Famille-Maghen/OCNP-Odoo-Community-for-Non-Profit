# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import SUPERUSER_ID, Command, api


def migrate(cr, version):
    """Roles are not updated with the module: give the Secretary the signatures."""
    env = api.Environment(cr, SUPERUSER_ID, {})
    role = env.ref(
        "base_user_role_association.role_secretary", raise_if_not_found=False
    )
    if role:
        group = env.ref("sign_oca.sign_oca_group_admin")
        role.implied_ids = [Command.link(group.id)]
