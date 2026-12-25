import logging
from datetime import datetime, timezone

from dateutil.relativedelta import relativedelta
from markupsafe import escape

from odoo import api, fields, models

from .event_mapping import EVENT_MAPPING, TERMINAL_STATES

_logger = logging.getLogger(__name__)


def _parse_provider_datetime(value):
    """ISO 8601 ("2026-12-23T18:45:13.123Z") or Odoo format to a naive UTC
    datetime, or False. An unreadable date must not lose the event."""
    if not value:
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, TypeError, ValueError):
        _logger.warning("esignature: unreadable provider date: %r", value)
        return False
    if parsed.tzinfo:
        parsed = parsed.astimezone(timezone.utc).replace(tzinfo=None)
    return parsed.replace(microsecond=0)


def _says_demo(payload):
    """Whether a message of the provider is about a demo contract."""
    data = payload.get("data") if isinstance(payload, dict) else None
    contract = data.get("contract") if isinstance(data, dict) else None
    return isinstance(contract, dict) and contract.get("test") == "yes"


class SignEsignaturesEvent(models.Model):
    _name = "sign.esignatures.event"
    _description = "Electronic signature event (append-only log)"
    _order = "id desc"

    envelope_id = fields.Many2one(
        "sign.esignatures.envelope", required=True, ondelete="cascade", index=True
    )
    external_event_type = fields.Char(string="Event type", required=True)
    external_event_id = fields.Char(string="Event ID", index=True)
    provider_document_id = fields.Char(string="Contract ID")
    signer_email = fields.Char(string="Signer e-mail")
    occurred_at_provider = fields.Datetime(string="Occurred")
    received_at = fields.Datetime(default=fields.Datetime.now, required=True)
    mapped_state = fields.Char(string="New state")
    terminal = fields.Boolean(string="Closes the envelope")
    processing_result = fields.Selection(
        [
            ("applied", "Applied"),
            ("duplicate", "Duplicate (ignored)"),
            ("logged_only_terminal", "Logged only (envelope closed)"),
            ("unmapped_unknown", "Unknown event type"),
            ("rejected", "Rejected (wrong state)"),
        ],
        required=True,
    )
    raw_payload = fields.Json()
    _envelope_external_event_uniq = models.Constraint(
        "unique(envelope_id, external_event_id)",
        "This event has already been received for this envelope.",
    )

    @api.autovacuum
    def _gc_raw_payloads(self):
        """Erase the messages received from the provider once the retention set on
        the company has elapsed. The event itself stays in the log."""
        companies = self.env["res.company"].sudo().with_context(active_test=False)
        events = self.sudo().with_context(active_test=False)
        for company in companies.search(
            [("esignature_payload_retention_months", ">", 0)]
        ):
            months = company.esignature_payload_retention_months
            expired = events.search(
                [
                    ("envelope_id.company_id", "=", company.id),
                    (
                        "received_at",
                        "<",
                        fields.Datetime.now() - relativedelta(months=months),
                    ),
                    ("raw_payload", "!=", False),
                ]
            )
            if expired:
                expired.write({"raw_payload": False})
                _logger.info(
                    "esignature: erased the received message of %s events "
                    "(company %s, older than %s months)",
                    len(expired),
                    company.id,
                    months,
                )

    @api.model
    def _find_envelope(self, correlation_token=None, provider_document_id=None):
        attempts = self.env["sign.esignatures.attempt"]
        envelope = self.env["sign.esignatures.envelope"]
        if correlation_token:
            envelope = attempts.search(
                [("correlation_token", "=", correlation_token)], limit=1
            ).envelope_id
        if not envelope and provider_document_id:
            envelope = attempts.search(
                [("provider_document_id", "=", provider_document_id)], limit=1
            ).envelope_id
        return envelope

    @api.model
    def process_incoming_event(
        self,
        envelope,
        external_event_type,
        external_event_id,
        provider_document_id=None,
        signer_email=None,
        occurred_at_provider=None,
        raw_payload=None,
        extra_values=None,
    ):
        """Single entry point for events. Returns a dict describing the outcome
        and never raises for an unknown or rejected event. `extra_values` are
        fields added to the event log by another module."""
        envelope.ensure_one()

        _logger.info(
            "esignature event: envelope=%s type=%s id=%s",
            envelope.id,
            external_event_type,
            external_event_id,
        )

        if external_event_id and self.search_count(
            [
                ("envelope_id", "=", envelope.id),
                ("external_event_id", "=", external_event_id),
            ],
            limit=1,
        ):
            return {"duplicate": True, "envelope_state": envelope.state}

        envelope._mark_demo(_says_demo(raw_payload))

        base_vals = {
            "envelope_id": envelope.id,
            "external_event_type": external_event_type,
            "external_event_id": external_event_id,
            "provider_document_id": provider_document_id,
            "signer_email": signer_email,
            "occurred_at_provider": _parse_provider_datetime(occurred_at_provider),
            "raw_payload": raw_payload or {},
            **(extra_values or {}),
        }

        mapping = EVENT_MAPPING.get(external_event_type)
        if envelope.state in TERMINAL_STATES and not (
            mapping and envelope.state in mapping["valid_source_states"]
        ):
            self.create({**base_vals, "processing_result": "logged_only_terminal"})
            return {"duplicate": False, "envelope_state": envelope.state}

        if not mapping:
            self.create({**base_vals, "processing_result": "unmapped_unknown"})
            envelope.activity_schedule(
                "mail.mail_activity_data_todo",
                summary=self.env._("Unknown signature event received"),
                note=self.env._(
                    "Type received: %(event_type)s. Nothing was changed.",
                    event_type=external_event_type,
                ),
                user_id=envelope.requested_by_id.id,
            )
            return {"duplicate": False, "envelope_state": envelope.state}

        if envelope.state not in mapping["valid_source_states"]:
            self.create({**base_vals, "processing_result": "rejected"})
            return {"duplicate": False, "envelope_state": envelope.state}

        new_state = self._apply_transition(
            envelope, mapping, base_vals["occurred_at_provider"]
        )

        self.create(
            {
                **base_vals,
                "mapped_state": new_state,
                "terminal": bool(new_state) and new_state in TERMINAL_STATES,
                "processing_result": "applied",
            }
        )

        self._alert_requester(envelope, mapping.get("side_effect"), raw_payload)

        if new_state in {"signed", "declined", "withdrawn"}:
            labels = dict(envelope._fields["state"]._description_selection(self.env))
            envelope.activity_schedule(
                "mail.mail_activity_data_todo",
                summary=self.env._(
                    "Signature envelope: %(state)s", state=labels[new_state]
                ),
                user_id=envelope.requested_by_id.id,
            )

        if new_state == "signed":
            # Archived by the scheduled action: downloading takes longer than
            # the webhook sender waits.
            self.env.ref(
                "sign_esignatures_com.ir_cron_archive_signed_documents"
            )._trigger()

        return {"duplicate": False, "envelope_state": envelope.state}

    def _alert_requester(self, envelope, side_effect, raw_payload):
        """Plan an activity for the events a human has to handle."""
        data = (raw_payload or {}).get("data")
        data = data if isinstance(data, dict) else {}
        if side_effect == "notify_delivery_error":
            summary = self.env._("Signature: the signer did not receive the message")
            note = self.env._(
                "Provider error code: %(error_code)s",
                error_code=data.get("error_code") or self.env._("unknown"),
            )
        elif side_effect == "notify_mobile_update_request":
            summary = self.env._(
                "Signature: the signer asks to change the mobile number"
            )
            note = self.env._(
                "Requested number: %(mobile)s",
                mobile=data.get("mobile_new") or self.env._("unknown"),
            )
        elif side_effect == "notify_sms_reply":
            sms = data.get("sms")
            text = sms.get("sms_text") if isinstance(sms, dict) else None
            summary = self.env._("Signature: the signer replied by SMS")
            note = self.env._(
                "Message received: %(text)s", text=text or self.env._("unknown")
            )
        else:
            return
        # Written by the signer: never read as HTML.
        envelope.activity_schedule(
            "mail.mail_activity_data_todo",
            summary=summary,
            note=escape(note),
            user_id=envelope.requested_by_id.id,
        )

    def _apply_transition(self, envelope, mapping, occurred_at=None):
        """Apply the event to the envelope and return the new state, or None.

        Events can arrive out of order (a sender that queues and retries them):
        the result must not depend on the order they come in.
        """
        side_effect = mapping.get("side_effect")
        envelope = envelope.sudo()  # progress fields are closed to users

        if side_effect == "update_last_viewed_at":
            viewed = occurred_at or fields.Datetime.now()
            if not envelope.last_viewed_at or viewed > envelope.last_viewed_at:
                envelope.last_viewed_at = viewed
            return None

        if side_effect == "increment_signed_count":
            count = envelope.signed_count + 1
            vals = {"signed_count": count}
            new_state = None
            if (
                count < envelope.total_signers_expected
                and envelope.state != "partially_signed"
            ):
                vals["state"] = new_state = "partially_signed"
            envelope.write(vals)
            return new_state

        transition = mapping.get("transition")
        if transition:
            vals = {"state": transition}
            if transition == "signed":
                # Everyone has signed: a late "signer-signed" is only logged
                vals["signed_count"] = max(
                    envelope.signed_count, envelope.total_signers_expected
                )
            envelope.write(vals)
        return transition
