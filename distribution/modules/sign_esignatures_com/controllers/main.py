import hashlib
import hmac
import json

from odoo import fields, http
from odoo.http import Response, request

from ..models.config import esignatures_config


def json_response(payload, status_code=200):
    return Response(
        json.dumps(payload), status=status_code, content_type="application/json"
    )


def error_response(error_code, status_code):
    return json_response({"status": "error", "error_code": error_code}, status_code)


def secrets_match(received, expected):
    """Constant-time comparison of two strings coming from the network."""
    return hmac.compare_digest(
        received.encode("utf-8", "replace"), expected.encode("utf-8")
    )


def process_event(correlation_token=None, provider_document_id=None, **values):
    """Apply an authenticated event and return the HTTP response. Also used by
    modules receiving events through another route."""
    events = request.env["sign.esignatures.event"].sudo()
    envelope = events._find_envelope(correlation_token, provider_document_id)
    if not envelope:
        return error_response("envelope_not_found", 404)
    result = events.process_incoming_event(
        envelope, provider_document_id=provider_document_id, **values
    )
    return json_response(
        {
            "status": "ok",
            "envelope_state": result["envelope_state"],
            "duplicate": result["duplicate"],
        }
    )


def _as_dict(value):
    return value if isinstance(value, dict) else {}


def _event_id(contract_id, event_type, data):
    """eSignatures.com gives events no identifier: build one so that a replay is
    processed once."""
    signer = _as_dict(data.get("signer"))
    # The identifier first: two signers of a contract can share an address.
    identity = [contract_id, event_type, signer.get("id") or signer.get("email") or ""]
    if event_type == "error":
        identity += [data.get("error_code") or "", data.get("error_message") or ""]
    elif event_type == "sms-incoming":
        identity.append(_as_dict(data.get("sms")).get("sms_text") or "")
    elif event_type == "signer-mobile-update-request":
        identity.append(data.get("mobile_new") or "")
    return hashlib.sha256(
        "|".join(str(part) for part in identity).encode("utf-8")
    ).hexdigest()


class SignEsignaturesController(http.Controller):
    """Webhook of eSignatures.com, which signs the body with the API token
    (HMAC-SHA256, header `X-Signature-SHA256`). The route is public: only this
    signature protects it."""

    @http.route(
        "/esignatures/webhook",
        type="http",
        auth="public",
        methods=["POST"],
        csrf=False,
        save_session=False,
    )
    def webhook(self, **kwargs):
        api_token = esignatures_config.get("api_token")
        if not api_token:
            return error_response("not_configured", 503)

        raw_body = request.httprequest.get_data()
        signature = request.httprequest.headers.get("X-Signature-SHA256", "")
        expected = hmac.new(
            api_token.encode("utf-8"), raw_body, hashlib.sha256
        ).hexdigest()
        if not secrets_match(signature.lower(), expected):
            return error_response("unauthorized", 401)

        try:
            payload = _as_dict(json.loads(raw_body))
        except ValueError:
            return error_response("invalid_payload", 400)
        data = _as_dict(payload.get("data"))
        event_type = payload.get("status")
        contract_id = _as_dict(data.get("contract")).get("id") or data.get(
            "contract_id"
        )
        if not (event_type and contract_id):
            return error_response("invalid_payload", 400)

        return process_event(
            provider_document_id=contract_id,
            external_event_type=event_type,
            external_event_id=_event_id(contract_id, event_type, data),
            signer_email=_as_dict(data.get("signer")).get("email"),
            # The event is not dated: keep the time it was received.
            occurred_at_provider=fields.Datetime.to_string(fields.Datetime.now()),
            raw_payload=payload,
        )
