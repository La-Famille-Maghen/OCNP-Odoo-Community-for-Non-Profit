# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from datetime import date

from odoo import fields
from odoo.exceptions import UserError
from odoo.tests import new_test_user, tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.addons.account_payment.tests.common import AccountPaymentCommon


@tagged("post_install", "-at_install")
class TestWebsiteDonationReceipt(AccountPaymentCommon):
    @classmethod
    @AccountTestInvoicingCommon.setup_country("fr")
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.dummy_provider.company_id
        cls.donor = cls.env["res.partner"].create(
            {
                "name": "Sasha Test",
                "email": "sasha@example.org",
                "street": "1 Test Street",
                "zip": "00000",
                "city": "Testville",
            }
        )
        cls.manager = new_test_user(
            cls.env,
            login="receipt_manager",
            groups="base.group_user,account.group_account_manager",
            company_id=cls.company.id,
        )

    def _give(self, reference, amount, donor=None, **values):
        transaction = self._create_transaction(
            "redirect",
            reference=reference,
            state="done",
            partner_id=(donor or self.donor).id,
            amount=amount,
            **{"is_donation": True, "donation_receipt_requested": True, **values},
        )
        transaction._post_process()
        return transaction

    def _receipts(self):
        year = fields.Date.today().year
        wizard = (
            self.env["tax.receipt.annual.create"]
            .with_user(self.manager)
            .create(
                {
                    "start_date": date(year, 1, 1),
                    "end_date": date(year, 12, 31),
                    "company_id": self.company.id,
                }
            )
        )
        wizard.generate_annual_receipts()
        return self.env["donation.tax.receipt"].search(
            [("company_id", "=", self.company.id)]
        )

    def test_one_receipt_adds_up_the_donations_of_the_year(self):
        self._give("DON-1", 20.0)
        self._give("DON-2", 30.0)
        receipt = self._receipts()
        self.assertEqual(receipt.partner_id, self.donor)
        self.assertEqual(receipt.amount, 50.0)
        self.assertTrue(receipt.number)

    def test_refund_is_deducted(self):
        donation = self._give("DON-1", 20.0)
        self._give("DON-2", 30.0)
        refund = donation._create_child_transaction(20.0, is_refund=True)
        refund._set_done()
        refund._post_process()
        self.assertEqual(self._receipts().amount, 30.0)

    def test_donation_without_a_request_gives_no_receipt(self):
        self._give("DON-1", 20.0, donation_receipt_requested=False)
        with self.assertRaisesRegex(UserError, "No annual tax receipt"):
            self._receipts()

    def test_donor_without_address_is_named(self):
        self.donor.street = False
        self._give("DON-1", 20.0)
        with self.assertRaisesRegex(UserError, "Sasha Test"):
            self._receipts()

    def test_donor_who_wants_no_receipt(self):
        self.donor.tax_receipt_option = "none"
        self._give("DON-1", 20.0)
        with self.assertRaisesRegex(UserError, "No annual tax receipt"):
            self._receipts()
