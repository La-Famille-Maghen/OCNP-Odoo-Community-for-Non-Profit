"""Essaie le contrôle des secrets dans un dépôt jetable, par de vrais commits.

    python scripts/test_verifier_secrets.py

Les faux secrets sont assemblés à l'exécution : ce fichier n'en contient aucun.
"""

import subprocess
import tempfile
import unittest
from pathlib import Path

CROCHETS = Path(__file__).resolve().parent.parent / ".githooks"
VALEUR = "Zq7!" + "kP9vLm2xT4"
MOT = "pass" + "word"


class CommitAvecCrochet(unittest.TestCase):
    def setUp(self):
        dossier = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(dossier.cleanup)
        self.depot = Path(dossier.name)
        self.git("init", "-q")
        self.git("config", "core.hooksPath", CROCHETS.as_posix())
        self.git("config", "user.name", "Essai")
        self.git("config", "user.email", "essai@example.org")
        self.git("config", "commit.gpgsign", "false")

    def git(self, *arguments):
        return subprocess.run(["git", *arguments], cwd=self.depot, capture_output=True)

    def commiter(self, nom: str, contenu: str):
        chemin = self.depot / nom
        chemin.parent.mkdir(parents=True, exist_ok=True)
        chemin.write_text(contenu, encoding="utf-8")
        self.git("add", "-f", nom)
        resultat = self.git("commit", "-q", "-m", "essai")
        return resultat.returncode, (resultat.stdout + resultat.stderr).decode("utf-8")

    def test_refuse_sans_afficher_la_valeur(self):
        cas = {
            "odoo.conf": f"admin_passwd = {VALEUR}\n",
            "compose.yaml": f"      POSTGRES_{MOT.upper()}: {VALEUR}\n",
            "essai.py": f'{MOT} = "{VALEUR}"\n',
            "donnees.xml": f'<field name="smtp_pass">{VALEUR}</field>\n',
            "guide.md": f"- {MOT} : `{VALEUR}`\n",
            "adresse.txt": f"postgres://odoo:{VALEUR}@db:5432/odoo\n",
            "jeton.ts": f'const x = "gh{"p_"}{"a1" * 18}";\n',
            "cle.txt": "-----BEGIN " + "RSA PRIVATE KEY-----\n",
        }
        for nom, contenu in cas.items():
            with self.subTest(nom):
                code, sortie = self.commiter(nom, contenu)
                self.assertEqual(code, 1, sortie)
                self.assertIn(f"{nom}:1", sortie)
                self.assertNotIn(VALEUR, sortie)
                self.git("rm", "-q", "--cached", nom)

    def test_refuse_un_fichier_au_nom_sensible(self):
        for nom in (".env", "certificats/serveur.pem", "mes-secrets.txt"):
            with self.subTest(nom):
                code, sortie = self.commiter(nom, "contenu\n")
                self.assertEqual(code, 1, sortie)
                self.git("rm", "-q", "--cached", nom)

    def test_accepte_les_emplacements_a_remplir(self):
        contenu = "\n".join(
            [
                f"POSTGRES_{MOT.upper()}=odoo",
                f"ADMIN_{MOT.upper()}=${{ADMIN}}",
                f"SMTP_{MOT.upper()}=<à remplir>",
                f"API_{'TOKEN'}=votre-jeton-ici",
                f"{MOT}: {VALEUR}  # verifier-secrets: ignorer",
            ]
        )
        for nom in (".env.example", "reglages.ini"):
            with self.subTest(nom):
                code, sortie = self.commiter(nom, contenu + "\n")
                self.assertEqual(code, 0, sortie)

    def test_accepte_le_code_ordinaire(self):
        code, sortie = self.commiter(
            "modele.py",
            f'{MOT} = fields.Char()\ntoken_url = "https://example.org/x"\n'
            f'{MOT}_field = "champ_saisie"\nsecretariat = "Bordeaux1"\n'
            f'deps = {{"js-{"tokens"}": "^4.0.0"}}\n',
        )
        self.assertEqual(code, 0, sortie)

    def test_ne_juge_que_les_lignes_ajoutees(self):
        self.git("config", "core.hooksPath", "aucun")
        self.commiter("ancien.ini", f"{MOT} = {VALEUR}\n")
        self.git("config", "core.hooksPath", CROCHETS.as_posix())
        code, sortie = self.commiter("ancien.ini", f"{MOT} = {VALEUR}\nautre = 1\n")
        self.assertEqual(code, 0, sortie)


if __name__ == "__main__":
    unittest.main()
