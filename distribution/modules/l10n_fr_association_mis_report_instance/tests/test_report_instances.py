# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from datetime import date

from odoo import fields
from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestReportInstances(TransactionCase):
    def test_reports_are_ready_and_follow_the_calendar(self):
        year = fields.Date.context_today(self.env.user).year
        for name in ("balance_sheet", "income_statement"):
            instance = self.env.ref(
                f"l10n_fr_association_mis_report_instance.mis_report_instance_{name}"
            )
            template = f"l10n_fr_association_mis_report.mis_report_{name}"
            self.assertEqual(instance.report_id, self.env.ref(template))
            current, previous = instance.period_ids.sorted("sequence")
            self.assertEqual(
                (current.date_from, current.date_to),
                (date(year, 1, 1), date(year, 12, 31)),
            )
            self.assertEqual(
                (previous.date_from, previous.date_to),
                (date(year - 1, 1, 1), date(year - 1, 12, 31)),
            )
            self.assertTrue(instance.compute()["body"])
