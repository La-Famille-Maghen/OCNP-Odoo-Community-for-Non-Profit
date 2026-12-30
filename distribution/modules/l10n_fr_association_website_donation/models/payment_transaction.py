# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models
from odoo.fields import Command
from odoo.tools import email_normalize


class PaymentTransaction(models.Model):
    _inherit = "payment.transaction"

    def _create_payment(self, **extra_create_values):
        """Book the payment of a website donation, or of its refund, as a donation.

        Odoo books it on the receivable account of the visitor, like the settlement of
        an invoice that does not exist.
        """
        donation = self.is_donation or self.source_transaction_id.is_donation
        account = self._get_donation_account() if donation else None
        if not account:
            return super()._create_payment(**extra_create_values)
        extra_create_values.setdefault("partner_id", self._get_donor().id)
        payment = super()._create_payment(**extra_create_values)
        self._book_donation(payment, account)
        return payment

    def _get_donation_account(self):
        """Income account of the donation category, unless it is the company default."""
        category = self.env.ref(
            "l10n_fr_association.product_category_donation", raise_if_not_found=False
        )
        if not category:
            return self.env["account.account"]
        category = category.sudo().with_company(self.company_id)
        field = category._fields["property_account_income_categ_id"]
        account = category.property_account_income_categ_id
        if account == field.get_company_dependent_fallback(category):
            return self.env["account.account"]
        return account

    def _get_donor(self):
        """Contact who gave: a visitor who is not logged in is found by email or added.

        The transaction keeps the public contact, which its confirmation page expects.
        """
        if self.source_transaction_id.payment_id:
            return self.source_transaction_id.payment_id.partner_id
        # A captured amount does not repeat what the donor typed: its source does.
        typed = self.source_transaction_id or self
        users = self.partner_id.sudo().with_context(active_test=False).user_ids
        email = email_normalize(typed.partner_email)
        if not email or not any(user._is_public() for user in users):
            return self.partner_id.commercial_partner_id
        partners = self.env["res.partner"].sudo()
        known = partners.search(
            [
                ("email_normalized", "=", email),
                ("company_id", "in", [False, self.company_id.id]),
            ],
            limit=2,
        )
        if len(known) == 1:
            return known.commercial_partner_id
        return partners.create(
            {
                "name": typed.partner_name or email,
                "email": typed.partner_email,
                "country_id": typed.partner_country_id.id,
                "lang": typed.partner_lang,
            }
        )

    def _book_donation(self, payment, account):
        """Move the payment from the receivable account to the donation account."""
        line = payment.move_id.line_ids.filtered(
            lambda line: line.account_id == payment.destination_account_id
        )
        journals = self.env["account.journal"].sudo()
        journal = journals.search(
            [
                *journals._check_company_domain(self.company_id),
                ("type", "=", "general"),
            ],
            limit=1,
        )
        # Without an entry yet, the income is recorded when the bank line is reconciled.
        if len(line) != 1 or not journal:
            return
        env = self.with_context(lang=self.company_id.partner_id.lang).env
        values = {
            "name": env._("Donation %s", self.reference),
            "partner_id": line.partner_id.id,
            "currency_id": line.currency_id.id,
        }
        # Passed empty, it would replace what the analytic rules put on the income.
        if line.analytic_distribution:
            values["analytic_distribution"] = line.analytic_distribution
        move = (
            self.env["account.move"]
            .sudo()
            .with_company(self.company_id)
            .create(
                {
                    "move_type": "entry",
                    "journal_id": journal.id,
                    "date": payment.date,
                    "ref": values["name"],
                    "line_ids": [
                        Command.create(
                            {
                                **values,
                                "account_id": line.account_id.id,
                                "balance": -line.balance,
                                "amount_currency": -line.amount_currency,
                            }
                        ),
                        Command.create(
                            {
                                **values,
                                "account_id": account.id,
                                "balance": line.balance,
                                "amount_currency": line.amount_currency,
                            }
                        ),
                    ],
                }
            )
        )
        move.action_post()
        counterpart = move.line_ids.filtered(
            lambda new: new.account_id == line.account_id
        )
        (line + counterpart).reconcile()
