# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo import api, models
from odoo.exceptions import UserError


class DonationTaxReceipt(models.Model):
    _inherit = "donation.tax.receipt"

    @api.model
    def update_tax_receipt_annual_dict(
        self, tax_receipt_annual_dict, start_date, end_date, company
    ):
        """Add what was given on the website during the period, refunds deducted.

        Only the donations whose donor asked for a receipt are counted.
        """
        result = super().update_tax_receipt_annual_dict(
            tax_receipt_annual_dict, start_date, end_date, company
        )
        payments = self.env["account.payment"].search(
            [
                ("company_id", "=", company.id),
                ("date", ">=", start_date),
                ("date", "<=", end_date),
                ("state", "in", ["in_process", "paid"]),
                "|",
                ("payment_transaction_id.donation_receipt_requested", "=", True),
                (
                    "payment_transaction_id.source_transaction_id"
                    ".donation_receipt_requested",
                    "=",
                    True,
                ),
            ]
        )
        for donor, given in payments.grouped(
            lambda payment: payment.partner_id.commercial_partner_id
        ).items():
            amount = sum(given.mapped("amount_company_currency_signed"))
            if (
                donor.tax_receipt_option == "none"
                or company.currency_id.compare_amounts(amount, 0) <= 0
            ):
                continue
            entry = tax_receipt_annual_dict.setdefault(
                donor, {"amount": 0.0, "extra_vals": {}}
            )
            entry["amount"] += amount
        self._check_donor_addresses(tax_receipt_annual_dict)
        return result

    @api.model
    def _check_donor_addresses(self, tax_receipt_annual_dict):
        """A receipt names its donor with a postal address."""
        incomplete = [
            donor.display_name
            for donor in tax_receipt_annual_dict
            if not (donor.street and donor.zip and donor.city)
        ]
        if incomplete:
            raise UserError(
                self.env._(
                    "Complete the postal address of these donors, or set their tax "
                    'receipt option to "None": %s',
                    ", ".join(sorted(incomplete)),
                )
            )
