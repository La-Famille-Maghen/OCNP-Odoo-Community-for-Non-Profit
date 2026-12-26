# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import re

from odoo import models

# Fields whose value must never be copied into the audit trail, whatever the rule
SECRET_FIELD = re.compile(r"password|passwd|secret|token|api_key|private_key|_pass$")


def _without_secrets(field_names):
    return [name for name in field_names if not SECRET_FIELD.search(name)]


class AuditlogRule(models.Model):
    _inherit = "auditlog.rule"

    def get_auditlog_fields(self, model):
        names = _without_secrets(super().get_auditlog_fields(model))
        if model._name == "res.users":
            # Pictures bloat the log and say nothing about security
            names = [n for n in names if model._fields[n].type != "binary"]
        return names

    # A "fast" rule logs the written values without calling get_auditlog_fields
    def _create_log_line_on_create(
        self, log_vals, fields_list, new_values, fields_to_exclude
    ):
        return super()._create_log_line_on_create(
            log_vals, _without_secrets(fields_list), new_values, fields_to_exclude
        )

    def _create_log_line_on_write(
        self, log_vals, fields_list, old_values, new_values, fields_to_exclude
    ):
        return super()._create_log_line_on_write(
            log_vals,
            _without_secrets(fields_list),
            old_values,
            new_values,
            fields_to_exclude,
        )

    def _create_log_line_on_read(
        self, log_vals, fields_list, read_values, fields_to_exclude
    ):
        return super()._create_log_line_on_read(
            log_vals, _without_secrets(fields_list), read_values, fields_to_exclude
        )
