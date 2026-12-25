from datetime import datetime
from unittest.mock import patch

from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase, new_test_user, tagged

from .common import CLIENT_PATH, MODELS_PATH, EsignaturesCase, fake_response

EVENT_LOGGER = MODELS_PATH + ".sign_esignatures_event"


@tagged("post_install", "-at_install")
class TestEnvelopeLifecycle(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def setUp(self):
        super().setUp()
        self._setup_esignatures_config()

    def _withdraw_response(self):
        return fake_response(200, {"status": "withdrawn"})

    def test_sender_group_can_send_and_withdraw(self):
        user = new_test_user(
            self.env,
            login="esign_sender",
            groups="base.group_user,sign_esignatures_com.group_esignature_sender",
        )
        envelope = self._envelope().with_user(user)
        self._send(envelope)
        self.assertEqual(envelope.state, "sent")
        self.assertEqual(envelope.attempt_ids.created_by_id, user)
        with patch(
            CLIENT_PATH + ".requests.request", return_value=self._withdraw_response()
        ):
            envelope.action_withdraw()
        self.assertEqual(envelope.state, "withdrawn")

    def _sender(self, login="esign_forger"):
        return new_test_user(
            self.env,
            login=login,
            groups="base.group_user,sign_esignatures_com.group_esignature_sender",
        )

    def test_sender_cannot_write_the_progress_of_a_signature(self):
        envelope = self._sent_envelope().with_user(self._sender())
        for values in (
            {"state": "signed"},
            {"signed_count": 2},
            {"signed_document_id": False},
            {"document_fingerprint": "0" * 64},
        ):
            with self.assertRaises(AccessError):
                envelope.write(values)
        self.assertEqual(envelope.state, "sent")

    def test_sender_cannot_create_an_already_signed_envelope(self):
        model = self.env["sign.esignatures.envelope"].with_user(self._sender())
        values = {
            "res_model": "res.partner",
            "res_id": self.partner.id,
            "template_id": self.template.id,
            "signer_name": "Test Volunteer",
            "signer_email": "volunteer@example.org",
        }
        with self.assertRaises(AccessError):
            model.create(dict(values, state="signed"))
        with self.assertRaises(AccessError):
            model.with_context(default_state="signed").create(values)
        self.assertEqual(model.create(values).state, "draft")

    def test_what_was_sent_is_frozen(self):
        user = self._sender()
        draft = self._envelope().with_user(user)
        draft.signer_email = "corrected@example.org"
        sent = self._sent_envelope().with_user(user)
        with self.assertRaises(UserError):
            sent.signer_email = "someone-else@example.org"

    def test_duplicate_of_a_sent_envelope_is_a_draft(self):
        envelope = self._sent_envelope().with_user(self._sender())
        duplicate = envelope.copy()
        self.assertEqual(duplicate.state, "draft")
        self.assertFalse(duplicate.document_fingerprint)
        self.assertFalse(duplicate.sign_page_url)

    def test_users_without_the_group_see_no_envelope(self):
        user = new_test_user(self.env, login="esign_none", groups="base.group_user")
        self._envelope()
        with self.assertRaises(AccessError):
            self.env["sign.esignatures.envelope"].with_user(user).search([])
        # The counter is hidden too, so reading contacts still works.
        partners = self.env["res.partner"].with_user(user)
        self.assertNotIn("esignature_envelope_count", partners.fields_get())
        self.assertTrue(partners.browse(self.partner.id).display_name)

    def test_other_companies_see_neither_envelope_nor_trace(self):
        envelope = self._sent_envelope()
        self.env["sign.esignatures.event"].process_incoming_event(
            envelope, "contract-sent-to-signer", "evt-company"
        )
        company = self.env["res.company"].create({"name": "Other company"})
        user = new_test_user(
            self.env,
            login="esign_other",
            groups="base.group_user,sign_esignatures_com.group_esignature_sender",
            company_id=company.id,
            company_ids=[(6, 0, company.ids)],
        )
        for model in ("envelope", "attempt", "event"):
            records = self.env["sign.esignatures.%s" % model].with_user(user)
            self.assertFalse(records.search([]), model)

    def test_contact_counts_its_envelopes(self):
        self._envelope()
        self._envelope()
        self.assertEqual(self.partner.esignature_envelope_count, 2)

    def test_wizard_opened_from_a_contact_is_prefilled(self):
        self.partner.write(
            {
                "email": "volunteer@example.org",
                "phone": "+44 7700 900000",
                "street": "1 Main Street",
                "zip": "12345",
                "city": "Springfield",
            }
        )
        context = self.partner.action_open_esignature_send_wizard()["context"]
        wizard = (
            self.env["sign.esignatures.send.wizard"]
            .with_context(**context)
            .create({"template_id": self.template.id})
        )
        envelope = self.env["sign.esignatures.envelope"].browse(
            wizard.action_create_draft()["res_id"]
        )
        self.assertEqual(envelope.record_ref, self.partner)
        self.assertEqual(envelope.signer_email, "volunteer@example.org")
        self.assertIn("1 Main Street, ", envelope.signer_address)
        self.assertNotIn("\n", envelope.signer_address)
        self.assertEqual(envelope.association_signer_name, "Company Signatory")
        self.assertEqual(envelope.signature_place, "Springfield")

    def test_sending_without_a_signatory_is_refused(self):
        self.env.company.esignature_signer_id = False
        with self.assertRaisesRegex(UserError, "signatory"):
            self._envelope().action_send()

    def test_only_a_draft_can_be_sent(self):
        envelope = self._sent_envelope()
        with self.assertRaises(UserError):
            envelope.action_send()

    def test_withdraw_calls_the_provider(self):
        envelope = self._sent_envelope()
        with patch(
            CLIENT_PATH + ".requests.request", return_value=self._withdraw_response()
        ) as request:
            envelope.action_withdraw()
        self.assertEqual(
            request.call_args.args,
            ("POST", "https://esignatures.com/api/contracts/contract-1/withdraw"),
        )
        self.assertEqual(envelope.state, "withdrawn")

    def test_refused_withdrawal_keeps_the_state(self):
        envelope = self._sent_envelope()
        with patch(
            CLIENT_PATH + ".requests.request",
            return_value=fake_response(422, {"error": "already signed"}),
        ):
            with self.assertRaises(UserError):
                envelope.action_withdraw()
        self.assertEqual(envelope.state, "sent")

    def test_withdraw_draft_makes_no_call(self):
        envelope = self._envelope()
        with patch(CLIENT_PATH + ".requests.request") as request:
            envelope.action_withdraw()
        request.assert_not_called()
        self.assertEqual(envelope.state, "withdrawn")

    def test_decline_wins_over_earlier_withdrawn_webhook(self):
        envelope = self._sent_envelope()
        events = self.env["sign.esignatures.event"]
        events.process_incoming_event(envelope, "contract-withdrawn", "evt-w")
        events.process_incoming_event(envelope, "signer-declined", "evt-d")
        self.assertEqual(envelope.state, "declined")

    def _event(self, envelope, event_type, event_id, data=None, **kwargs):
        self.env["sign.esignatures.event"].process_incoming_event(
            envelope,
            event_type,
            event_id,
            raw_payload={"status": event_type, "data": data or {}},
            **kwargs,
        )
        return envelope.event_ids.filtered(lambda e: e.external_event_id == event_id)

    def test_provider_datetime_formats_are_stored_in_utc(self):
        envelope = self._sent_envelope()
        values = (
            "2026-12-23T18:45:13.123Z",
            "2026-12-23T19:45:13+01:00",
            "2026-12-23 18:45:13",
        )
        for index, value in enumerate(values):
            event = self._event(
                envelope,
                "contract-sent-to-signer",
                "evt-date-%s" % index,
                occurred_at_provider=value,
            )
            self.assertEqual(
                event.occurred_at_provider, datetime(2026, 12, 23, 18, 45, 13), value
            )

    def test_unreadable_provider_datetime_keeps_the_event(self):
        envelope = self._sent_envelope()
        with self.assertLogs(EVENT_LOGGER, "WARNING"):
            event = self._event(
                envelope,
                "contract-signed",
                "evt-bad-date",
                occurred_at_provider="yesterday",
            )
        self.assertFalse(event.occurred_at_provider)
        self.assertEqual(envelope.state, "signed")

    def test_reminder_is_logged_without_alert(self):
        envelope = self._sent_envelope()
        event = self._event(envelope, "contract-reminder-sent-to-signer", "evt-r")
        self.assertEqual(event.processing_result, "applied")
        self.assertFalse(envelope.activity_ids)

    def test_sms_reply_alerts_the_requester_with_escaped_text(self):
        envelope = self._sent_envelope()
        self._event(
            envelope,
            "sms-incoming",
            "evt-sms",
            data={"sms": {"sms_text": "<a href='https://example.org'>here</a>"}},
        )
        activity = envelope.activity_ids
        self.assertEqual(activity.user_id, envelope.requested_by_id)
        self.assertIn("&lt;a href", activity.note)
        self.assertNotIn("<a ", activity.note)
        self.assertEqual(envelope.state, "sent")

    def test_mobile_update_request_alerts_the_requester(self):
        envelope = self._sent_envelope()
        self._event(
            envelope,
            "signer-mobile-update-request",
            "evt-mobile",
            data={"mobile_new": "+447700900111"},
        )
        self.assertIn("+447700900111", envelope.activity_ids.note)
        self.assertEqual(envelope.state, "sent")

    def _reconcile(self, body, status_code=200):
        with patch(
            CLIENT_PATH + ".requests.request",
            return_value=fake_response(status_code, body),
        ):
            self.env["sign.esignatures.envelope"]._cron_reconcile_open_envelopes()

    def test_reconciliation_applies_a_missed_withdrawal(self):
        envelope = self._sent_envelope()
        self._reconcile({"data": {"contract": {"status": "withdrawn"}}})
        self.assertEqual(envelope.state, "withdrawn")
        self.assertEqual(envelope.event_ids.raw_payload, {"source": "reconciliation"})

    def test_reconciliation_applies_a_missed_signature(self):
        envelope = self._sent_envelope()
        cron = self.env.ref("sign_esignatures_com.ir_cron_archive_signed_documents")
        domain = [("cron_id", "=", cron.id)]
        triggers = self.env["ir.cron.trigger"].search_count(domain)
        self._reconcile({"data": {"contract": {"status": "signed"}}})
        self.assertEqual(envelope.state, "signed")
        self.assertEqual(
            self.env["ir.cron.trigger"].search_count(domain), triggers + 1
        )

    def test_reconciliation_leaves_open_contracts_alone(self):
        envelope = self._sent_envelope()
        self._reconcile({"data": {"contract": {"status": "sent"}}})
        with self.assertLogs(MODELS_PATH + ".sign_esignatures_envelope", "WARNING"):
            self._reconcile({"error": "unavailable"}, status_code=503)
        self.assertEqual(envelope.state, "sent")
        self.assertFalse(envelope.event_ids)

    def _signers(self, **vals):
        post = self._send(self._envelope(**vals))
        return post.call_args.kwargs["json"]["signers"]

    def test_sms_adds_mobile_and_delivery_methods(self):
        signers = self._signers(send_by_sms=True, signer_phone="+44 (0)7700 90.00-00")
        self.assertNotIn("mobile", signers[0])
        self.assertEqual(signers[1]["mobile"], "+447700900000")
        self.assertEqual(
            signers[1]["signature_request_delivery_methods"], ["email", "sms"]
        )

    def test_no_sms_by_default(self):
        signers = self._signers()
        self.assertNotIn("mobile", signers[1])
        self.assertNotIn("signature_request_delivery_methods", signers[1])
        self.assertNotIn("multi_factor_authentications", signers[1])

    def test_sms_code_keeps_the_link_by_email(self):
        signers = self._signers(sms_code=True)
        self.assertEqual(
            signers[1]["multi_factor_authentications"], ["sms_verification_code"]
        )
        self.assertEqual(signers[1]["mobile"], "+447700900000")
        # Without this, the provider would also send the link by SMS.
        self.assertEqual(signers[1]["signature_request_delivery_methods"], ["email"])
        self.assertEqual(signers[1]["signed_document_delivery_method"], "email")
        self.assertNotIn("multi_factor_authentications", signers[0])

    def test_sms_code_keeps_the_requested_sms(self):
        signers = self._signers(sms_code=True, send_by_sms=True)
        self.assertEqual(
            signers[1]["signature_request_delivery_methods"], ["email", "sms"]
        )
        self.assertNotIn("signed_document_delivery_method", signers[1])

    def test_template_can_require_the_sms_code(self):
        self.template.sms_code_required = True
        self.assertTrue(self._envelope().sms_code)
        # Even when unticked by a direct call.
        signers = self._signers(sms_code=False)
        self.assertEqual(
            signers[1]["multi_factor_authentications"], ["sms_verification_code"]
        )

    def test_wizard_follows_the_template(self):
        self.template.sms_code_required = True
        wizard = self.env["sign.esignatures.send.wizard"].create(
            {
                "res_model": "res.partner",
                "res_id": self.partner.id,
                "template_id": self.template.id,
                "signer_name": "Test Employee",
                "signer_email": "employee@example.org",
            }
        )
        self.assertTrue(wizard.sms_code)

    def test_sms_requires_international_number(self):
        for vals in ({"sms_code": True}, {"send_by_sms": True}):
            envelope = self._envelope(signer_phone="07700 900000", **vals)
            self._send(envelope).assert_not_called()
            self.assertEqual(envelope.state, "error")
            self.assertIn("international", envelope.last_error)
