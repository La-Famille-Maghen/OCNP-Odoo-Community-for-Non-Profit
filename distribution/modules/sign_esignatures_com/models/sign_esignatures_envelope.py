import base64
import logging
import uuid

from odoo import api, fields, models
from odoo.exceptions import AccessError, UserError
from odoo.fields import Domain

from .event_mapping import TERMINAL_STATES

_logger = logging.getLogger(__name__)

# Automatic archiving attempts per envelope: one day at one per hour.
ARCHIVE_MAX_ATTEMPTS = 24


class SignEsignaturesEnvelope(models.Model):
    _name = "sign.esignatures.envelope"
    _description = "Electronic signature envelope"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _order = "id desc"

    name = fields.Char(
        default=lambda self: self.env._("New"), readonly=True, copy=False
    )
    res_model = fields.Selection(
        selection="_selection_res_model",
        string="Source model",
        required=True,
        tracking=True,
    )
    res_id = fields.Integer(string="Source ID", required=True)
    record_ref = fields.Reference(
        selection="_selection_res_model",
        compute="_compute_record_ref",
        string="Source record",
    )
    template_id = fields.Many2one(
        "sign.esignatures.template", required=True, tracking=True
    )

    signer_name = fields.Char(required=True)
    signer_email = fields.Char(string="Signer e-mail", required=True)
    signer_address = fields.Char(help="Only needed by templates that show it.")
    signer_phone = fields.Char(help="Mobile in international format for SMS.")
    send_by_sms = fields.Boolean(
        string="Also send by SMS",
        help="Adds a text message to the e-mail sent to the signer. "
        "eSignatures.com may charge each SMS.",
    )
    sms_code = fields.Boolean(
        string="SMS verification code",
        compute="_compute_sms_code",
        store=True,
        readonly=False,
        help="The signer receives the link by e-mail and has to type a code "
        "received by SMS. eSignatures.com may charge each SMS.",
    )
    sms_code_required = fields.Boolean(related="template_id.sms_code_required")

    third_signer_name = fields.Char(
        string="Third signer's name",
        help="Only for a three-party document, such as an internship agreement "
        "that the school signs too. Signs after the two others, by e-mail.",
    )
    third_signer_email = fields.Char(string="Third signer's e-mail")

    association_signer_name = fields.Char(
        string="Our signatory",
        compute="_compute_association_signer",
        store=True,
        readonly=False,
    )
    association_signer_email = fields.Char(
        string="Our signatory's e-mail",
        compute="_compute_association_signer",
        store=True,
        readonly=False,
    )
    signature_place = fields.Char(
        string="Place of signature",
        compute="_compute_signature_place",
        store=True,
        readonly=False,
    )

    total_signers_expected = fields.Integer(
        string="Expected signatures",
        compute="_compute_total_signers_expected",
        store=True,
        precompute=True,
        readonly=False,
        required=True,
    )
    signed_count = fields.Integer(
        string="Signatures received", readonly=True, copy=False
    )

    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("submitted", "Submitted"),
            ("sent", "Sent"),
            ("partially_signed", "Partially signed"),
            ("signed", "Signed"),
            ("declined", "Declined"),
            ("withdrawn", "Withdrawn"),
            ("expired", "Expired"),
            ("error", "Error"),
        ],
        default="draft",
        required=True,
        copy=False,
        tracking=True,
    )
    is_demo = fields.Boolean(
        string="Demo contract",
        readonly=True,
        copy=False,
        help="eSignatures.com stamps this contract “Demo”: it is a try-out, not to "
        "be filed as a signed agreement.",
    )
    last_error = fields.Text(readonly=True, copy=False)
    last_viewed_at = fields.Datetime(string="Last viewed", readonly=True, copy=False)

    signed_document_id = fields.Many2one(
        "ir.attachment",
        readonly=True,
        copy=False,
        string="Signed document",
        help="Final PDF, downloaded and kept in Odoo as soon as the contract is "
        "signed: the provider's download link is temporary.",
    )
    archive_error = fields.Text(readonly=True, copy=False)
    archive_attempts = fields.Integer(readonly=True, copy=False)
    sign_page_url = fields.Char(
        string="Signing page",
        readonly=True,
        copy=False,
        help="Link of the external signer, to send it again by hand if needed.",
    )
    document_fingerprint = fields.Char(
        string="Request fingerprint",
        size=64,
        readonly=True,
        copy=False,
        help="Hash of the creation request, not of the signed PDF.",
    )

    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company
    )
    requested_by_id = fields.Many2one(
        "res.users",
        string="Requested by",
        required=True,
        default=lambda self: self.env.user,
        readonly=True,
        copy=False,
    )

    attempt_ids = fields.One2many("sign.esignatures.attempt", "envelope_id")
    event_ids = fields.One2many("sign.esignatures.event", "envelope_id")
    attempt_count = fields.Integer(compute="_compute_counts")
    event_count = fields.Integer(compute="_compute_counts")

    active = fields.Boolean(default=True)

    @api.model
    def _get_allowed_res_models(self):
        """(model, label) pairs that can be sent for signature. Modules linking
        another model extend this list."""
        return [("res.partner", self.env._("Contact"))]

    @api.model
    def _selection_res_model(self):
        return self._get_allowed_res_models()

    @api.depends("template_id")
    def _compute_sms_code(self):
        for envelope in self:
            envelope.sms_code = envelope.template_id.sms_code_required

    @api.depends("third_signer_email")
    def _compute_total_signers_expected(self):
        for envelope in self:
            envelope.total_signers_expected = 3 if envelope.third_signer_email else 2

    @api.depends("company_id")
    def _compute_association_signer(self):
        for envelope in self:
            signatory = envelope.company_id.esignature_signer_id
            envelope.association_signer_name = signatory.name
            envelope.association_signer_email = signatory.email

    @api.depends("company_id")
    def _compute_signature_place(self):
        for envelope in self:
            company = envelope.company_id
            envelope.signature_place = company.esignature_place or company.city

    @api.depends("res_model", "res_id")
    def _compute_record_ref(self):
        for envelope in self:
            if envelope.res_model and envelope.res_id:
                envelope.record_ref = f"{envelope.res_model},{envelope.res_id}"
            else:
                envelope.record_ref = False

    @api.depends("attempt_ids", "event_ids")
    def _compute_counts(self):
        for envelope in self:
            envelope.attempt_count = len(envelope.attempt_ids)
            envelope.event_count = len(envelope.event_ids)

    # Senders have write access on envelopes, to prepare drafts: what follows
    # is enforced here, a readonly attribute only protects the form view.
    @api.model
    def _get_workflow_fields(self):
        """Fields only the signature workflow writes (in superuser mode)."""
        return {
            "state",
            "signed_count",
            "signed_document_id",
            "is_demo",
            "last_error",
            "last_viewed_at",
            "archive_error",
            "archive_attempts",
            "sign_page_url",
            "document_fingerprint",
            "requested_by_id",
        }

    @api.model
    def _get_draft_only_fields(self):
        """What is sent for signature, frozen once the envelope has left draft."""
        return {
            "res_model",
            "res_id",
            "template_id",
            "signer_name",
            "signer_email",
            "signer_address",
            "signer_phone",
            "send_by_sms",
            "sms_code",
            "third_signer_name",
            "third_signer_email",
            "association_signer_name",
            "association_signer_email",
            "signature_place",
            "total_signers_expected",
            "company_id",
        }

    def _check_created_as_draft(self):
        """Values may come from the context (`default_state`): check the result."""
        for envelope in self:
            forged = [
                name
                for name in self._get_workflow_fields() - {"state", "requested_by_id"}
                if envelope.sudo()[name]
            ]
            if (
                forged
                or envelope.state != "draft"
                or envelope.requested_by_id != self.env.user
            ):
                raise AccessError(self.env._("A new envelope can only be a draft."))

    def write(self, vals):
        if not self.env.su:
            if self._get_workflow_fields() & vals.keys():
                raise AccessError(
                    self.env._(
                        "The progress of a signature is only recorded by the workflow."
                    )
                )
            if self._get_draft_only_fields() & vals.keys() and any(
                envelope.state != "draft" for envelope in self
            ):
                raise UserError(
                    self.env._(
                        "What was sent for signature cannot be changed afterwards."
                    )
                )
        return super().write(vals)

    @api.model_create_multi
    def create(self, vals_list):
        new = self.env._("New")
        for vals in vals_list:
            if vals.get("name", new) == new:
                vals["name"] = (
                    self.env["ir.sequence"].next_by_code("sign.esignatures.envelope")
                    or new
                )
        envelopes = super().create(vals_list)
        if not self.env.su:
            envelopes._check_created_as_draft()
        return envelopes

    def _check_ready_to_send(self):
        self.ensure_one()
        if self.state != "draft":
            raise UserError(self.env._("Only a draft envelope can be sent."))
        if not self.signer_email or not self.signer_name:
            raise UserError(self.env._("The signer's name and e-mail are required."))
        if bool(self.third_signer_name) != bool(self.third_signer_email):
            raise UserError(
                self.env._(
                    "Give both the name and the e-mail of the third signer, or neither."
                )
            )
        if not self.association_signer_name or not self.association_signer_email:
            raise UserError(
                self.env._(
                    "Our signatory is missing: fill it in here, or set it once on "
                    "the company."
                )
            )

    def action_send(self):
        self.ensure_one()
        self.check_access("write")
        self._check_ready_to_send()

        correlation_token = str(uuid.uuid4())
        # Users cannot write the send log, only this code does.
        attempt = (
            self.env["sign.esignatures.attempt"]
            .sudo()
            .create(
                {
                    "envelope_id": self.id,
                    "correlation_token": correlation_token,
                    "created_by_id": self.env.user.id,
                }
            )
        )

        result = self.env["sign.esignatures.client"].create_contract(self)

        values = {
            "http_status_code": result.get("http_status_code"),
            "responded_at": fields.Datetime.now(),
        }
        if result.get("status") == "accepted":
            attempt.write(
                dict(
                    values,
                    result="success",
                    provider_document_id=result.get("provider_document_id"),
                )
            )
            self.sudo().write(
                {
                    "state": "sent",
                    "document_fingerprint": result.get("document_fingerprint"),
                    "sign_page_url": result.get("sign_page_url") or False,
                    "is_demo": bool(result.get("is_demo")),
                }
            )
        else:
            error_message = result.get("error_message")
            attempt.write(dict(values, result="error", error_message=error_message))
            self.sudo().write({"state": "error", "last_error": error_message})
            self.activity_schedule(
                "mail.mail_activity_data_todo",
                summary=self.env._("Sending for signature failed"),
                note=error_message or "",
                user_id=self.requested_by_id.id,
            )
        return True

    def _get_provider_document_id(self):
        self.ensure_one()
        attempt = self.attempt_ids.filtered("provider_document_id").sorted(
            "id", reverse=True
        )[:1]
        return attempt.provider_document_id

    def _mark_demo(self, is_demo):
        """Record what the provider says. A demo contract never becomes a live
        one, so the mark is never removed."""
        self.ensure_one()
        if is_demo and not self.is_demo:
            self.sudo().is_demo = True

    def _get_document_filename(self):
        self.ensure_one()
        if self.is_demo:
            return self.env._("%s - demo, signed document.pdf", self.name)
        return self.env._("%s - signed document.pdf", self.name)

    def _archive_signed_document(self):
        """Download the final PDF and keep it in Odoo, then publish it. Network
        and provider failures are recorded on the envelope, never raised."""
        self.ensure_one()
        if not self.signed_document_id:
            provider_document_id = self._get_provider_document_id()
            if not provider_document_id:
                self.sudo().archive_error = self.env._(
                    "No contract ID is known for this envelope."
                )
                return
            result = self.env["sign.esignatures.client"].fetch_signed_document(
                provider_document_id
            )
            if result.get("status") != "accepted":
                error_message = result.get("error_message") or self.env._(
                    "Unknown error."
                )
                first_failure = not self.archive_error
                self.sudo().archive_error = error_message
                if first_failure:  # one alert, not one per retry
                    self.activity_schedule(
                        "mail.mail_activity_data_todo",
                        summary=self.env._("Archiving the signed document failed"),
                        note=error_message,
                        user_id=self.requested_by_id.id,
                    )
                return
            self._mark_demo(result.get("is_demo"))
            attachment = (
                self.env["ir.attachment"]
                .sudo()
                .create(
                    {
                        "name": self._get_document_filename(),
                        "type": "binary",
                        "datas": base64.b64encode(result["pdf_bytes"]),
                        "res_model": self._name,
                        "res_id": self.id,
                        "mimetype": "application/pdf",
                    }
                )
            )
            self.sudo().write(
                {"signed_document_id": attachment.id, "archive_error": False}
            )
            self.message_post(
                body=self.env._("Signed document downloaded and archived in Odoo."),
                attachment_ids=[attachment.id],
            )
        self._publish_signed_document()

    def _publish_signed_document(self):
        """Hook for modules copying the archived PDF elsewhere. Must not raise."""
        self.ensure_one()

    @api.model
    def _get_pending_archive_domain(self):
        return [("signed_document_id", "=", False)]

    @api.model
    def _cron_archive_signed_documents(self):
        """Archive signed PDFs outside the webhook request, whose sender gives up
        after a few seconds. Failures are retried at the next run; after
        ARCHIVE_MAX_ATTEMPTS only the button does."""
        pending = self.search(
            Domain("state", "=", "signed")
            & Domain("archive_attempts", "<", ARCHIVE_MAX_ATTEMPTS)
            & Domain(self._get_pending_archive_domain()),
            order="archive_attempts, id",
        )
        for envelope in pending:
            envelope.sudo().archive_attempts += 1
            try:
                with self.env.cr.savepoint():
                    envelope._archive_signed_document()
            except Exception:
                _logger.exception("Archiving abandoned (envelope %s)", envelope.name)
            if not self.env["ir.cron"]._commit_progress(1):
                break

    def action_retry_archive(self):
        self.check_access("write")
        for envelope in self:
            if envelope.state != "signed":
                raise UserError(self.env._("Only a signed envelope can be archived."))
            envelope._archive_signed_document()
        return True

    def action_withdraw(self):
        """Withdraw the contract at the provider, then mark the envelope. If the
        provider refuses or does not answer, nothing changes: the link can still
        be signed and the user has to know it."""
        self.ensure_one()
        self.check_access("write")
        if self.state in TERMINAL_STATES:
            raise UserError(self.env._("This envelope is already closed."))
        provider_document_id = self._get_provider_document_id()
        if provider_document_id:
            result = self.env["sign.esignatures.client"].withdraw_contract(
                provider_document_id
            )
            if result.get("status") != "accepted":
                raise UserError(
                    self.env._(
                        "The contract was not withdrawn at eSignatures.com: the "
                        "signing link is still valid.\n\n%(error)s",
                        error=result.get("error_message"),
                    )
                )
            self.message_post(body=self.env._("Contract withdrawn at eSignatures.com."))
        elif self.state != "draft":
            self.message_post(
                body=self.env._(
                    "No contract ID known: only marked here. Check at "
                    "eSignatures.com that no contract can still be signed."
                )
            )
        self.sudo().state = "withdrawn"
        return True

    @api.model
    def _cron_reconcile_open_envelopes(self):
        """Catch a lost webhook by asking once a day for the open contracts. The
        update follows the same path as a webhook."""
        client = self.env["sign.esignatures.client"]
        event_types = {"signed": "contract-signed", "withdrawn": "contract-withdrawn"}
        for envelope in self.search([("state", "in", ["sent", "partially_signed"])]):
            provider_document_id = envelope._get_provider_document_id()
            if not provider_document_id:
                continue
            result = client.fetch_contract_status(provider_document_id)
            if result.get("status") != "accepted":
                _logger.warning(
                    "Reconciliation of %s: %s",
                    envelope.name,
                    result.get("error_message"),
                )
                continue
            envelope._mark_demo(result.get("is_demo"))
            event_type = event_types.get(result.get("contract_status"))
            if not event_type:
                continue
            self.env["sign.esignatures.event"].process_incoming_event(
                envelope,
                external_event_type=event_type,
                external_event_id=f"reconcile:{provider_document_id}:{event_type}",
                provider_document_id=provider_document_id,
                raw_payload={"source": "reconciliation"},
            )

    def action_view_attempts(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Send attempts"),
            "res_model": "sign.esignatures.attempt",
            "view_mode": "list,form",
            "domain": [("envelope_id", "=", self.id)],
        }

    def action_view_events(self):
        self.ensure_one()
        return {
            "type": "ir.actions.act_window",
            "name": self.env._("Event log"),
            "res_model": "sign.esignatures.event",
            "view_mode": "list,form",
            "domain": [("envelope_id", "=", self.id)],
        }
