from unittest.mock import patch

from odoo.exceptions import UserError
from odoo.tests.common import TransactionCase, tagged

from .common import CLIENT_PATH, EsignaturesCase, fake_response


@tagged("post_install", "-at_install")
class TestClient(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def setUp(self):
        super().setUp()
        self._setup_esignatures_config()

    def _created_response(
        self,
        contract_id="1contr11-2222",
        sign_page_url="https://esignatures.com/sign/x",
    ):
        return fake_response(
            201,
            {
                "status": "queued",
                "data": {
                    "contract": {
                        "id": contract_id,
                        "status": "sent",
                        "signers": [
                            {
                                "id": "company-signer",
                                "email": "signatory@example.org",
                                "sign_page_url": "https://esignatures.com/sign/company",
                            },
                            {
                                "id": "6signer6-9999",
                                "email": "volunteer@example.org",
                                "sign_page_url": sign_page_url,
                            },
                        ],
                    }
                },
            },
        )

    def _create(self, envelope=None):
        with patch(
            CLIENT_PATH + ".requests.post", return_value=self._created_response()
        ) as post:
            result = self.env["sign.esignatures.client"].create_contract(
                envelope or self._envelope()
            )
        return result, post

    def test_shared_address_keeps_the_external_signer_link(self):
        envelope = self._envelope()
        answer = {
            "data": {
                "contract": {
                    "id": "contract-shared",
                    "signers": [
                        {
                            "name": envelope.association_signer_name,
                            "email": envelope.signer_email,
                            "sign_page_url": "https://esignatures.com/sign/company",
                        },
                        {
                            "name": envelope.signer_name,
                            "email": envelope.signer_email,
                            "sign_page_url": "https://esignatures.com/sign/external",
                        },
                    ],
                }
            }
        }
        with patch(
            CLIENT_PATH + ".requests.post", return_value=fake_response(201, answer)
        ):
            result = self.env["sign.esignatures.client"].create_contract(envelope)
        self.assertEqual(
            result["sign_page_url"], "https://esignatures.com/sign/external"
        )

    def test_missing_api_token_fails_cleanly(self):
        self._setup_esignatures_config(api_token="")
        result, post = self._create()
        self.assertEqual(result["status"], "error")
        self.assertIn("not configured", result["error_message"])
        post.assert_not_called()

    def test_missing_values_fail_cleanly(self):
        envelope = self._envelope(signer_address=False, signer_phone=False)
        result, post = self._create(envelope)
        self.assertEqual(result["status"], "error")
        self.assertIn("Signer address, Signer phone", result["error_message"])
        post.assert_not_called()

    def test_successful_creation_parses_real_response_shape(self):
        result, post = self._create()

        self.assertEqual(result["status"], "accepted")
        self.assertEqual(result["provider_document_id"], "1contr11-2222")
        # The link kept is the external signer's, although the company's signer
        # comes first in the answer.
        self.assertEqual(result["sign_page_url"], "https://esignatures.com/sign/x")

        self.assertEqual(
            post.call_args.args[0], "https://esignatures.com/api/contracts"
        )
        payload = post.call_args.kwargs["json"]
        self.assertEqual(payload["template_id"], "4templ44-8888")
        self.assertEqual(
            payload["signers"],
            [
                {
                    "name": "Company Signatory",
                    "email": "signatory@example.org",
                    "signing_order": "1",
                },
                {
                    "name": "Test Volunteer",
                    "email": "volunteer@example.org",
                    "signing_order": "2",
                },
            ],
        )
        values = {
            item["placeholder_key"]: item["replace_with_text"]
            for item in payload["placeholder_fields"]
        }
        self.assertEqual(values["volunteer_name"], "Test Volunteer")
        self.assertEqual(
            values["volunteer_address"], "1 Main Street, 12345 Springfield"
        )
        self.assertEqual(values["volunteer_phone"], "+44 7700 900000")
        self.assertEqual(values["volunteer_email"], "volunteer@example.org")
        self.assertEqual(values["signature_place"], "Springfield")
        self.assertRegex(values["signature_date"], r"^\d{2}/\d{2}/\d{4}$")
        self.assertEqual(payload["test"], "no")
        headers = post.call_args.kwargs["headers"]
        self.assertTrue(headers["Authorization"].startswith("Basic "))

    def test_test_mode_asks_for_a_demo_contract(self):
        self._setup_esignatures_config(test_mode="1")
        __, post = self._create()
        self.assertEqual(post.call_args.kwargs["json"]["test"], "yes")

    def test_no_webhook_address_unless_configured(self):
        __, post = self._create()
        self.assertNotIn("custom_webhook_url", post.call_args.kwargs["json"])

    def test_configured_webhook_address_is_sent(self):
        url = "https://example.org/esignatures/webhook"
        self._setup_esignatures_config(webhook_url=url)
        __, post = self._create()
        self.assertEqual(post.call_args.kwargs["json"]["custom_webhook_url"], url)

    def test_action_send_stores_sign_page_url(self):
        envelope = self._envelope()
        with patch(
            CLIENT_PATH + ".requests.post",
            return_value=self._created_response(
                contract_id="contract-2",
                sign_page_url="https://esignatures.com/sign/abc",
            ),
        ):
            envelope.action_send()
        self.assertEqual(envelope.state, "sent")
        self.assertEqual(envelope.sign_page_url, "https://esignatures.com/sign/abc")
        self.assertEqual(envelope.attempt_ids.provider_document_id, "contract-2")

    def test_three_party_document(self):
        envelope = self._envelope(
            third_signer_name="Test School", third_signer_email="school@example.org"
        )
        self.assertEqual(envelope.total_signers_expected, 3)
        post = self._send(envelope)
        signers = post.call_args.kwargs["json"]["signers"]
        self.assertEqual(
            [(s["email"], s["signing_order"]) for s in signers],
            [
                ("signatory@example.org", "1"),
                ("volunteer@example.org", "2"),
                ("school@example.org", "3"),
            ],
        )

    def test_third_signer_needs_name_and_email(self):
        for values in (
            {"third_signer_name": "Test School"},
            {"third_signer_email": "school@example.org"},
        ):
            with self.assertRaisesRegex(UserError, "third signer"):
                self._envelope(**values).action_send()

    def test_third_signer_fills_the_template(self):
        self.template.field_ids = [
            (0, 0, {"placeholder_key": "school", "source": "third_signer_name"})
        ]
        envelope = self._envelope(
            third_signer_name="Test School", third_signer_email="school@example.org"
        )
        post = self._send(envelope)
        self.assertIn(
            {"placeholder_key": "school", "replace_with_text": "Test School"},
            post.call_args.kwargs["json"]["placeholder_fields"],
        )

    def test_wizard_passes_the_third_signer(self):
        wizard = self.env["sign.esignatures.send.wizard"].create(
            {
                "res_model": "res.partner",
                "res_id": self.partner.id,
                "template_id": self.template.id,
                "signer_name": "Test Volunteer",
                "signer_email": "volunteer@example.org",
                "third_signer_name": "Test School",
                "third_signer_email": "school@example.org",
            }
        )
        envelope = self.env["sign.esignatures.envelope"].browse(
            wizard.action_create_draft()["res_id"]
        )
        self.assertEqual(envelope.third_signer_email, "school@example.org")
        self.assertEqual(envelope.total_signers_expected, 3)
