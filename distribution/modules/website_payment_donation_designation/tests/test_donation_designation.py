# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests import Form, JsonRpcException, new_test_user, tagged
from odoo.tools import mute_logger

from odoo.addons.account_payment.tests.common import AccountPaymentCommon
from odoo.addons.payment.tests.http_common import PaymentHttpCommon


@tagged("post_install", "-at_install")
class TestDonationDesignation(AccountPaymentCommon, PaymentHttpCommon):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env["website"].search([]).company_id = cls.env.company
        plan = cls.env["account.analytic.plan"].create({"name": "Test Projects"})
        cls.second, cls.first, cls.unlisted = cls.env[
            "account.analytic.account"
        ].create(
            [
                {
                    "name": "Second Project",
                    "plan_id": plan.id,
                    "company_id": False,
                    "donation_designation": True,
                    "donation_sequence": 20,
                },
                {
                    "name": "First Project",
                    "plan_id": plan.id,
                    "company_id": False,
                    "donation_designation": True,
                    "donation_sequence": 5,
                },
                {"name": "Internal Only", "plan_id": plan.id, "company_id": False},
            ]
        )

    def _donate(self, **values):
        """A paid donation, followed by what Odoo does once it is confirmed."""
        tx = self._create_transaction("direct", is_donation=True, **values)
        tx.partner_email = "donor@example.com"
        tx._set_done()
        with mute_logger("odoo.addons.mail.models.mail_mail"):
            tx._post_process()
        return tx

    def _counterpart(self, payment):
        return payment._seek_for_lines()[1]

    def test_only_proposed_accounts_in_order(self):
        designations = self.env["account.analytic.account"]._get_donation_designations(
            self.env.company
        )
        self.assertEqual(designations.ids, [self.first.id, self.second.id])

    def test_invoicing_manager_adds_a_designation_without_picking_a_plan(self):
        manager = new_test_user(
            self.env,
            login="designation_manager",
            groups="base.group_user,account.group_account_manager",
        )
        accounts = self.env["account.analytic.account"].with_user(manager)
        form = Form(accounts.with_context(default_donation_designation=True))
        form.name = "Library"
        self.assertTrue(form.save().donation_designation)

    def test_payment_and_entry_carry_the_designation(self):
        tx = self._donate(donation_designation_id=self.first.id)
        payment = tx.payment_id
        self.assertEqual(payment.donation_designation_id, self.first)
        self.assertEqual(
            self._counterpart(payment).analytic_distribution,
            {str(self.first.id): 100},
        )
        entry_line = self._counterpart(payment)
        self.assertEqual(entry_line.move_id.state, "posted")
        self.assertEqual(sum(entry_line.analytic_line_ids.mapped("amount")), tx.amount)
        # What the treasurer reads on the account.
        self.first.invalidate_recordset()
        self.assertEqual(self.first.balance, tx.amount)

    def test_refund_takes_the_money_back_from_the_account(self):
        tx = self._donate(donation_designation_id=self.first.id)
        refund = tx._create_child_transaction(tx.amount, is_refund=True)
        refund._set_done()
        refund._post_process()
        self.assertEqual(refund.payment_id.donation_designation_id, self.first)
        self.first.invalidate_recordset()
        self.assertEqual(self.first.balance, 0)

    def test_donation_to_the_whole_organization_is_untouched(self):
        payment = self._donate().payment_id
        self.assertFalse(payment.donation_designation_id)
        self.assertFalse(self._counterpart(payment).analytic_distribution)

    def test_email_names_the_designation(self):
        tx = self._create_transaction(
            "direct", is_donation=True, donation_designation_id=self.first.id
        )
        body = self.env["ir.qweb"]._render(
            "website_payment.donation_mail_body",
            {"is_internal_notification": False, "tx": tx, "comment": None},
        )
        self.assertIn("First Project", str(body))

    def test_donation_page_offers_and_preselects(self):
        self.authenticate(None, None)
        response = self.url_open(
            f"/donation/pay?donation_designation_id={self.second.id}"
        )
        self.assertEqual(response.status_code, 200)
        page = response.text
        self.assertIn('name="donation_designation_id"', page)
        self.assertIn("First Project", page)
        self.assertNotIn("Internal Only", page)
        self.assertRegex(
            page, rf'<option value="{self.second.id}" selected="selected">'
        )

    def test_donation_button_preselects(self):
        self.authenticate(None, None)
        response = self.url_open(
            "/donation/pay",
            params={
                "donation_options": f'{{"donationDesignation": "{self.first.id}"}}'
            },
        )
        self.assertRegex(
            response.text, rf'<option value="{self.first.id}" selected="selected">'
        )

    def _donation_params(self, **extra):
        values = self._prepare_transaction_values(
            self.payment_method_id, None, "direct"
        )
        values.pop("is_validation")
        values.update(
            partner_id=None,
            tokenization_requested=False,
            partner_details={
                "name": "Donor",
                "email": "donor@example.com",
                "country_id": self.env.ref("base.fr").id,
            },
            donation_comment="",
            donation_recipient_email="team@example.com",
        )
        values.update(extra)
        return values

    def test_route_records_the_choice(self):
        self.authenticate(None, None)
        with mute_logger("odoo.addons.mail.models.mail_mail"):
            processing = self.make_jsonrpc_request(
                "/donation/transaction/0",
                self._donation_params(donation_designation_id=self.second.id),
            )
        tx = self.env["payment.transaction"].search(
            [("reference", "=", processing["reference"])]
        )
        self.assertTrue(tx.is_donation)
        self.assertEqual(tx.donation_designation_id, self.second)

    def test_route_refuses_an_account_that_is_not_proposed(self):
        self.authenticate(None, None)
        with mute_logger("odoo.http"), self.assertRaises(JsonRpcException):
            self.make_jsonrpc_request(
                "/donation/transaction/0",
                self._donation_params(donation_designation_id=self.unlisted.id),
            )
