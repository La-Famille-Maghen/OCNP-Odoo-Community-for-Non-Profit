from unittest.mock import MagicMock, patch

from odoo.addons.sign_esignatures_com.models.config import esignatures_config

MODELS_PATH = "odoo.addons.sign_esignatures_com.models"
CLIENT_PATH = MODELS_PATH + ".sign_esignatures_client"
CREATE_PATH = CLIENT_PATH + ".SignEsignaturesClient.create_contract"


def fake_response(status_code, body):
    response = MagicMock()
    response.status_code = status_code
    response.json.return_value = body
    response.text = str(body)
    return response


class EsignaturesCase:
    """Mixed into TransactionCase or HttpCase: settings, signatory, template."""

    @classmethod
    def _setup_esignatures_data(cls):
        # A database initialised in another language has en_US inactive and shows
        # translated messages, while the assertions expect the source texts.
        cls.env = cls.env(context=dict(cls.env.context, lang="en_US"))
        cls.signatory = cls.env["res.partner"].create(
            {"name": "Company Signatory", "email": "signatory@example.org"}
        )
        cls.env.company.esignature_signer_id = cls.signatory
        cls.env.company.esignature_place = "Springfield"
        cls.partner = cls.env["res.partner"].create({"name": "Test Volunteer"})
        cls.template = cls.env["sign.esignatures.template"].create(
            {
                "name": "Volunteer agreement",
                "provider_template_id": "4templ44-8888",
                "field_ids": [
                    (0, 0, {"placeholder_key": key, "source": source, "required": req})
                    for key, source, req in (
                        ("volunteer_name", "signer_name", True),
                        ("volunteer_address", "signer_address", True),
                        ("volunteer_phone", "signer_phone", True),
                        ("volunteer_email", "signer_email", True),
                        ("signature_place", "signature_place", False),
                        ("signature_date", "send_date", False),
                    )
                ],
            }
        )

    def _setup_esignatures_config(self, **values):
        """Replace the module settings for the duration of one test."""
        backup = dict(esignatures_config)
        self.addCleanup(esignatures_config.update, backup)
        self.addCleanup(esignatures_config.clear)
        esignatures_config.clear()
        esignatures_config.update({"api_token": "fake-token"}, **values)

    def _envelope(self, **vals):
        return self.env["sign.esignatures.envelope"].create(
            {
                "res_model": "res.partner",
                "res_id": self.partner.id,
                "template_id": self.template.id,
                "signer_name": "Test Volunteer",
                "signer_email": "volunteer@example.org",
                "signer_address": "1 Main Street, 12345 Springfield",
                "signer_phone": "+44 7700 900000",
                **vals,
            }
        )

    def _send(self, envelope):
        """Send through a faked HTTP call; return the mock of `requests.post`."""
        body = {"data": {"contract": {"id": "contract-1", "signers": []}}}
        with patch(
            CLIENT_PATH + ".requests.post", return_value=fake_response(201, body)
        ) as post:
            envelope.action_send()
        return post

    def _sent_envelope(self, **vals):
        envelope = self._envelope(**vals)
        self._send(envelope)
        self.assertEqual(envelope.state, "sent", envelope.last_error)
        return envelope
