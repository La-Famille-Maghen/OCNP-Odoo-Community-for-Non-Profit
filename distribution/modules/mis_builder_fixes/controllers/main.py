# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

import json
from urllib.parse import parse_qs, urlsplit

from odoo.http import content_disposition, request, route

from odoo.addons.report_xlsx.controllers.main import ReportController


class MisReportController(ReportController):
    @route()
    def report_download(self, data, context=None, token=None, readonly=True):
        response = super().report_download(
            data, context=context, token=token, readonly=readonly
        )
        url, report_type = json.loads(data)[:2]
        url = urlsplit(url)
        # No header when the report failed: the error is then left as it is.
        if "/mis_builder." not in url.path or not response.headers.get(
            "Content-Disposition"
        ):
            return response
        # MIS Builder passes the report instance in the context of the address.
        report_context = json.loads(parse_qs(url.query).get("context", ["{}"])[0])
        instance = request.env["mis.report.instance"].browse(
            report_context.get("active_ids", [])[:1]
        )
        if instance:
            extension = "xlsx" if report_type == "xlsx" else "pdf"
            response.headers["Content-Disposition"] = content_disposition(
                f"{instance.name}.{extension}"
            )
        return response
