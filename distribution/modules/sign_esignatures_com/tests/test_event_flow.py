from datetime import datetime
from unittest.mock import patch

from odoo.tests.common import TransactionCase, tagged

from .common import CREATE_PATH, EsignaturesCase


@tagged("post_install", "-at_install")
class TestEventFlow(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def _new(self, total_signers=1):
        return self._envelope(total_signers_expected=total_signers)

    def _send_faked(self, envelope, result=None):
        result = result or {
            "status": "accepted",
            "http_status_code": 201,
            "provider_document_id": "mock-doc-1",
            "document_fingerprint": "deadbeef",
        }
        with patch(CREATE_PATH, return_value=result):
            envelope.action_send()
        return envelope

    def _sent(self, total_signers=1):
        return self._send_faked(self._new(total_signers))

    def _process(self, envelope, event_type, event_id, **kwargs):
        return self.env["sign.esignatures.event"].process_incoming_event(
            envelope, event_type, event_id, **kwargs
        )

    def _last_event(self, envelope):
        return envelope.event_ids.sorted("id")[-1]

    def test_send_success(self):
        envelope = self._sent()
        self.assertEqual(envelope.state, "sent")
        self.assertEqual(envelope.attempt_ids.result, "success")

    def test_send_error(self):
        envelope = self._send_faked(
            self._new(), {"status": "error", "error_message": "boom"}
        )
        self.assertEqual(envelope.state, "error")
        self.assertEqual(envelope.last_error, "boom")

    def test_contract_signed_closes_the_envelope(self):
        envelope = self._sent()
        result = self._process(envelope, "contract-signed", "evt-1")
        self.assertEqual(result["envelope_state"], "signed")
        self.assertEqual(envelope.state, "signed")

    def test_duplicate_event_is_ignored(self):
        envelope = self._sent()
        self._process(envelope, "contract-signed", "evt-1")
        result = self._process(envelope, "contract-signed", "evt-1")
        self.assertTrue(result["duplicate"])
        self.assertEqual(len(envelope.event_ids), 1)

    def test_unknown_event_changes_nothing(self):
        envelope = self._sent()
        self._process(envelope, "whatever-unknown", "evt-2")
        self.assertEqual(envelope.state, "sent")
        self.assertEqual(
            self._last_event(envelope).processing_result, "unmapped_unknown"
        )

    def test_event_on_a_closed_envelope_is_only_logged(self):
        envelope = self._sent()
        self._process(envelope, "contract-signed", "evt-3")
        self._process(envelope, "signer-viewed-the-contract", "evt-4")
        self.assertEqual(
            self._last_event(envelope).processing_result, "logged_only_terminal"
        )
        self.assertEqual(envelope.state, "signed")

    def test_partial_then_full_signature(self):
        envelope = self._sent(total_signers=2)
        self._process(envelope, "signer-signed", "evt-5")
        self.assertEqual(envelope.state, "partially_signed")
        self.assertEqual(envelope.signed_count, 1)
        self._process(envelope, "contract-signed", "evt-6")
        self.assertEqual(envelope.state, "signed")

    def test_signature_arriving_after_the_contract_is_signed(self):
        envelope = self._sent(total_signers=2)
        self._process(envelope, "signer-signed", "evt-first")
        self._process(envelope, "contract-signed", "evt-contract")
        self._process(envelope, "signer-signed", "evt-late")
        self.assertEqual(envelope.state, "signed")
        self.assertEqual(envelope.signed_count, 2)
        self.assertEqual(
            self._last_event(envelope).processing_result, "logged_only_terminal"
        )

    def test_last_viewed_is_the_latest_event_time(self):
        envelope = self._sent()
        for event_id, moment in (("v-2", "10:00:00"), ("v-1", "09:00:00")):
            self._process(
                envelope,
                "signer-viewed-the-contract",
                event_id,
                occurred_at_provider=f"2026-12-23 {moment}",
            )
        self.assertEqual(envelope.last_viewed_at, datetime(2026, 12, 23, 10, 0))

    def test_contract_withdrawn_closes_the_envelope(self):
        envelope = self._sent()
        self._process(envelope, "contract-withdrawn", "evt-withdrawn-1")
        self.assertEqual(envelope.state, "withdrawn")

    def test_delivery_error_alerts_without_transition(self):
        envelope = self._sent()
        self._process(
            envelope,
            "error",
            "evt-error-1",
            raw_payload={"status": "error", "data": {"error_code": "sms-failed"}},
        )
        self.assertEqual(envelope.state, "sent")
        self.assertEqual(envelope.event_ids.processing_result, "applied")
        self.assertIn("sms-failed", envelope.activity_ids.note)

    def test_envelope_is_found_by_token_or_contract(self):
        envelope = self._sent()
        events = self.env["sign.esignatures.event"]
        token = envelope.attempt_ids.correlation_token
        self.assertEqual(events._find_envelope(token), envelope)
        self.assertEqual(
            events._find_envelope(provider_document_id="mock-doc-1"), envelope
        )
        self.assertFalse(events._find_envelope("unknown", "unknown"))
