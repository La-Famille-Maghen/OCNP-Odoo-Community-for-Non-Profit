from dateutil.relativedelta import relativedelta
from psycopg2 import IntegrityError

from odoo import fields
from odoo.tests.common import TransactionCase, tagged
from odoo.tools import mute_logger

from .common import EsignaturesCase

PAYLOAD = {"status": "signer-signed", "data": {"mobile": "+44 7700 900000"}}


@tagged("post_install", "-at_install")
class TestPayloadRetention(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def _event(self, envelope, months_ago):
        return self.env["sign.esignatures.event"].create(
            {
                "envelope_id": envelope.id,
                "external_event_type": "signer-signed",
                "external_event_id": f"{envelope.id}-{months_ago}",
                "signer_email": "volunteer@example.org",
                "received_at": fields.Datetime.now()
                - relativedelta(months=months_ago),
                "processing_result": "applied",
                "raw_payload": PAYLOAD,
            }
        )

    def _purge(self):
        self.env["sign.esignatures.event"]._gc_raw_payloads()
        self.env.invalidate_all()

    def test_twelve_months_by_default(self):
        envelope = self._envelope()
        old = self._event(envelope, 13)
        recent = self._event(envelope, 11)
        self._purge()
        self.assertFalse(old.raw_payload)
        self.assertEqual(recent.raw_payload, PAYLOAD)
        # The event stays, and so does what identifies it.
        self.assertEqual(old.external_event_type, "signer-signed")
        self.assertEqual(old.signer_email, "volunteer@example.org")
        self.assertEqual(old.processing_result, "applied")

    def test_zero_keeps_the_messages(self):
        self.env.company.esignature_payload_retention_months = 0
        event = self._event(self._envelope(), 120)
        self._purge()
        self.assertEqual(event.raw_payload, PAYLOAD)

    def test_retention_of_each_company(self):
        other = self.env["res.company"].create(
            {"name": "Other", "esignature_payload_retention_months": 24}
        )
        mine = self._event(self._envelope(), 13)
        theirs = self._event(self._envelope(company_id=other.id), 13)
        self._purge()
        self.assertFalse(mine.raw_payload)
        self.assertEqual(theirs.raw_payload, PAYLOAD)

    def test_archived_envelope_is_purged_too(self):
        envelope = self._envelope()
        event = self._event(envelope, 13)
        envelope.active = False
        self._purge()
        self.assertFalse(event.raw_payload)

    def test_negative_retention_is_refused(self):
        with self.assertRaises(IntegrityError), mute_logger("odoo.sql_db"):
            self.env.company.esignature_payload_retention_months = -1
            self.env.flush_all()

    def test_part_of_the_daily_cleanup(self):
        model = type(self.env["sign.esignatures.event"])
        self.assertTrue(getattr(model._gc_raw_payloads, "_autovacuum", False))
