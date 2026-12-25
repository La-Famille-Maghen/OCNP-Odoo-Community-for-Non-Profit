import base64
import hashlib
import logging
import re

import requests

from odoo import models
from odoo.tools import str2bool

from .config import esignatures_config

_logger = logging.getLogger(__name__)

REQUEST_TIMEOUT_SECONDS = 10
API_BASE_URL = "https://esignatures.com/api"


class SignEsignaturesClient(models.AbstractModel):
    """Outgoing calls to the eSignatures.com API. Methods return a dict with a
    `status` of `accepted` or `error` and never raise."""

    _name = "sign.esignatures.client"
    _description = "eSignatures.com API client"

    def _get_api_token(self):
        return esignatures_config.get("api_token")

    def _get_auth_headers(self, api_token):
        value = base64.b64encode(f"{api_token}:".encode()).decode("ascii")
        return {"Authorization": f"Basic {value}"}

    def _error(self, message, status_code=None):
        return {
            "status": "error",
            "error_message": message,
            "http_status_code": status_code,
        }

    def _build_counterpart_signer(self, envelope):
        """The external signer: delivery methods and verification code.
        Returns (signer, None) or (None, error message)."""
        signer = {
            "name": envelope.signer_name,
            "email": envelope.signer_email,
            "signing_order": "2",
        }
        sms_code = envelope.sms_code or envelope.template_id.sms_code_required
        if not (envelope.send_by_sms or sms_code):
            return signer, None
        mobile = re.sub(r"\(0\)|[\s.\-()]", "", envelope.signer_phone or "")
        if not re.fullmatch(r"\+\d{8,15}", mobile):
            return None, self.env._(
                "Sending or checking by SMS needs the signer's mobile in "
                "international format (+33…)."
            )
        signer["mobile"] = mobile
        # Always stated: with a mobile, the provider would choose by itself.
        signer["signature_request_delivery_methods"] = (
            ["email", "sms"] if envelope.send_by_sms else ["email"]
        )
        if not envelope.send_by_sms:
            signer["signed_document_delivery_method"] = "email"
        if sms_code:
            signer["multi_factor_authentications"] = ["sms_verification_code"]
        return signer, None

    def _prepare_contract(self, envelope):
        """Body of the creation request. Returns (payload, None) or
        (None, error message)."""
        template = envelope.template_id
        placeholder_fields, missing = template._get_placeholder_values(envelope)
        if missing:
            return None, self.env._(
                "Missing values for this template: %(fields)s",
                fields=", ".join(missing),
            )
        counterpart, error_message = self._build_counterpart_signer(envelope)
        if error_message:
            return None, error_message
        signers = [
            {
                "name": envelope.association_signer_name,
                "email": envelope.association_signer_email,
                "signing_order": "1",
            },
            counterpart,
        ]
        if envelope.third_signer_email:
            signers.append(
                {
                    "name": envelope.third_signer_name,
                    "email": envelope.third_signer_email,
                    "signing_order": "3",
                }
            )
        payload = {
            "template_id": template.provider_template_id,
            "signers": signers,
            "placeholder_fields": placeholder_fields,
            "metadata": str(envelope.id),
            "test": "yes"
            if str2bool(esignatures_config.get("test_mode") or "0", False)
            else "no",
        }
        # Without this setting, eSignatures.com calls the webhook of the account.
        if esignatures_config.get("webhook_url"):
            payload["custom_webhook_url"] = esignatures_config["webhook_url"]
        return payload, None

    def create_contract(self, envelope):
        api_token = self._get_api_token()
        if not api_token:
            return self._error(
                self.env._(
                    "eSignatures.com is not configured: api_token is missing from "
                    "[sign_esignatures_com] in the Odoo configuration file."
                )
            )
        payload, error_message = self._prepare_contract(envelope)
        if error_message:
            return self._error(error_message)

        try:
            response = requests.post(
                f"{API_BASE_URL}/contracts",
                json=payload,
                headers=self._get_auth_headers(api_token),
                timeout=REQUEST_TIMEOUT_SECONDS,
            )
        except requests.RequestException as exc:
            _logger.warning("eSignatures.com call failed: %s", exc)
            return self._error(str(exc))

        if response.status_code >= 400:
            return self._error(response.text[:2000], response.status_code)
        try:
            body = response.json()
        except ValueError:
            return self._error(
                self.env._("eSignatures.com did not answer in JSON."),
                response.status_code,
            )

        contract = (body.get("data") or {}).get("contract") or {}
        if not contract.get("id"):
            return self._error(
                self.env._("Answer without contract ID: %s", response.text[:500]),
                response.status_code,
            )

        # The link worth keeping is the external signer's, found by e-mail
        # rather than by position, then by name: both signers can share an
        # address, and the other link signs for the association.
        signers = contract.get("signers") or []
        email = (envelope.signer_email or "").lower()
        same_email = [s for s in signers if (s.get("email") or "").lower() == email]
        signer = next(
            (s for s in same_email if s.get("name") == envelope.signer_name),
            (same_email or signers or [{}])[0],
        )
        return {
            "status": "accepted",
            "http_status_code": response.status_code,
            "provider_document_id": contract["id"],
            "document_fingerprint": hashlib.sha256(str(payload).encode()).hexdigest(),
            "sign_page_url": signer.get("sign_page_url"),
            # Asked for, or decided by the provider.
            "is_demo": "yes" in (payload["test"], contract.get("test")),
        }

    def _call_contract_api(self, method, provider_document_id, suffix=""):
        api_token = self._get_api_token()
        if not api_token:
            return self._error(self.env._("The eSignatures.com API token is missing."))
        path = f"contracts/{provider_document_id}{suffix}"
        try:
            response = requests.request(
                method,
                f"{API_BASE_URL}/{path}",
                headers=self._get_auth_headers(api_token),
                timeout=REQUEST_TIMEOUT_SECONDS,
            )
        except requests.RequestException as exc:
            _logger.warning("eSignatures.com %s %s failed: %s", method, path, exc)
            return self._error(str(exc))
        if response.status_code >= 400:
            return self._error(
                f"{method} /{path}: HTTP {response.status_code} — "
                f"{response.text[:500]}",
                response.status_code,
            )
        try:
            body = response.json()
        except ValueError:
            return self._error(self.env._("eSignatures.com did not answer in JSON."))
        return {"status": "accepted", "body": body}

    def withdraw_contract(self, provider_document_id):
        """Make the signing link unusable. Refused for a signed contract."""
        result = self._call_contract_api("POST", provider_document_id, "/withdraw")
        if (
            result["status"] == "accepted"
            and result["body"].get("status") != "withdrawn"
        ):
            return self._error(
                self.env._("Withdrawal not confirmed: %s", str(result["body"])[:500])
            )
        return result

    def fetch_contract_status(self, provider_document_id):
        """`contract_status` is draft, sent, signed or withdrawn."""
        result = self._call_contract_api("GET", provider_document_id)
        if result["status"] != "accepted":
            return result
        contract = (result["body"].get("data") or {}).get("contract") or {}
        return {
            "status": "accepted",
            "contract_status": contract.get("status"),
            "is_demo": contract.get("test") == "yes",
        }

    def fetch_signed_document(self, provider_document_id):
        """Download the final PDF. Its link is not part of the webhook and is
        temporary: keep the bytes, never the link."""
        result = self._call_contract_api("GET", provider_document_id)
        if result["status"] != "accepted":
            return result
        contract = (result["body"].get("data") or {}).get("contract") or {}
        pdf_url = contract.get("contract_pdf_url")
        if not pdf_url:
            return self._error(self.env._("The signed PDF is not available yet."))
        try:
            response = requests.get(pdf_url, timeout=REQUEST_TIMEOUT_SECONDS + 10)
        except requests.RequestException as exc:
            _logger.warning("Download of the signed PDF failed: %s", exc)
            return self._error(str(exc))
        if response.status_code >= 400:
            return self._error(
                self.env._("Download of the PDF: HTTP %s", response.status_code),
                response.status_code,
            )
        return {
            "status": "accepted",
            "pdf_bytes": response.content,
            "is_demo": contract.get("test") == "yes",
        }
