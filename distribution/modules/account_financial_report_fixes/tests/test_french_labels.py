# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests.common import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestFrenchLabels(TransactionCase):
    def test_no_damaged_label_is_sent_to_the_browser(self):
        translations, _params = self.env["ir.http"]._get_translations_for_webclient(
            ["account_financial_report"], "fr_FR"
        )
        strings = [
            message["string"]
            for message in translations["account_financial_report"]["messages"]
        ]
        self.assertIn("Uniquement les écritures comptabilisées", strings)
        self.assertIn("Solde de la période", strings)
        self.assertFalse([string for string in strings if "??" in string])

    def test_labels_left_in_english_have_their_french(self):
        translations, _params = self.env["ir.http"]._get_translations_for_webclient(
            ["account_financial_report_fixes"], "fr_FR"
        )
        french = {
            message["id"]: message["string"]
            for message in translations["account_financial_report_fixes"]["messages"]
        }
        self.assertEqual(french["Ending Balance"], "Solde final")
