"""Signale les modules verrouillés dont le code a changé chez l'OCA depuis leur verrouillage.

Un commit verrouillé ne reçoit aucun correctif : ce contrôle dit quels modules relire avant de
déplacer leur verrou dans distribution/modules.lock.csv. Il ne télécharge et ne modifie rien.

    python scripts/veille_verrou.py

Les traductions et la documentation sont ignorées. L'API publique de GitHub suffit ; la variable
d'environnement GITHUB_TOKEN, facultative, relève sa limite d'appels.
"""

import csv
import http.client
import json
import os
import re
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

VERROU = Path(__file__).resolve().parent.parent / "distribution" / "modules.lock.csv"
BRANCHE = "19.0"
SANS_EFFET = re.compile(r"(^|/)(i18n|readme|static/description)/|\.po$|\.pot$|README\.rst$")
# L'API ne donne pas plus de fichiers que cela pour une comparaison.
LIMITE_FICHIERS = 300


def interroger(chemin: str):
    requete = urllib.request.Request(
        f"https://api.github.com/repos/{chemin}",
        headers={"Accept": "application/vnd.github+json", "User-Agent": "ocnp-veille-verrou"},
    )
    jeton = os.environ.get("GITHUB_TOKEN")
    if jeton:
        requete.add_header("Authorization", f"Bearer {jeton}")
    for essai in range(3):
        try:
            with urllib.request.urlopen(requete, timeout=60) as reponse:
                return json.load(reponse)
        except http.client.IncompleteRead:
            # Réponse coupée en route : les grosses comparaisons le font parfois.
            if essai == 2:
                raise


def utiles(commits: list) -> list:
    """Premières lignes des commits, sans les fusions, les robots ni les traductions."""
    lignes = (c["commit"]["message"].splitlines()[0] for c in commits)
    return [t for t in lignes if not t.startswith(("Merge ", "[BOT]", "[UPD]"))
            and not re.match(r"(Translated|Added translation|Update translation) ", t)]


def nouveautes(depot: str, commit: str, modules: list):
    """(module, titres des commits) pour chaque module dont le code a changé."""
    comparaison = interroger(f"{depot}/compare/{commit}...{BRANCHE}")
    fichiers = [f["filename"] for f in comparaison.get("files", [])]
    for module in modules:
        if len(fichiers) < LIMITE_FICHIERS:
            if not any(f.startswith(f"{module}/") and not SANS_EFFET.search(f) for f in fichiers):
                continue
            # L'usage de l'OCA nomme le module dans le titre : « [FIX] module: … ».
            nom = re.compile(rf"(?<![a-z0-9_]){re.escape(module)}(?![a-z0-9_])")
            titres = [t for t in utiles(comparaison["commits"]) if nom.search(t)]
        else:
            # Comparaison tronquée : demander l'historique du seul dossier du module.
            depuis = comparaison["base_commit"]["commit"]["committer"]["date"]
            historique = interroger(
                f"{depot}/commits?sha={BRANCHE}&path={module}&since={depuis}&per_page=100"
            )
            titres = utiles([c for c in historique if c["sha"] != commit])
            if not titres:
                continue
        yield module, titres


def main() -> int:
    groupes = defaultdict(list)
    with VERROU.open(encoding="utf-8", newline="") as fichier:
        for ligne in csv.DictReader(fichier):
            groupes[(ligne["repository"], ligne["commit"])].append(ligne["module"])

    modifies = controles = 0
    for (depot, commit), modules in sorted(groupes.items()):
        try:
            trouves = list(nouveautes(depot, commit, modules))
        except (OSError, http.client.HTTPException) as erreur:
            print(f"Non contrôlé : {depot} ({erreur})", file=sys.stderr)
            continue
        controles += len(modules)
        for module, titres in trouves:
            modifies += 1
            print(f"{module} ({depot}), depuis {commit[:12]} :")
            for titre in titres:
                print(f"    {titre}")
            print(f"    https://github.com/{depot}/compare/{commit[:12]}...{BRANCHE}")

    total = sum(len(m) for m in groupes.values())
    print(f"{controles} modules contrôlés sur {total}, {modifies} avec du code modifié chez l'OCA.")
    # Un module non contrôlé ne doit pas passer pour à jour.
    return 0 if controles == total else 1


if __name__ == "__main__":
    sys.exit(main())
