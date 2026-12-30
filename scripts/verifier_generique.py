"""Vérifie qu'OCNP reste générique, utilisable par n'importe quelle association.

Le contrôle refuse :
- une adresse sous un domaine maghen qui n'est pas dans la liste des sites publics ci-dessous ;
- un module d'OCNP qui dépend d'un module interne (préfixe maghen_).

Il ne voit pas un service appelé par une adresse saisie dans la configuration : la relecture reste
nécessaire.

    python scripts/verifier_generique.py [racine du dépôt]
"""

import ast
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
# Sites publics que l'on peut citer : des pages à lire, pas des services à appeler.
PUBLICS = {"maghen.org", "maghen.fr", "maghen.eu", "ocnp.maghen.org", "e-photo-id-express.maghen.org"}
# Le site vitrine renvoie aux autres sites de l'association ; la distribution n'en cite aucun.
PUBLICS_DU_SITE = {"lien-social.maghen.org", "afrik-digital.maghen.org"}
# L'adresse d'un service, admise comme simple lien dans le seul pied de page du site. Ce contrôle
# nomme les adresses qu'il admet ailleurs : il est donc excepté pour elles.
SERVICES_LIES = {"accounts.maghen.org"}
EXCEPTIONS = {
    "web_seo/src/components/site-footer.tsx": SERVICES_LIES,
    "scripts/verifier_generique.py": SERVICES_LIES | PUBLICS_DU_SITE,
}
HOTE = re.compile(r"[a-z0-9.-]*maghen\.(?:org|eu|fr)\b", re.I)


def fichiers(depot: Path):
    """Fichiers suivis ou à suivre ; les fichiers ignorés par Git ne sont pas publiés."""
    commande = ["git", "-C", str(depot), "ls-files", "-co", "--exclude-standard", "-z"]
    sortie = subprocess.run(commande, capture_output=True, check=True).stdout
    for nom in sortie.split(b"\0"):
        chemin = depot / nom.decode("utf-8")
        if nom and chemin.is_file():
            yield chemin


def adresses_refusees(racine: Path):
    for depot in (racine, racine / "web_seo"):
        if not (depot / ".git").exists():
            print(f"Non contrôlé, dépôt absent : {depot.name}")
            continue
        for chemin in fichiers(depot):
            nom = chemin.relative_to(racine).as_posix()
            admis = PUBLICS | EXCEPTIONS.get(nom, set()) | (PUBLICS_DU_SITE if depot != racine else set())
            lignes = chemin.read_text(encoding="utf-8", errors="ignore").splitlines()
            for numero, ligne in enumerate(lignes, 1):
                for trouve in HOTE.finditer(ligne):
                    hote = trouve.group(0).lower().lstrip(".-")
                    if hote.removeprefix("www.") not in admis:
                        yield f"{nom}:{numero} : adresse {hote}"


def modules_internes(racine: Path):
    for manifeste in sorted((racine / "distribution" / "modules").glob("*/__manifest__.py")):
        for module in ast.literal_eval(manifeste.read_text(encoding="utf-8")).get("depends", []):
            if module.startswith("maghen_"):
                yield f"{manifeste.relative_to(racine).as_posix()} : dépend de {module}"


def main() -> int:
    racine = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else RACINE
    ecarts = [*adresses_refusees(racine), *modules_internes(racine)]
    for ecart in ecarts:
        print(ecart)
    if ecarts:
        print(f"{len(ecarts)} écart(s) : OCNP ne doit dépendre d'aucun service propre à une association.")
        return 1
    print("Aucune adresse ni dépendance interne trouvée.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
