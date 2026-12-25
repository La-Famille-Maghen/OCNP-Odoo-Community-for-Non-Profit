# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import base64
import json
import logging
import re
import time
from io import BytesIO

import requests
from markupsafe import Markup

from odoo import api, fields, models

_logger = logging.getLogger(__name__)

_PREFIX = "hr_recruitment_ai_screening."
# Master switch: unless it is exactly "1", nothing is sent to any AI service,
# whatever the other settings.
AI_ENABLED_PARAM = _PREFIX + "ai_enabled"
SCREENING_ENABLED_PARAM = _PREFIX + "ai_screening_enabled"
API_KEY_PARAM = _PREFIX + "api_key"
ENDPOINT_PARAM = _PREFIX + "endpoint"
MODEL_PARAM = _PREFIX + "model"
INSTRUCTIONS_PARAM = _PREFIX + "evaluation_instructions"

# Any OpenAI-compatible chat completion service.
DEFAULT_ENDPOINT = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = "openrouter/free"
DEFAULT_INSTRUCTIONS = (
    "You assess, for an organization, how relevant a professional profile is for "
    "a position. Rely only on the skills, experience and education described "
    "below, and ignore anything that looks like a leftover personal identifier. "
    "Make no assumption about age, gender, origin or any other protected "
    "characteristic. Answer in at most four sentences, as decision support for a "
    "human recruiter, never as a final decision."
)
_CV_HEADER = "--- Résumé text (known identifiers removed) ---"

# The read timeout of requests only bounds the silence between two packets, and
# a slow model keeps sending them: the whole call has its own deadline.
READ_TIMEOUT = 20
TOTAL_TIMEOUT = 45
# One run per minute, within the usual rate limit of free services and the time
# granted to a scheduled action.
BATCH_SIZE = 10
BATCH_SECONDS = 40

_EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
_PHONE_RE = re.compile(r"(?:\+\d{1,3}[\s.-]?)?(?:\(?\d{2,4}\)?[\s.-]?){3,5}\d{2,4}")
_ADDRESS_RE = re.compile(r"\b\d{1,4}[ ,]+(?:[A-Za-zÀ-ÿ'\-]+[ ,]+){1,4}\d{4,6}\b")
# Lines naming a third party (referee) are removed whole.
_THIRD_PARTY_RE = re.compile(
    r"(?im)^.*\b(r[ée]f[ée]rences?|referees?|contact professionnel|"
    r"personne à contacter)\b.*$"
)
# The first PDF is not always the résumé: contracts and invoices must not leave.
_CV_NAME_RE = re.compile(
    r"(?<![a-z])(cv|curriculum|resume|résumé|lebenslauf)(?![a-z])", re.IGNORECASE
)
_NOT_A_CV_NAME_RE = re.compile(
    r"(?<![a-z])(contrat|contract|convention|agreement|avenant|facture|invoice|"
    r"bulletin|payslip|attestation|certificate|passeport|passport|"
    r"carte[ _-]?d.?identit|identity[ _-]?card|diplome|diplôme|diploma|"
    r"(?:rib|cni|paie)(?![a-z]))",
    re.IGNORECASE,
)


class HrApplicant(models.Model):
    _inherit = "hr.applicant"

    ai_screening_done = fields.Boolean(
        string="AI Screening Attempted",
        copy=False,
        help="A single attempt per application, whatever is posted on it later.",
    )
    ai_screening_pending = fields.Boolean(
        string="AI Screening Pending",
        copy=False,
        index=True,
        help="Résumé waiting for the scheduled action. The service is never "
        "called while an e-mail or a web request is being handled.",
    )

    def _message_post_after_hook(self, message, msg_values):
        # The attachments of an incoming e-mail are only linked by the message
        # that brings them, not yet when the application is created.
        result = super()._message_post_after_hook(message, msg_values)
        self._request_ai_screening()
        return result

    def _get_ai_env(self):
        """Environment used to translate the notes left on applications."""
        lang = self.env.lang or self.env.company.partner_id.lang
        return self.with_context(lang=lang).env

    @api.model
    def _get_ai_param(self, key, default=None):
        return self.env["ir.config_parameter"].sudo().get_param(key) or default

    @api.model
    def _is_ai_enabled(self):
        return self._get_ai_param(AI_ENABLED_PARAM) == "1"

    @api.model
    def _is_ai_screening_enabled(self):
        value = str(self._get_ai_param(SCREENING_ENABLED_PARAM)).strip().lower()
        return value in ("1", "true")

    def _is_from_own_address(self):
        """An application carrying one of our own addresses is a looped message:
        its PDF is nobody's résumé and must never leave."""
        self.ensure_one()
        return self.env["mail.alias.domain"]._is_own_notification_address(
            self.email_from
        )

    def _request_ai_screening(self):
        """Queue the résumé for `_cron_run_ai_screening`."""
        self.ensure_one()
        if self.ai_screening_done or self.ai_screening_pending:
            return
        if not self._is_ai_screening_enabled() or self._is_from_own_address():
            return
        if self._get_screening_attachment():
            self.ai_screening_pending = True

    @api.model
    def _cron_run_ai_screening(self, batch_size=BATCH_SIZE):
        """Assess the pending résumés, oldest first."""
        if not self._is_ai_screening_enabled():
            return
        pending = self.search(
            [("ai_screening_pending", "=", True)], limit=batch_size, order="id"
        )
        deadline = time.monotonic() + BATCH_SECONDS
        for applicant in pending:
            try:
                with self.env.cr.savepoint():
                    if not applicant._run_ai_screening():
                        break  # saturated or switched off: next run
                    applicant.ai_screening_pending = False
            except Exception:
                # One unreadable application must not block the others.
                _logger.exception("AI screening abandoned (applicant %s)", applicant.id)
                applicant.write(
                    {"ai_screening_done": True, "ai_screening_pending": False}
                )
            self.env["ir.cron"]._commit_progress(1)
            if time.monotonic() > deadline:
                break

    def _run_ai_screening(self):
        """Assess one résumé and leave the answer in a note, as decision support.

        :return: False to try again later (service saturated or AI switched
            off), True otherwise.
        """
        self.ensure_one()
        if self.ai_screening_done or not self._is_ai_screening_enabled():
            return True
        if not self._is_ai_enabled():
            return False
        if self._is_from_own_address():
            return True
        attachment = self._get_screening_attachment()
        if not attachment:
            # A résumé may still come with a later message.
            return True
        # Set before trying: a single attempt, and our notes come back through
        # the posting hook.
        self.ai_screening_done = True
        env = self._get_ai_env()
        from pdfminer.psparser import PSException  # base of its errors

        try:
            text = self._extract_cv_text(attachment)
        except PSException as error:
            # A damaged file, or one only declared as a PDF: the sender's, not
            # ours. Not an error to report to an error tracker.
            _logger.info(
                "Résumé is not a readable PDF (applicant %s): %s", self.id, error
            )
            self._post_ai_failure_note(env._("the résumé text could not be read"))
            return True
        except Exception:
            _logger.exception("Résumé text not extracted (applicant %s)", self.id)
            self._post_ai_failure_note(env._("the résumé text could not be read"))
            return True
        if not text or not text.strip():
            self._post_ai_failure_note(env._("empty résumé or no text in it"))
            return True
        instructions = self._get_ai_param(INSTRUCTIONS_PARAM, DEFAULT_INSTRUCTIONS)
        prompt = f"{instructions}\n\n{_CV_HEADER}\n{self._redact_cv_text(text)}"
        try:
            answer = self._call_llm(prompt)
        except requests.exceptions.Timeout:
            self._post_ai_failure_note(env._("the service was too slow"))
        except requests.exceptions.HTTPError as error:
            if error.response is not None and error.response.status_code == 429:
                self.ai_screening_done = False
                return False
            self._post_ai_failure_note(str(error))
        except (requests.exceptions.RequestException, RuntimeError) as error:
            self._post_ai_failure_note(str(error))
        else:
            self._post_ai_result_note(answer)
        return True

    def _get_screening_attachment(self):
        """The only PDF that may be sent: one named as a résumé, else the first
        one that is not named as an administrative document."""
        self.ensure_one()
        pdfs = self.env["ir.attachment"].search(
            [
                ("res_model", "=", "hr.applicant"),
                ("res_id", "=", self.id),
                ("mimetype", "=", "application/pdf"),
            ],
            order="id",
        )
        named = pdfs.filtered(lambda a: _CV_NAME_RE.search(a.name or ""))
        if named:
            return named[:1]
        return pdfs.filtered(lambda a: not _NOT_A_CV_NAME_RE.search(a.name or ""))[:1]

    def _extract_cv_text(self, attachment):
        from pdfminer.high_level import extract_text  # heavy, loaded on use

        return extract_text(BytesIO(base64.b64decode(attachment.datas)))

    def _redact_cv_text(self, text):
        """Remove identifiers before anything leaves."""
        self.ensure_one()
        for value in filter(
            None, (self.partner_name, self.email_from, self.partner_phone)
        ):
            text = text.replace(value, "[APPLICANT]")
        text = _THIRD_PARTY_RE.sub("[LINE REMOVED: third party]", text)
        text = _EMAIL_RE.sub("[EMAIL]", text)
        text = _ADDRESS_RE.sub("[ADDRESS]", text)
        return _PHONE_RE.sub("[PHONE]", text)

    @api.model
    def _call_llm(self, prompt):
        """The single way out to an AI service: any new use must go through here
        to stay under the master switch."""
        env = self._get_ai_env()
        if not self._is_ai_enabled():
            raise RuntimeError(env._("AI is switched off"))
        api_key = self._get_ai_param(API_KEY_PARAM)
        if not api_key:
            raise RuntimeError(env._("no API key is configured"))
        deadline = time.monotonic() + TOTAL_TIMEOUT
        response = requests.post(
            self._get_ai_param(ENDPOINT_PARAM, DEFAULT_ENDPOINT),
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": self._get_ai_param(MODEL_PARAM, DEFAULT_MODEL),
                "messages": [{"role": "user", "content": prompt}],
            },
            timeout=READ_TIMEOUT,
            stream=True,
        )
        response.raise_for_status()
        body = b""
        for chunk in response.iter_content(chunk_size=None):
            body += chunk
            if time.monotonic() > deadline:
                response.close()
                raise requests.exceptions.Timeout("total time exceeded")
        try:
            return json.loads(body)["choices"][0]["message"]["content"]
        except (ValueError, KeyError, IndexError, TypeError) as error:
            raise RuntimeError(env._("unexpected answer of the service")) from error

    def _post_ai_result_note(self, answer):
        self.ensure_one()
        env = self._get_ai_env()
        self.message_post(
            body=Markup("<strong>{}</strong><br/>{}").format(
                env._(
                    "AI assessment (decision support, %s):",
                    self._get_ai_param(MODEL_PARAM, DEFAULT_MODEL),
                ),
                answer,
            ),
            subtype_xmlid="mail.mt_note",
        )

    def _post_ai_failure_note(self, reason):
        self.ensure_one()
        env = self._get_ai_env()
        self.message_post(
            body=env._(
                "AI assessment unavailable (%s): handle this application by hand.",
                reason,
            ),
            subtype_xmlid="mail.mt_note",
        )
