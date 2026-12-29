# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests.common import HttpCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestPortalList(HttpCase):
    def test_filters_and_sorting_are_in_french(self):
        self.env["res.lang"]._activate_lang("fr_FR")
        password = "signer-list-password"
        new_test_user(
            self.env,
            login="signer_list",
            password=password,
            groups="base.group_portal",
            lang="fr_FR",
        )
        self.authenticate("signer_list", password)
        page = self.url_open("/my/sign_requests").text
        for label in ("Toutes", "Envoyées", "Les plus récentes", "Les plus anciennes"):
            self.assertIn(label, page)
