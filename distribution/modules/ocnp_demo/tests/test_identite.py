# Copyright 2026 La Famille Maghen
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl).
from odoo.tests import HttpCase, tagged

# Ce que la base d'exemple affiche de La Famille Maghen
# et qui doit disparaître avec sa fiche.
EXEMPLE = [
    "La Famille Maghen",
    "contact@maghen.org",
    "Brueys",
    "57 45 67 69",
    "57456769",
    "Unir pour",
    "situations concr",
]
ASSOCIATION = {
    "name": "Association des Essais",
    "street": "1 rue des Essais",
    "zip": "01000",
    "city": "Essaiville",
    "email": "essais@example.org",
    "phone": "+33 1 00 00 00 00",
    "report_header": "<p>Devise des essais</p>",
}


@tagged("post_install", "-at_install")
class TestIdentite(HttpCase):
    def test_le_site_suit_la_fiche_de_la_societe(self):
        societe = self.env.ref("base.main_company")
        societe.write(ASSOCIATION)
        societe.partner_id.write(
            {
                "website_short_description": "Courte description des essais",
                "website_description": "<p>Longue description des essais</p>",
            }
        )
        self.env.ref("website.default_website").name = ASSOCIATION["name"]

        attendus = [
            "Association des Essais",
            "essais@example.org",
            "1 rue des Essais",
            "Essaiville",
            "+33 1 00 00 00 00",
            "Longue description des essais",
        ]
        for chemin, propres in (
            ("/", ["Devise des essais", "Courte description des essais"]),
            ("/contactus", []),
        ):
            with self.subTest(page=chemin):
                reponse = self.url_open(chemin)
                self.assertEqual(reponse.status_code, 200)
                for texte in attendus + propres:
                    self.assertIn(texte, reponse.text)
                for texte in EXEMPLE:
                    self.assertNotIn(texte, reponse.text)
