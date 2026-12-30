# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.addons.account_payment.tests.common import AccountPaymentCommon


@tagged("post_install", "-at_install")
class TestWebsiteDonation(AccountPaymentCommon):
    @classmethod
    @AccountTestInvoicingCommon.setup_country("fr")
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.dummy_provider.company_id
        cls.visitor = cls.env.ref("base.public_partner")
        category = cls.env.ref("l10n_fr_association.product_category_donation")
        cls.category = category.with_company(cls.company)
        cls.donation_account = cls.category.property_account_income_categ_id

    def _give(self, reference, partner=None, email="Sasha@Example.org", **values):
        transaction = self._create_transaction(
            "redirect",
            reference=reference,
            state="done",
            partner_id=(partner or self.visitor).id,
            **{"is_donation": True, **values},
        )
        transaction.write(
            {
                "partner_name": "Sasha Test",
                "partner_email": email,
                "partner_country_id": self.env.ref("base.fr").id,
            }
        )
        transaction._post_process()
        return transaction

    def _booked(self, transaction, account):
        """Credit of the account in the entry that books this donation."""
        lines = self.env["account.move.line"].search(
            [("name", "like", transaction.reference), ("account_id", "=", account.id)]
        )
        return -sum(lines.mapped("balance"))

    def _receivable(self, transaction):
        payment = transaction.payment_id
        return payment.move_id.line_ids.filtered(
            lambda line: line.account_id == payment.destination_account_id
        )

    def _new_project(self):
        plan = self.env["account.analytic.plan"].sudo().create({"name": "Projects"})
        return (
            self.env["account.analytic.account"]
            .sudo()
            .create({"name": "Garden", "plan_id": plan.id})
        )

    def _set_distribution(self, account_prefix):
        """Analytic rule that puts the lines of these accounts on a project."""
        distribution = {str(self._new_project().id): 100.0}
        self.env["account.analytic.distribution.model"].sudo().create(
            {
                "account_prefix": account_prefix,
                "analytic_distribution": distribution,
                "company_id": self.company.id,
            }
        )
        return distribution

    def _income_line(self, transaction):
        return self.env["account.move.line"].search(
            [
                ("name", "like", transaction.reference),
                ("account_id", "=", self.donation_account.id),
            ]
        )

    def test_visitor_donation_is_booked_in_the_donor_name(self):
        self.assertEqual(self.donation_account.code, "754100")
        transaction = self._give("DON-1")
        donor = transaction.payment_id.partner_id
        self.assertEqual(donor.name, "Sasha Test")
        self.assertEqual(donor.email_normalized, "sasha@example.org")
        self.assertEqual(transaction.partner_id, self.visitor)
        self.assertEqual(
            self._booked(transaction, self.donation_account), transaction.amount
        )
        self.assertTrue(self._receivable(transaction).reconciled)

    def test_second_donation_reuses_the_contact(self):
        first = self._give("DON-1")
        second = self._give("DON-2", email="sasha@example.org")
        self.assertEqual(second.payment_id.partner_id, first.payment_id.partner_id)

    def test_logged_in_donor_keeps_the_contact(self):
        transaction = self._give("DON-1", partner=self.partner)
        self.assertEqual(
            transaction.payment_id.partner_id, self.partner.commercial_partner_id
        )
        self.assertEqual(
            self._booked(transaction, self.donation_account), transaction.amount
        )

    def test_captured_donation_is_booked_in_the_donor_name(self):
        source = self._create_transaction(
            "redirect",
            reference="DON-1",
            state="pending",
            partner_id=self.visitor.id,
            is_donation=True,
        )
        source.write({"partner_name": "Sasha Test", "partner_email": "s@example.org"})
        capture = self._create_transaction(
            "redirect",
            reference="DON-1-C",
            state="done",
            partner_id=self.visitor.id,
            source_transaction_id=source.id,
        )
        capture._post_process()
        self.assertEqual(capture.payment_id.partner_id.email, "s@example.org")
        self.assertEqual(self._booked(capture, self.donation_account), capture.amount)

    def test_refund_takes_the_donation_back(self):
        donation = self._give("DON-1")
        refund = self._create_transaction(
            "redirect",
            reference="DON-1-R",
            state="done",
            partner_id=self.visitor.id,
            amount=-donation.amount,
            operation="refund",
            source_transaction_id=donation.id,
        )
        refund._post_process()
        self.assertEqual(refund.payment_id.partner_id, donation.payment_id.partner_id)
        self.assertEqual(self._booked(refund, self.donation_account), -donation.amount)

    def test_other_payments_are_left_alone(self):
        transaction = self._give("PAY-1", is_donation=False)
        self.assertEqual(transaction.payment_id.partner_id, self.visitor)
        self.assertFalse(self._booked(transaction, self.donation_account))
        self.assertFalse(self._receivable(transaction).reconciled)

    def test_category_without_its_own_account_changes_nothing(self):
        field = self.category._fields["property_account_income_categ_id"]
        self.category.property_account_income_categ_id = (
            field.get_company_dependent_fallback(self.category)
        )
        transaction = self._give("DON-1")
        self.assertEqual(transaction.payment_id.partner_id, self.visitor)
        self.assertFalse(self._receivable(transaction).reconciled)

    def test_analytic_distribution_of_the_payment_follows_the_donation(self):
        receivable = self.partner.with_company(
            self.company
        ).property_account_receivable_id
        distribution = self._set_distribution(receivable.code)
        transaction = self._give("DON-1", partner=self.partner)
        income = self._income_line(transaction)
        self.assertEqual(income.analytic_distribution, distribution)
        # The receivable lines cancel out: the project receives the donation once.
        lines = transaction.payment_id.move_id.line_ids | income.move_id.line_ids
        analytic_lines = self.env["account.analytic.line"].search(
            [("move_line_id", "in", lines.ids)]
        )
        self.assertEqual(sum(analytic_lines.mapped("amount")), transaction.amount)

    def test_analytic_rule_of_the_donation_account_still_applies(self):
        distribution = self._set_distribution(self.donation_account.code)
        transaction = self._give("DON-1", partner=self.partner)
        self.assertEqual(
            self._income_line(transaction).analytic_distribution, distribution
        )

    def test_designation_chosen_by_the_donor_reaches_the_income(self):
        """With website_payment_donation_designation installed beside this module."""
        if "donation_designation_id" not in self.env["payment.transaction"]._fields:
            self.skipTest("website_payment_donation_designation is not installed")
        project = self._new_project()
        transaction = self._give("DON-1", donation_designation_id=project.id)
        self.assertEqual(
            self._income_line(transaction).analytic_distribution,
            {str(project.id): 100},
        )
        project.invalidate_recordset()
        self.assertEqual(project.balance, transaction.amount)
        refund = transaction._create_child_transaction(
            transaction.amount, is_refund=True
        )
        refund._set_done()
        refund._post_process()
        project.invalidate_recordset()
        self.assertEqual(project.balance, 0)
