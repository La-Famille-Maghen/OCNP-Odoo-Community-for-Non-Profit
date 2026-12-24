"""Refuse un commit qui contient un secret : clé, jeton ou mot de passe écrit en clair.

Les valeurs trouvées ne sont jamais affichées : seuls le fichier, la ligne et la nature le sont.

    python scripts/verifier_secrets.py          # ce qui va être commité (utilisé par .githooks)
    python scripts/verifier_secrets.py --tout   # tous les fichiers du dépôt courant, hors ignorés

Une fausse alerte se lève en ajoutant « verifier-secrets: ignorer » sur la ligne.
Le contrôle repose sur des formats connus et sur le nom des champs : il ne voit pas tout.
"""

import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

IGNORER = "verifier-secrets: ignorer"

FORMATS = [
    (nature, re.compile(motif))
    for nature, motif in (
        ("clé privée", r"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----"),
        ("jeton GitHub", r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{22,})"),
        ("clé d'accès AWS", r"\bAKIA[0-9A-Z]{16}\b"),
        ("clé d'API Google", r"\bAIza[0-9A-Za-z_-]{35}"),
        ("clé secrète Stripe", r"\b(?:sk|rk)_(?:live|test)_[0-9A-Za-z]{20,}"),
        ("jeton Slack", r"\bxox[abprs]-[0-9A-Za-z-]{10,}"),
        ("clé SendGrid", r"\bSG\.[A-Za-z0-9_-]{22}\.[A-Za-z0-9_-]{43}"),
        ("clé Brevo", r"\bx(?:key|smtp)sib-[a-f0-9]{64}-[A-Za-z0-9]{16}"),
        ("clé d'un service d'IA", r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{32,}"),
        ("clé secrète Supabase", r"\bsb_secret_[A-Za-z0-9_-]{20,}"),
        ("jeton JWT", r"\beyJ[A-Za-z0-9_-]{10,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
        (
            "empreinte de mot de passe",
            r"\$(?:pbkdf2-sha(?:256|512)\$\d+\$|2[aby]\$\d\d\$|argon2(?:id|i|d)\$v=\d+\$)"
            r"[A-Za-z0-9./+$=,_-]{20,}",
        ),
    )
]

# Un champ dont le nom annonce un secret, suivi d'une valeur.
NOM = (
    r"(?:pass(?:word|wd|phrase)|_pass|pwd|mot[ _]?de[ _]?passe|secret(?!ar)|token"
    r"|api[_-]?key|private[_-]?key|master[_-]?key)[A-Za-z0-9_-]*"
)
DEBUT = rf"(?i){NOM}[\"'`]?\s*(?::|=>|=)\s*"
ENTRE_GUILLEMETS = re.compile(DEBUT + r"(?:\"([^\"\s]+)\"|'([^'\s]+)'|`([^`\s]+)`)")
NUE = re.compile(DEBUT + r"([^\s\"'`#,;]+)")
ADRESSE = re.compile(r"\b[a-z][a-z0-9+.-]*://[^\s/:@\"']+:([^\s/@\"']+)@")
CHAMP_XML = re.compile(
    r"(?i)<field\s+name=\"[^\"]*(?:pass|secret|token|api_?key)[^\"]*\"[^>]*>([^<]+)</field>"
)

CONFIGURATION = {".env", ".conf", ".ini", ".cfg", ".toml", ".properties", ".yml", ".yaml", ".sh", ".ps1", ""}
PROSE = {".md", ".txt", ".rst"}

NOMS_INTERDITS = [
    (nature, re.compile(motif, re.I))
    for nature, motif in (
        (
            "fichier d'environnement",
            r"(^|/)(\.env(\.(?!example$|exemple$|sample$|modele$)[^/]*)?|\.dev\.vars[^/]*)$",
        ),
        ("fichier de clé", r"\.(pem|key|p12|pfx|jks|keystore)$"),
        ("clé SSH", r"(^|/)id_(rsa|dsa|ecdsa|ed25519)$"),
        ("fichier de secrets", r"(^|/)[^/]*secrets?[^/]*\.(txt|json|ya?ml|env|ini)$"),
    )
]


def factice(valeur: str) -> bool:
    """Vrai pour un emplacement à remplir, une variable ou un identifiant, pas pour un secret."""
    if len(valeur) < 6 or valeur.startswith(("$", "{", "<", "%", "[", "(", "/", "./", "http")):
        return True
    if re.fullmatch(r"[*xX.…_-]+", valeur) or re.fullmatch(r"[a-z]+(?:[._-][a-z]+)+", valeur):
        return True
    # Un numéro de version, comme « "js-tokens": "^4.0.0" » dans une liste de dépendances.
    if re.fullmatch(r"[\^~<>=]*v?\d+(\.(\d+|x|\*))+(-[A-Za-z0-9.]+)?", valeur):
        return True
    basse = valeur.lower()
    if basse in {"password", "passwd", "secret", "motdepasse", "undefined"}:
        return True
    marques = ("example", "exemple", "changeme", "a-changer", "à-changer", "votre", "your",
               "dummy", "factice", "placeholder", "remplacer", "environ", "getenv", "${", "{{")
    return any(marque in basse for marque in marques)


def natures(ligne: str, suffixe: str):
    """Ce que la ligne contient de secret, sans jamais renvoyer la valeur."""
    if IGNORER in ligne:
        return
    for nature, motif in FORMATS:
        if motif.search(ligne):
            yield nature
    valeurs = [trouve.group(1) for trouve in ADRESSE.finditer(ligne)]
    valeurs += [trouve.group(1) for trouve in CHAMP_XML.finditer(ligne)]
    valeurs += [next(filter(None, trouve.groups())) for trouve in ENTRE_GUILLEMETS.finditer(ligne)]
    if suffixe in CONFIGURATION | PROSE:
        nues = [trouve.group(1) for trouve in NUE.finditer(ligne)]
        if suffixe in PROSE:
            # Dans un texte, un mot ordinaire n'est pas un mot de passe.
            nues = [v for v in nues if re.search(r"[0-9!@#$%^&*+=]", v) and re.search(r"[A-Za-z]", v)]
        valeurs += nues
    if not all(factice(valeur) for valeur in valeurs):
        yield "mot de passe ou jeton écrit en clair"


def git(*arguments: str) -> bytes:
    return subprocess.run(["git", "--literal-pathspecs", *arguments], capture_output=True, check=True).stdout


def noms(sortie: bytes):
    return [nom.decode("utf-8", "surrogateescape") for nom in sortie.split(b"\0") if nom]


def lignes_ajoutees(nom: str):
    """Numéro et texte des lignes que le commit ajoute à ce fichier."""
    sortie = git("diff", "--cached", "-U0", "--no-color", "--no-ext-diff", "--no-textconv",
                 "--no-renames", "--", nom)
    numero = None
    for ligne in sortie.decode("utf-8", "replace").split("\n"):
        entete = re.match(r"@@ -\S+ \+(\d+)", ligne)
        if entete:
            numero = int(entete.group(1))
        elif numero is not None and ligne.startswith("+"):
            yield numero, ligne[1:]
            numero += 1


def lignes_du_fichier(nom: str):
    chemin = Path(nom)
    if not chemin.is_file():
        return
    contenu = chemin.read_bytes()
    if b"\0" not in contenu[:8000]:
        yield from enumerate(contenu.decode("utf-8", "replace").split("\n"), 1)


def controler(tout: bool):
    if tout:
        liste, lire = noms(git("ls-files", "-co", "--exclude-standard", "-z")), lignes_du_fichier
    else:
        liste = noms(git("diff", "--cached", "--name-only", "--no-renames", "--diff-filter=ACMT", "-z"))
        lire = lignes_ajoutees
    for nom in liste:
        for nature, motif in NOMS_INTERDITS:
            if motif.search(nom):
                yield f"{nom} : {nature}"
        chemin = PurePosixPath(nom)
        # « .env » n'a pas d'extension pour Python : c'est son nom entier.
        suffixe = ".env" if chemin.name.startswith(".env") else chemin.suffix.lower()
        for numero, ligne in lire(nom):
            for nature in natures(ligne, suffixe):
                yield f"{nom}:{numero} : {nature}"


def main() -> int:
    for flux in (sys.stdout, sys.stderr):
        flux.reconfigure(encoding="utf-8", errors="replace")
    ecarts = list(controler("--tout" in sys.argv[1:]))
    for ecart in ecarts:
        print(ecart, file=sys.stderr)
    if ecarts:
        print(
            f"{len(ecarts)} secret(s) possible(s) : commit refusé. Retirez la valeur ; pour une "
            f"fausse alerte, ajoutez « {IGNORER} » sur la ligne.",
            file=sys.stderr,
        )
        return 1
    print("Aucun secret reconnu.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
