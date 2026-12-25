# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import base64
import datetime
import io

import openpyxl

from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged("post_install", "-at_install")
class TestXlsxCells(AccountTestInvoicingCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.journal = cls.company_data["default_journal_bank"]

    def _import(self, rows, **mapping_values):
        workbook = openpyxl.Workbook()
        for row in rows:
            workbook.active.append(row)
        content = io.BytesIO()
        workbook.save(content)
        values = {
            "name": "XLSX",
            "float_thousands_sep": "none",
            "float_decimal_sep": "comma",
            "timestamp_format": "%d/%m/%Y",
            "timestamp_column": "Date",
            "amount_type": "simple_value",
            "amount_column": "Amount",
            "description_column": "Label",
        }
        values.update(mapping_values)
        mapping = self.env["account.statement.import.sheet.mapping"].create(values)
        wizard = (
            self.env["account.statement.import"]
            .with_context(journal_id=self.journal.id)
            .create(
                {
                    "statement_file": base64.b64encode(content.getvalue()),
                    "statement_filename": "statement.xlsx",
                    "sheet_mapping_id": mapping.id,
                }
            )
        )
        wizard.import_file_button()
        return self.env["account.bank.statement.line"].search(
            [("journal_id", "=", self.journal.id)], order="date, id"
        )

    def _rows(self):
        return [
            ["Date", "Label", "Amount"],
            [datetime.datetime(2026, 12, 20), "Gift", 1234.5],
            [datetime.datetime(2026, 12, 21), "Fee", -18.9],
            [datetime.datetime(2026, 12, 22), "Round", 40],
        ]

    def test_french_separators_and_default_header(self):
        lines = self._import(self._rows())
        self.assertEqual(lines.mapped("amount"), [1234.5, -18.9, 40.0])
        self.assertEqual(lines.mapped("payment_ref"), ["Gift", "Fee", "Round"])

    def test_dot_separator_and_declared_header_line(self):
        lines = self._import(
            self._rows(), float_decimal_sep="dot", header_lines_skip_count=1
        )
        self.assertEqual(lines.mapped("amount"), [1234.5, -18.9, 40.0])

    def test_debit_credit_columns_with_empty_cells(self):
        lines = self._import(
            [
                ["Date", "Label", "Debit", "Credit"],
                [datetime.datetime(2026, 12, 20), "Gift", None, 30.25],
                [datetime.datetime(2026, 12, 21), None, 125.5, None],
            ],
            amount_type="distinct_credit_debit",
            amount_column=False,
            amount_debit_column="Debit",
            amount_credit_column="Credit",
            amount_inverse_sign=True,
        )
        self.assertEqual(lines.mapped("amount"), [30.25, -125.5])
        self.assertNotIn("None", lines[1].payment_ref or "")
