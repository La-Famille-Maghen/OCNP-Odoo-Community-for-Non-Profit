# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests import JsonRpcException, tagged
from odoo.tools import mute_logger

from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.addons.account_payment.tests.common import AccountPaymentCommon
from odoo.addons.payment.tests.http_common import PaymentHttpCommon

ADDRESS = {"street": "1 Test Street", "zip": "00000", "city": "Testville"}


@tagged("post_install", "-at_install")
class TestDonationReceiptForm(AccountPaymentCommon, PaymentHttpCommon):
    @classmethod
    @AccountTestInvoicingCommon.setup_country("fr")
    def setUpClass(cls):
        super().setUpClass()
        cls.env["website"].search([]).company_id = cls.dummy_provider.company_id

    def _donate(self, email="sasha@example.org", **extra):
        values = self._prepare_transaction_values(
            self.payment_method_id, None, "direct"
        )
        values.pop("is_validation")
        values.update(
            partner_id=None,
            tokenization_requested=False,
            partner_details={
                "name": "Sasha Test",
                "email": email,
                "country_id": self.env.ref("base.fr").id,
            },
            donation_comment="",
            donation_recipient_email="team@example.com",
            **extra,
        )
        self.authenticate(None, None)
        with mute_logger("odoo.addons.mail.models.mail_mail"):
            processing = self.make_jsonrpc_request("/donation/transaction/0", values)
        transaction = self.env["payment.transaction"].search(
            [("reference", "=", processing["reference"])]
        )
        transaction._set_done()
        with mute_logger("odoo.addons.mail.models.mail_mail"):
            transaction._post_process()
        return transaction

    def test_page_offers_a_receipt(self):
        self.authenticate(None, None)
        page = self.url_open("/donation/pay").text
        self.assertIn('name="donation_receipt"', page)
        self.assertIn('name="donation_street"', page)

    def test_typed_address_goes_to_the_new_donor(self):
        transaction = self._donate(donation_receipt_address=ADDRESS)
        self.assertTrue(transaction.donation_receipt_requested)
        donor = transaction.payment_id.partner_id
        self.assertEqual((donor.street, donor.zip, donor.city), tuple(ADDRESS.values()))

    def test_known_address_is_not_rewritten(self):
        known = self.env["res.partner"].create(
            {"name": "Sasha Test", "email": "known@example.org", "city": "Elsewhere"}
        )
        transaction = self._donate(
            email="known@example.org", donation_receipt_address=ADDRESS
        )
        self.assertEqual(transaction.payment_id.partner_id, known)
        self.assertEqual((known.street, known.city), (False, "Elsewhere"))

    def test_no_request_no_address(self):
        transaction = self._donate()
        self.assertFalse(transaction.donation_receipt_requested)
        self.assertFalse(transaction.payment_id.partner_id.street)

    def test_incomplete_address_is_refused(self):
        with mute_logger("odoo.http"), self.assertRaises(JsonRpcException):
            self._donate(donation_receipt_address=dict(ADDRESS, city=" "))
