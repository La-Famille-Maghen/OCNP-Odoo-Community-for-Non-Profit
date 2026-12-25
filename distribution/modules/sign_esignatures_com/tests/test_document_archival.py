import base64
from contextlib import contextmanager
from unittest.mock import MagicMock, patch

from odoo.exceptions import UserError
from odoo.tests.common import TransactionCase, tagged

from .common import CLIENT_PATH, CREATE_PATH, EsignaturesCase, fake_response

GET_PATH = CLIENT_PATH + ".requests.get"
REQUEST_PATH = CLIENT_PATH + ".requests.request"
ARCHIVE_CRON = "sign_esignatures_com.ir_cron_archive_signed_documents"
FAKE_PDF_BYTES = b"%PDF-1.4 fake content for tests"


@contextmanager
def provider_up():
    """The API gives the contract with its PDF link, then the PDF downloads."""
    url = "https://files.example.com/contracts/xyz.pdf"
    contract = fake_response(200, {"data": {"contract": {"contract_pdf_url": url}}})
    pdf = MagicMock(status_code=200, content=FAKE_PDF_BYTES)
    with patch(REQUEST_PATH, return_value=contract) as request:
        with patch(GET_PATH, return_value=pdf) as get:
            yield request, get


@contextmanager
def provider_down():
    with patch(REQUEST_PATH, return_value=fake_response(500, "down")) as request:
        with patch(GET_PATH) as get:
            yield request, get


@tagged("post_install", "-at_install")
class TestDocumentArchival(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def setUp(self):
        super().setUp()
        self._setup_esignatures_config()

    def _run_archive_cron(self, provider):
        with (
            provider() as mocks,
            patch.object(
                type(self.env["ir.cron"]), "_commit_progress", return_value=float("inf")
            ),
        ):
            self.env["sign.esignatures.envelope"]._cron_archive_signed_documents()
        return mocks

    def _signed_envelope(self, contract_id="contract-archive-1"):
        envelope = self._envelope(state="signed")
        self.env["sign.esignatures.attempt"].create(
            {
                "envelope_id": envelope.id,
                "correlation_token": "corr-archive",
                "created_by_id": self.env.user.id,
                "provider_document_id": contract_id,
                "result": "success",
            }
        )
        return envelope

    def _activities(self, envelope):
        return self.env["mail.activity"].search(
            [("res_model", "=", envelope._name), ("res_id", "=", envelope.id)]
        )

    def test_cron_retries_a_failed_archive_with_a_single_activity(self):
        envelope = self._signed_envelope()
        self._run_archive_cron(provider_down)
        self._run_archive_cron(provider_down)
        self.assertEqual(envelope.archive_attempts, 2)
        self.assertEqual(len(self._activities(envelope)), 1)

        self._run_archive_cron(provider_up)
        self.assertTrue(envelope.signed_document_id)
        self.assertFalse(envelope.archive_error)

    def test_cron_gives_up_after_the_last_attempt(self):
        envelope = self._signed_envelope()
        envelope.archive_attempts = 24
        request, get = self._run_archive_cron(provider_up)
        request.assert_not_called()
        get.assert_not_called()
        self.assertFalse(envelope.signed_document_id)

    def test_fetch_signed_document(self):
        client = self.env["sign.esignatures.client"]
        with provider_up():
            result = client.fetch_signed_document("contract-archive-1")
        self.assertEqual(result["status"], "accepted")
        self.assertEqual(result["pdf_bytes"], FAKE_PDF_BYTES)

    def test_fetch_signed_document_without_pdf_yet(self):
        client = self.env["sign.esignatures.client"]
        response = fake_response(200, {"data": {"contract": {}}})
        with patch(REQUEST_PATH, return_value=response):
            result = client.fetch_signed_document("contract-archive-1")
        self.assertEqual(result["status"], "error")
        self.assertIn("not available yet", result["error_message"])

    def test_archive_creates_the_attachment(self):
        envelope = self._signed_envelope()
        with provider_up():
            envelope._archive_signed_document()
        attachment = envelope.signed_document_id
        self.assertFalse(envelope.archive_error)
        self.assertEqual(base64.b64decode(attachment.datas), FAKE_PDF_BYTES)
        self.assertEqual(attachment.res_model, "sign.esignatures.envelope")
        self.assertEqual(attachment.res_id, envelope.id)

    def test_archive_failure_does_not_raise(self):
        envelope = self._signed_envelope()
        with provider_down():
            envelope._archive_signed_document()
        self.assertFalse(envelope.signed_document_id)
        self.assertTrue(envelope.archive_error)
        self.assertTrue(self._activities(envelope))

    def test_archive_is_idempotent(self):
        envelope = self._signed_envelope()
        with provider_up() as (request, get):
            envelope._archive_signed_document()
            first = envelope.signed_document_id
            envelope._archive_signed_document()
        self.assertEqual(envelope.signed_document_id, first)
        # The second run downloads nothing.
        self.assertEqual((request.call_count, get.call_count), (1, 1))

    def test_signed_event_archives_outside_the_request(self):
        envelope = self._envelope()
        with patch(
            CREATE_PATH,
            return_value={
                "status": "accepted",
                "http_status_code": 201,
                "provider_document_id": "contract-archive-2",
                "document_fingerprint": "abc",
            },
        ):
            envelope.action_send()
        domain = [("cron_id", "=", self.env.ref(ARCHIVE_CRON).id)]
        triggers = self.env["ir.cron.trigger"].search_count(domain)
        with provider_up() as (request, get):
            self.env["sign.esignatures.event"].process_incoming_event(
                envelope, "contract-signed", "evt-archive-1"
            )
        # The sender of the webhook gives up after a few seconds.
        request.assert_not_called()
        get.assert_not_called()
        self.assertEqual(envelope.state, "signed")
        self.assertEqual(self.env["ir.cron.trigger"].search_count(domain), triggers + 1)

        self._run_archive_cron(provider_up)
        self.assertTrue(envelope.signed_document_id)

    def test_retry_requires_a_signed_envelope(self):
        with self.assertRaises(UserError):
            self._envelope().action_retry_archive()
