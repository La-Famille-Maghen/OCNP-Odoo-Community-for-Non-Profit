# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import models


class BaseAutomation(models.Model):
    _inherit = "base.automation"

    def _register_hook(self):
        # Changing an automation rule runs only the hooks of this model: Audit Log
        # has to be asked. It goes first, to stay below the automation patches.
        self.env["auditlog.rule"].sudo()._register_hook()
        return super()._register_hook()

    def _unregister_hook(self):
        res = super()._unregister_hook()
        # super() removes create, write and unlink from every model, the patches
        # of Audit Log included. The marks saying they are in place stay, and
        # Audit Log would never patch these methods again.
        for model_class in self.env.registry.values():
            for method in ("create", "write", "unlink"):
                mark = f"auditlog_ruled_{method}"
                if mark in vars(model_class):
                    delattr(model_class, mark)
        return res
