from psycopg2 import IntegrityError

from odoo.tests.common import TransactionCase, tagged
from odoo.tools import mute_logger

from .common import EsignaturesCase


@tagged("post_install", "-at_install")
class TestTemplate(EsignaturesCase, TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._setup_esignatures_data()

    def _values(self, template, **vals):
        fields_values, missing = template._get_placeholder_values(
            self._envelope(**vals)
        )
        return {
            item["placeholder_key"]: item["replace_with_text"]
            for item in fields_values
        }, missing

    def test_fixed_text_and_optional_empty_value(self):
        template = self.env["sign.esignatures.template"].create(
            {
                "name": "Other",
                "provider_template_id": "other",
                "field_ids": [
                    (
                        0,
                        0,
                        {
                            "placeholder_key": "city",
                            "source": "fixed",
                            "fixed_value": "Springfield",
                        },
                    ),
                    (0, 0, {"placeholder_key": "phone", "source": "signer_phone"}),
                ],
            }
        )
        values, missing = self._values(template, signer_phone=False)
        self.assertEqual(values, {"city": "Springfield", "phone": ""})
        self.assertFalse(missing)

    def test_required_fixed_text_is_named_by_its_placeholder(self):
        template = self.env["sign.esignatures.template"].create(
            {
                "name": "Other",
                "provider_template_id": "other",
                "field_ids": [
                    (
                        0,
                        0,
                        {
                            "placeholder_key": "reference",
                            "source": "fixed",
                            "required": True,
                        },
                    )
                ],
            }
        )
        __, missing = self._values(template)
        self.assertEqual(missing, ["reference"])

    def test_a_placeholder_appears_once(self):
        with self.assertRaises(IntegrityError), mute_logger("odoo.sql_db"):
            self.template.write(
                {"field_ids": [(0, 0, {"placeholder_key": "volunteer_name"})]}
            )
