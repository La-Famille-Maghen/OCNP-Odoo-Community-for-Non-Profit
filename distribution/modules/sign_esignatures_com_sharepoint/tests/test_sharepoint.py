import base64
from unittest.mock import MagicMock, patch

from odoo.tests.common import TransactionCase, tagged

from odoo.addons.sign_esignatures_com.tests.common import (
    CLIENT_PATH,
    EsignaturesCase,
    fake_response,
)

from ..models.sign_esignatures_sharepoint_client import sharepoint_config

SHAREPOINT_PATH = (
    "odoo.addons.sign_esignatures_com_sharepoint.models"
    ".sign_esignatures_sharepoint_client"
)
FAKE_PDF_BYTES = b"%PDF-1.4 fake content for SharePoint tests"
WEB_URL = "https://example.sharepoint.com/sites/signatures/Documents/signed.pdf"


@tagged("post_install", "-at_install")
class TestSharepoint(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def setUp(self):
        super().setUp()
        self._setup_esignatures_config()
        backup = dict(sharepoint_config)
        self.addCleanup(sharepoint_config.update, backup)
        self.addCleanup(sharepoint_config.clear)
        sharepoint_config.clear()
        sharepoint_config.update(
            tenant_id="tenant",
            client_id="client",
            client_secret="secret",
            site_id="site-1",
        )
        self.client = self.env["sign.esignatures.sharepoint.client"]

    def _graph(self, token_status=200, upload_status=201):
        """Patch the token request and the upload; return both mocks."""
        token = fake_response(token_status, {"access_token": "graph-token"})
        upload = fake_response(upload_status, {"webUrl": WEB_URL})
        post = patch(SHAREPOINT_PATH + ".requests.post", return_value=token)
        put = patch(SHAREPOINT_PATH + ".requests.put", return_value=upload)
        self.addCleanup(patch.stopall)
        return post.start(), put.start()

    def _signed_envelope(self, with_archive=True):
        envelope = self._envelope(state="signed")
        if with_archive:
            envelope.signed_document_id = self.env["ir.attachment"].create(
                {
                    "name": "%s - signed document.pdf" % envelope.name,
                    "datas": base64.b64encode(FAKE_PDF_BYTES),
                    "res_model": envelope._name,
                    "res_id": envelope.id,
                    "mimetype": "application/pdf",
                }
            )
        return envelope

    def test_upload_success(self):
        __, put = self._graph()
        result = self.client.upload_document("a test.pdf", FAKE_PDF_BYTES)
        self.assertEqual(result, {"status": "accepted", "web_url": WEB_URL})
        self.assertEqual(put.call_args.kwargs["data"], FAKE_PDF_BYTES)
        self.assertIn("/sites/site-1/drive/root:/a%20test.pdf", put.call_args.args[0])

    def test_missing_setting_makes_no_call(self):
        sharepoint_config.pop("client_secret")
        post, __ = self._graph()
        result = self.client.upload_document("test.pdf", FAKE_PDF_BYTES)
        self.assertEqual(result["status"], "error")
        self.assertIn("client_secret", result["error_message"])
        post.assert_not_called()

    def test_token_failure(self):
        __, put = self._graph(token_status=401)
        result = self.client.upload_document("test.pdf", FAKE_PDF_BYTES)
        self.assertEqual(result["status"], "error")
        put.assert_not_called()

    def test_upload_failure(self):
        self._graph(upload_status=403)
        result = self.client.upload_document("test.pdf", FAKE_PDF_BYTES)
        self.assertEqual(result["status"], "error")
        self.assertIn("403", result["error_message"])

    def test_copy_is_recorded_once(self):
        post, __ = self._graph()
        envelope = self._signed_envelope()
        envelope._sync_to_sharepoint()
        envelope._sync_to_sharepoint()
        self.assertEqual(envelope.sharepoint_reference, WEB_URL)
        self.assertFalse(envelope.sharepoint_sync_error)
        self.assertEqual(post.call_count, 1)

    def test_copy_failure_is_recorded(self):
        self._graph(token_status=401)
        envelope = self._signed_envelope()
        envelope._sync_to_sharepoint()
        self.assertFalse(envelope.sharepoint_reference)
        self.assertTrue(envelope.sharepoint_sync_error)

    def test_nothing_to_copy_without_the_archive(self):
        post, __ = self._graph()
        envelope = self._signed_envelope(with_archive=False)
        envelope._sync_to_sharepoint()
        post.assert_not_called()
        self.assertFalse(envelope.sharepoint_sync_error)

    def test_archiving_also_copies(self):
        self._graph()
        envelope = self._signed_envelope(with_archive=False)
        self.env["sign.esignatures.attempt"].create(
            {
                "envelope_id": envelope.id,
                "correlation_token": "corr-sharepoint",
                "created_by_id": self.env.user.id,
                "provider_document_id": "contract-sharepoint",
                "result": "success",
            }
        )
        contract = fake_response(
            200,
            {"data": {"contract": {"contract_pdf_url": "https://example.org/a.pdf"}}},
        )
        pdf = MagicMock(status_code=200, content=FAKE_PDF_BYTES)
        with patch(CLIENT_PATH + ".requests.request", return_value=contract):
            with patch(CLIENT_PATH + ".requests.get", return_value=pdf):
                envelope._archive_signed_document()
        self.assertTrue(envelope.signed_document_id)
        self.assertEqual(envelope.sharepoint_reference, WEB_URL)

    def test_cron_copies_envelopes_already_archived(self):
        self._graph()
        envelope = self._signed_envelope()
        with patch.object(
            type(self.env["ir.cron"]), "_commit_progress", return_value=float("inf")
        ):
            self.env["sign.esignatures.envelope"]._cron_archive_signed_documents()
        self.assertEqual(envelope.sharepoint_reference, WEB_URL)
