# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import json
from unittest.mock import Mock, patch

import requests

from odoo.tests import TransactionCase, tagged

from ..models.hr_applicant import (
    AI_ENABLED_PARAM,
    API_KEY_PARAM,
    INSTRUCTIONS_PARAM,
    SCREENING_ENABLED_PARAM,
)

_MODULE = "odoo.addons.hr_recruitment_ai_screening.models.hr_applicant"
_PDF_CONTENT = b"%PDF-1.4 fake test content"


def _llm_response(content):
    """A service answer read in chunks, as in real life."""
    response = Mock()
    response.raise_for_status.return_value = None
    body = json.dumps({"choices": [{"message": {"content": content}}]}).encode()
    response.iter_content.return_value = [b"\n", body]
    return response


@tagged("-at_install", "post_install")
class TestAiScreening(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        # The assertions read the English source strings, whatever the
        # language of the database.
        cls.env = cls.env(context=dict(cls.env.context, lang="en_US"))
        cls.env["mail.alias.domain"].create(
            {"name": "ours.example.com", "default_from": "notifications"}
        )
        cls.config = cls.env["ir.config_parameter"].sudo()
        cls.config.set_param(AI_ENABLED_PARAM, "1")
        cls.config.set_param(SCREENING_ENABLED_PARAM, "1")
        cls.config.set_param(API_KEY_PARAM, "sk-test-fake")
        cls.config.set_param(INSTRUCTIONS_PARAM, False)

    def setUp(self):
        super().setUp()
        self.env["hr.applicant"].search(
            [("ai_screening_pending", "=", True)]
        ).ai_screening_pending = False

    def _applicant(self, name="Test Applicant", **values):
        values.setdefault(
            "email_from", "{}@example.org".format(name.lower().replace(" ", "."))
        )
        return self.env["hr.applicant"].create(dict(values, partner_name=name))

    def _post_cv(self, applicant, *names):
        applicant.message_post(
            body="Please find my application",
            message_type="email",
            attachments=[(name, _PDF_CONTENT) for name in names or ("cv.pdf",)],
        )

    def _run_cron(self):
        cron = type(self.env["ir.cron"])
        with patch.object(cron, "_commit_progress", return_value=float("inf")):
            self.env["hr.applicant"]._cron_run_ai_screening()

    def _patch_text(self, text="Neutral résumé text.", **kwargs):
        return patch(
            f"{_MODULE}.HrApplicant._extract_cv_text", return_value=text, **kwargs
        )

    def _patch_post(self, **kwargs):
        kwargs.setdefault("return_value", _llm_response("OK"))
        return patch(f"{_MODULE}.requests.post", **kwargs)

    def _last_note(self, applicant):
        return applicant.message_ids.sorted("id")[-1].body

    def test_disabled_queues_nothing(self):
        self.config.set_param(SCREENING_ENABLED_PARAM, "0")
        applicant = self._applicant()
        with self._patch_post() as post:
            self._post_cv(applicant)
            self._run_cron()
        post.assert_not_called()
        self.assertFalse(applicant.ai_screening_pending)
        self.assertFalse(applicant.ai_screening_done)

    def test_without_attachment_nothing_happens(self):
        with self._patch_post() as post:
            applicant = self._applicant()
            self._run_cron()
        post.assert_not_called()
        self.assertFalse(applicant.ai_screening_done)

    def test_identifiers_are_removed_before_the_call(self):
        applicant = self._applicant(
            "Jean Test",
            email_from="jean.test@example.org",
            partner_phone="+447700900123",
        )
        text = (
            "Jean Test — jean.test@example.org — +44 7700 900123\n"
            "Experience: Linux administration, 5 years.\n"
            "Referee: Marie Dupont, former manager, marie.dupont@example.org"
        )
        answer = _llm_response("A relevant profile.")
        with self._patch_text(text), self._patch_post(return_value=answer) as post:
            self._post_cv(applicant)
            post.assert_not_called()  # nothing while the e-mail is received
            self.assertTrue(applicant.ai_screening_pending)
            self._run_cron()
        post.assert_called_once()
        payload = post.call_args.kwargs["json"]
        prompt = payload["messages"][0]["content"]
        self.assertEqual(payload["model"], "openrouter/free")
        for identifier in ("Jean Test", "@example.org", "7700", "Marie Dupont"):
            self.assertNotIn(identifier, prompt)
        self.assertIn("Linux administration", prompt)
        headers = post.call_args.kwargs["headers"]
        self.assertEqual(headers["Authorization"], "Bearer sk-test-fake")
        self.assertFalse(applicant.ai_screening_pending)
        self.assertTrue(applicant.ai_screening_done)
        self.assertIn("A relevant profile.", self._last_note(applicant))

    def test_instructions_are_a_setting(self):
        self.config.set_param(INSTRUCTIONS_PARAM, "Answer in French, 100% sure.")
        applicant = self._applicant()
        with self._patch_text(), self._patch_post() as post:
            self._post_cv(applicant)
            self._run_cron()
        prompt = post.call_args.kwargs["json"]["messages"][0]["content"]
        self.assertTrue(prompt.startswith("Answer in French, 100% sure.\n"))

    def test_failure_leaves_a_note_to_handle_by_hand(self):
        applicant = self._applicant()
        timeout = requests.exceptions.Timeout("timeout")
        with self._patch_text(), self._patch_post(side_effect=timeout):
            self._post_cv(applicant)
            self._run_cron()
        self.assertTrue(applicant.ai_screening_done)
        note = self._last_note(applicant)
        self.assertIn("unavailable", note)
        self.assertIn("too slow", note)

    def test_missing_key_never_calls(self):
        self.config.set_param(API_KEY_PARAM, False)
        applicant = self._applicant()
        with self._patch_text(), self._patch_post() as post:
            self._post_cv(applicant)
            self._run_cron()
        post.assert_not_called()
        self.assertIn("no API key", self._last_note(applicant))

    def test_a_single_attempt_per_application(self):
        applicant = self._applicant()
        with self._patch_text(), self._patch_post() as post:
            self._post_cv(applicant)
            self._run_cron()
            applicant.message_post(body="Follow-up", subtype_xmlid="mail.mt_note")
            self._run_cron()
        post.assert_called_once()

    def test_our_own_notifications_are_never_sent(self):
        applicant = self._applicant(
            "Us", email_from='"Us" <notifications@ours.example.com>'
        )
        with self._patch_post() as post:
            self._post_cv(applicant)
            self.assertFalse(applicant.ai_screening_pending)
            applicant.ai_screening_pending = True  # queued by mistake
            self._run_cron()
        post.assert_not_called()
        self.assertFalse(applicant.ai_screening_pending)

    def _sent_attachment(self, applicant, *names):
        """Name of the file read for the service, or None if nothing is sent."""
        extract = patch(
            f"{_MODULE}.HrApplicant._extract_cv_text",
            autospec=True,
            return_value="Neutral résumé text.",
        )
        with extract as extracted, self._patch_post() as post:
            self._post_cv(applicant, *names)
            self._run_cron()
        return extracted.call_args.args[1].name if post.called else None

    def test_the_resume_is_sent_not_the_first_pdf(self):
        sent = self._sent_attachment(
            self._applicant(), "agreement.pdf", "letter.pdf", "CV_Test.pdf"
        )
        self.assertEqual(sent, "CV_Test.pdf")

    def test_administrative_files_are_never_sent(self):
        applicant = self._applicant()
        sent = self._sent_attachment(
            applicant,
            "Signed contract.pdf",
            "invoice-12.pdf",
            "RIB.pdf",
            "carte d'identité.pdf",
        )
        self.assertIsNone(sent)
        self.assertFalse(applicant.ai_screening_pending)
        self.assertFalse(applicant.ai_screening_done)

    def test_a_neutral_file_name_is_accepted(self):
        sent = self._sent_attachment(self._applicant(), "Ribeiro file.pdf")
        self.assertEqual(sent, "Ribeiro file.pdf")

    def test_the_call_has_a_total_deadline(self):
        applicant = self._applicant()
        with self._patch_text(), patch(f"{_MODULE}.TOTAL_TIMEOUT", -1):
            with self._patch_post(return_value=_llm_response("too late")):
                self._post_cv(applicant)
                self._run_cron()
        self.assertTrue(applicant.ai_screening_done)
        self.assertIn("too slow", self._last_note(applicant))

    def test_rate_limited_stays_pending(self):
        applicant = self._applicant()
        response = _llm_response("")
        response.raise_for_status.side_effect = requests.exceptions.HTTPError(
            response=Mock(status_code=429)
        )
        with self._patch_text(), self._patch_post(return_value=response):
            self._post_cv(applicant)
            before = len(applicant.message_ids)
            self._run_cron()
        self.assertTrue(applicant.ai_screening_pending)
        self.assertFalse(applicant.ai_screening_done)
        self.assertEqual(len(applicant.message_ids), before)

    def test_a_file_only_declared_as_pdf_is_not_an_error(self):
        applicant = self._applicant()
        applicant.message_post(
            body="Please find my application",
            message_type="email",
            attachments=[("cv.pdf", b"PK\x03\x04 a word processor document")],
        )
        with self._patch_post() as post, self.assertNoLogs(_MODULE, level="WARNING"):
            self._run_cron()
        post.assert_not_called()
        self.assertTrue(applicant.ai_screening_done)
        self.assertFalse(applicant.ai_screening_pending)
        self.assertIn("could not be read", self._last_note(applicant))

    def test_a_broken_application_does_not_block_the_queue(self):
        first = self._applicant("First Applicant")
        second = self._applicant("Second Applicant")
        self._post_cv(first)
        self._post_cv(second)
        redact = patch(
            f"{_MODULE}.HrApplicant._redact_cv_text",
            side_effect=[ValueError("unreadable"), "Neutral résumé text."],
        )
        with self._patch_text(), redact, self._patch_post() as post:
            with self.assertLogs(_MODULE, level="ERROR"):
                self._run_cron()
        post.assert_called_once()
        self.assertFalse(first.ai_screening_pending)
        self.assertFalse(second.ai_screening_pending)

    def test_master_switch_off_keeps_the_resume_queued(self):
        self.config.set_param(AI_ENABLED_PARAM, False)
        applicant = self._applicant()
        with self._patch_text(), self._patch_post() as post:
            self._post_cv(applicant)
            before = len(applicant.message_ids)
            self._run_cron()
            post.assert_not_called()
            self.assertTrue(applicant.ai_screening_pending)
            self.assertFalse(applicant.ai_screening_done)
            self.assertEqual(len(applicant.message_ids), before)
            self.config.set_param(AI_ENABLED_PARAM, "1")
            self._run_cron()
        post.assert_called_once()
        self.assertFalse(applicant.ai_screening_pending)

    def test_master_switch_only_opens_on_exactly_one(self):
        # "0" or "False" are non-empty strings: they must not open the switch.
        for value in ("0", "False", "no", "true", False):
            with self.subTest(value=value):
                self.config.set_param(AI_ENABLED_PARAM, value)
                with self._patch_post() as post, self.assertRaises(RuntimeError):
                    self.env["hr.applicant"]._call_llm("test")
                post.assert_not_called()
