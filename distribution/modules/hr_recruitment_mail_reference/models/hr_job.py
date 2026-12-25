# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
import difflib
import re
import unicodedata

from odoo import api, fields, models

# A bracketed reference is accepted above this similarity, and only when it is
# clearly ahead of the second best job position.
REFERENCE_MATCH_THRESHOLD = 0.80
REFERENCE_MATCH_MARGIN = 0.15

_BRACKETS_RE = re.compile(r"\[([^\]]+)\]")


def _normalize(value):
    value = unicodedata.normalize("NFKD", value or "")
    value = "".join(c for c in value if not unicodedata.combining(c))
    return re.sub(r"[^A-Z0-9]", "", value.upper())


def _rank(token, jobs, key):
    """Return `[(job, similarity), ...]`, best first."""
    scores = [
        (job, difflib.SequenceMatcher(None, token, _normalize(job[key])).ratio())
        for job in jobs
    ]
    return sorted(scores, key=lambda pair: pair[1], reverse=True)


class HrJob(models.Model):
    _inherit = "hr.job"

    reference_code = fields.Char(
        copy=False,
        help="Stable code of the job position, quoted by applicants, for example "
        "VOLUNTEER-CLOUD-26. An application received by e-mail that quotes it is "
        "linked to this position.",
    )

    _reference_code_uniq = models.Constraint(
        "unique(reference_code)",
        "This reference code is already used by another job position.",
    )

    @api.model
    def _match_reference_from_email(self, subject, body):
        """Find the active job position quoted by an incoming e-mail.

        1. The exact reference of a single job position, anywhere in the subject
           or the body, whatever the punctuation around it.
        2. Failing that, a reference between square brackets close enough to a
           single job position (typing mistakes).

        The similarity with job names is computed for the note left to the
        recruiter only: twin positions ("Intern X" and "Volunteer X") are too
        close for an automatic decision.

        :return: dict with `job` (empty when unsure), `token` (the reference
            read in the message, or None) and `scores`.
        """
        jobs = self.search([("active", "=", True)])
        jobs_with_reference = jobs.filtered("reference_code")

        haystack = _normalize("{} {}".format(subject or "", body or ""))
        exact = jobs_with_reference.filtered(
            lambda job: _normalize(job.reference_code) in haystack
        )
        if len(exact) == 1:
            return {
                "job": exact,
                "token": exact.reference_code,
                "scores": [(exact, 1.0)],
            }

        match = _BRACKETS_RE.search(subject or "") or _BRACKETS_RE.search(body or "")
        token = _normalize(match.group(1)) if match else None

        scores = []
        if token and jobs_with_reference:
            scores = _rank(token, jobs_with_reference, "reference_code")
            best_job, best_score = scores[0]
            second_score = scores[1][1] if len(scores) > 1 else 0.0
            if (
                best_score >= REFERENCE_MATCH_THRESHOLD
                and best_score - second_score >= REFERENCE_MATCH_MARGIN
            ):
                return {"job": best_job, "token": token, "scores": scores}

        return {
            "job": self.browse(),
            "token": token,
            "scores": scores or _rank(_normalize(subject), jobs, "name"),
        }

    def _get_applicant_values(self):
        """Values of an application linked to this job position."""
        self.ensure_one()
        values = {"job_id": self.id}
        if self.department_id:
            values["department_id"] = self.department_id.id
        if self.user_id:
            values["user_id"] = self.user_id.id
        return values
