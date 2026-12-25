import hashlib
import hmac
import json
from unittest.mock import patch

from odoo.tests.common import HttpCase, tagged

from odoo.addons.sign_esignatures_com.models.config import esignatures_config

from .common import CREATE_PATH, EsignaturesCase

API_TOKEN = "test-api-token"
URL = "/esignatures/webhook"


@tagged("post_install", "-at_install")
class TestWebhook(EsignaturesCase, HttpCase):
    """eSignatures.com calling Odoo."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def setUp(self):
        super().setUp()
        self._setup_esignatures_config(api_token=API_TOKEN)
        self.envelope = self._envelope(signer_email="webhook@example.org")
        with patch(
            CREATE_PATH,
            return_value={
                "status": "accepted",
                "http_status_code": 201,
                "provider_document_id": "doc-direct",
                "document_fingerprint": "cafe",
            },
        ):
            self.envelope.action_send()

    def _post(self, payload, signature=None):
        body = payload if isinstance(payload, str) else json.dumps(payload)
        if signature is None:
            signature = hmac.new(
                API_TOKEN.encode(), body.encode(), hashlib.sha256
            ).hexdigest()
        return self.url_open(
            URL,
            data=body,
            headers={
                "Content-Type": "application/json",
                "X-Signature-SHA256": signature,
            },
        )

    def _payload(self, status="contract-signed", contract_id="doc-direct"):
        return {
            "status": status,
            "data": {
                "contract": {"id": contract_id},
                "signer": {"id": "signer-1", "email": "webhook@example.org"},
            },
        }

    def _events(self):
        return self.env["sign.esignatures.event"].search(
            [("envelope_id", "=", self.envelope.id)]
        )

    def test_signed_event_applies_the_transition(self):
        response = self._post(self._payload())
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["envelope_state"], "signed")
        self.assertEqual(self.envelope.state, "signed")
        event = self._events()
        self.assertEqual(event.signer_email, "webhook@example.org")
        self.assertTrue(event.occurred_at_provider)

    def test_event_id_is_built_from_the_content(self):
        # sha256("contract|status|signer"): an event received twice, directly or
        # through a relay using the same rule, is processed once.
        self._post(self._payload())
        expected = hashlib.sha256(b"doc-direct|contract-signed|signer-1").hexdigest()
        self.assertEqual(self._events().external_event_id, expected)

    def test_event_id_falls_back_on_the_email(self):
        payload = self._payload()
        del payload["data"]["signer"]["id"]
        self._post(payload)
        expected = hashlib.sha256(
            b"doc-direct|contract-signed|webhook@example.org"
        ).hexdigest()
        self.assertEqual(self._events().external_event_id, expected)

    def test_signers_sharing_an_address_are_told_apart(self):
        payload = self._payload("signer-viewed-the-contract")
        for signer_id in ("signer-1", "signer-2"):
            payload["data"]["signer"]["id"] = signer_id
            self.assertFalse(self._post(payload).json()["duplicate"], signer_id)
        self.assertEqual(len(self._events()), 2)

    def test_replay_is_ignored(self):
        self._post(self._payload("signer-viewed-the-contract"))
        response = self._post(self._payload("signer-viewed-the-contract"))
        self.assertTrue(response.json()["duplicate"])
        self.assertEqual(len(self._events()), 1)

    def test_delivery_errors_are_told_apart_by_their_code(self):
        for code in ("e1", "e2"):
            response = self._post(
                {
                    "status": "error",
                    "data": {"contract_id": "doc-direct", "error_code": code},
                }
            )
            self.assertFalse(response.json()["duplicate"])
        self.assertEqual(len(self._events()), 2)

    def test_wrong_or_missing_signature_is_rejected(self):
        for signature in ("", "0" * 64, "é"):
            response = self._post(self._payload(), signature=signature)
            self.assertEqual(response.status_code, 401, signature)
        self.assertEqual(self.envelope.state, "sent")

    def test_without_api_token_nothing_is_accepted(self):
        esignatures_config.pop("api_token")
        self.assertEqual(self._post(self._payload()).status_code, 503)

    def test_unknown_contract(self):
        response = self._post(self._payload(contract_id="elsewhere"))
        self.assertEqual(response.status_code, 404)

    def test_unusable_body(self):
        for body in ("not json", "[]", '{"data": []}', '{"status": "error"}'):
            self.assertEqual(self._post(body).status_code, 400, body)
