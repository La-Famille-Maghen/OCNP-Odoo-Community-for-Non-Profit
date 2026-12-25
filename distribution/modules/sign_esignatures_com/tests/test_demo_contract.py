from unittest.mock import MagicMock, patch

from odoo.exceptions import AccessError
from odoo.tests.common import TransactionCase, new_test_user, tagged

from .common import CLIENT_PATH, EsignaturesCase, fake_response

PDF = MagicMock(status_code=200, content=b"%PDF-1.4 fake content for tests")


def created(**contract):
    body = {"data": {"contract": {"id": "contract-demo", "signers": [], **contract}}}
    return fake_response(201, body)


def fetched(**contract):
    return fake_response(200, {"data": {"contract": contract}})


@tagged("post_install", "-at_install")
class TestDemoContract(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def setUp(self):
        super().setUp()
        self._setup_esignatures_config()

    def _send_answered(self, response):
        envelope = self._envelope()
        with patch(CLIENT_PATH + ".requests.post", return_value=response):
            envelope.action_send()
        self.assertEqual(envelope.state, "sent", envelope.last_error)
        return envelope

    def _event(self, envelope, payload, event_id="event-demo"):
        self.env["sign.esignatures.event"].process_incoming_event(
            envelope,
            external_event_type="contract-sent-to-signer",
            external_event_id=event_id,
            raw_payload=payload,
        )

    def test_live_contract_is_not_marked(self):
        envelope = self._send_answered(created(test="no"))
        self.assertFalse(envelope.is_demo)
        self.assertNotIn("demo", envelope._get_document_filename())

    def test_test_mode_marks_the_envelope(self):
        self._setup_esignatures_config(test_mode="1")
        envelope = self._send_answered(created())
        self.assertTrue(envelope.is_demo)

    def test_provider_answer_marks_the_envelope(self):
        envelope = self._send_answered(created(test="yes"))
        self.assertTrue(envelope.is_demo)
        self.assertIn("demo", envelope._get_document_filename())

    def test_event_marks_the_envelope_and_never_unmarks_it(self):
        envelope = self._send_answered(created())
        self._event(envelope, {"data": {"contract": {"test": "yes"}}})
        self.assertTrue(envelope.is_demo)
        self._event(envelope, {"data": {"contract": {"test": "no"}}}, "event-live")
        self.assertTrue(envelope.is_demo)

    def test_event_without_contract_is_accepted(self):
        envelope = self._send_answered(created())
        for number, payload in enumerate(
            (None, {"data": None}, {"data": {"contract": "text"}})
        ):
            self._event(envelope, payload, f"event-{number}")
        self.assertFalse(envelope.is_demo)

    def test_daily_check_marks_an_open_contract(self):
        envelope = self._send_answered(created())
        with patch(
            CLIENT_PATH + ".requests.request",
            return_value=fetched(status="sent", test="yes"),
        ):
            self.env["sign.esignatures.envelope"]._cron_reconcile_open_envelopes()
        self.assertTrue(envelope.is_demo)

    def test_archived_document_of_a_demo_contract_says_so(self):
        envelope = self._send_answered(created())
        envelope.state = "signed"
        answer = fetched(contract_pdf_url="https://files.example.com/x.pdf", test="yes")
        with patch(CLIENT_PATH + ".requests.request", return_value=answer):
            with patch(CLIENT_PATH + ".requests.get", return_value=PDF):
                envelope._archive_signed_document()
        self.assertTrue(envelope.is_demo)
        self.assertIn("demo", envelope.signed_document_id.name)

    def test_a_user_cannot_change_the_mark(self):
        user = new_test_user(
            self.env,
            login="demo-sender",
            groups="sign_esignatures_com.group_esignature_sender",
        )
        envelope = self._send_answered(created(test="yes"))
        with self.assertRaises(AccessError):
            envelope.with_user(user).write({"is_demo": False})
