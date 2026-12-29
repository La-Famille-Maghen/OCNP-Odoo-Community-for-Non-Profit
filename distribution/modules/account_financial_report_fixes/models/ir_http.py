# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).

from odoo import models

# Wrong wording as shipped by account_financial_report, and the right one. A module
# cannot override the translations of another one with its own .po file.
REPAIRED = {
    "Uniquement les ??critures comptabilis??es": (
        "Uniquement les écritures comptabilisées"
    ),
    "Solde de la p??riode": "Solde de la période",
}


class IrHttp(models.AbstractModel):
    _inherit = "ir.http"

    def _get_translations_for_webclient(self, modules, lang):
        translations, lang_params = super()._get_translations_for_webclient(
            modules, lang
        )
        shipped = translations.get("account_financial_report")
        if shipped:
            translations["account_financial_report"] = {
                "messages": tuple(
                    {
                        "id": message["id"],
                        "string": REPAIRED.get(message["string"], message["string"]),
                    }
                    for message in shipped["messages"]
                )
            }
        return translations, lang_params
