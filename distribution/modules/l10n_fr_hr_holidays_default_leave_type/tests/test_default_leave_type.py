# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo.tests import Form, TransactionCase, tagged

from ..hooks import post_init_hook


@tagged("post_install", "-at_install")
class TestDefaultLeaveType(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.paid_time_off = cls.env.ref("hr_holidays.leave_type_paid_time_off")

    def _company(self, country):
        return self.env["res.company"].create(
            {
                "name": f"Test association {country}",
                "country_id": self.env.ref(f"base.{country}").id,
            }
        )

    def test_empty_french_company_is_filled(self):
        company = self._company("fr")
        self.assertFalse(company.l10n_fr_reference_leave_type)
        post_init_hook(self.env)
        self.assertEqual(company.l10n_fr_reference_leave_type, self.paid_time_off)

    def test_existing_choice_is_kept(self):
        company = self._company("fr")
        other = self.env["hr.leave.type"].create(
            {"name": "Other paid leave", "requires_allocation": False}
        )
        company.l10n_fr_reference_leave_type = other
        post_init_hook(self.env)
        self.assertEqual(company.l10n_fr_reference_leave_type, other)

    def test_foreign_company_is_untouched(self):
        company = self._company("be")
        post_init_hook(self.env)
        self.assertFalse(company.l10n_fr_reference_leave_type)

    def test_settings_can_be_saved_after_the_preset(self):
        company = self._company("fr")
        self.env.user.company_ids |= company
        settings = self.env["res.config.settings"].with_company(company)
        # The very symptom: if Odoo stops requiring the field, this module can go.
        with self.assertRaisesRegex(AssertionError, "l10n_fr_reference_leave_type"):
            Form(settings).save()
        post_init_hook(self.env)
        Form(settings).save()
