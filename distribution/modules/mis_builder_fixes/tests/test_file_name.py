# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import json
from urllib.parse import quote

from odoo import http
from odoo.tests.common import HttpCase, tagged


@tagged("post_install", "-at_install")
class TestFileName(HttpCase):
    def test_spreadsheet_is_named_after_the_report(self):
        report = self.env["mis.report"].create({"name": "Model"})
        period = self.env["mis.report.instance"].create(
            {
                "name": "Balance sheet 2026",
                "report_id": report.id,
                "period_ids": [
                    (
                        0,
                        0,
                        {
                            "name": "Year",
                            "manual_date_from": "2026-01-01",
                            "manual_date_to": "2026-12-31",
                            "mode": "fix",
                        },
                    )
                ],
            }
        )
        context = quote(json.dumps({"active_ids": period.ids}))
        options = quote(json.dumps({"dummy": True}))
        url = (
            "/report/xlsx/mis_builder.mis_report_instance_xlsx"
            f"?options={options}&context={context}"
        )
        self.authenticate("admin", "admin")
        response = self.url_open(
            "/report/download",
            data={
                "data": json.dumps([url, "xlsx"]),
                "context": "{}",
                "csrf_token": http.Request.csrf_token(self),
            },
        )
        self.assertIn(
            "Balance%20sheet%202026.xlsx", response.headers["Content-Disposition"]
        )
