# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from decimal import Decimal

from odoo import api, models


class AccountStatementImportSheetParser(models.TransientModel):
    _inherit = "account.statement.import.sheet.parser"

    @api.model
    def _get_xlsx_row_values(self, mapping, xlsx, rows, label_line):
        """Write numbers with the mapping decimal separator and skip the header line.

        The parent turns every cell into text with Python notation: ``1234.5`` then
        reads as 12345 with a comma separator, and an empty cell reads as "None".
        """
        # With no line declared before the data, the first row holds the titles.
        if not mapping.no_header and not mapping.header_lines_skip_count:
            rows = rows[1:]
        parsed_rows = super()._get_xlsx_row_values(mapping, xlsx, rows, label_line)
        _thousands, decimal = mapping._get_float_separators()
        for values, row in zip(parsed_rows, rows, strict=True):
            columns = range(mapping.offset_column + 1, xlsx.max_column + 1)
            for position, column in enumerate(columns):
                value = xlsx.cell(row=row, column=column).value
                if value is None:
                    values[position] = ""
                elif isinstance(value, float) and decimal:
                    # "f" format: never an exponent, which would be read as digits.
                    values[position] = format(Decimal(repr(value)), "f").replace(
                        ".", decimal
                    )
        return parsed_rows
