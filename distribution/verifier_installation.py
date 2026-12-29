#!/usr/bin/env python3
"""Vérifie la distribution sur ce poste. Pour la base vierge, GitHub joue cette même commande.

    python distribution/verifier_installation.py         # tout : base vierge, puis usage réel
    python distribution/verifier_installation.py base    # chaque module, l'ensemble et les tests d'OCNP
    python distribution/verifier_installation.py reel    # le guide d'installation réelle

Il faut Docker avec Compose, Git et Python 3 ; « reel » demande aussi gpg (sous Windows, lancer depuis
Git Bash). Tout se passe dans des projets Docker à part, retirés après une réussite : la base d'essai
« ocnp » et une installation réelle ne sont pas touchées. La partie « base » réécrit
resultats-installation.json.
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

from essayer_exploitation import PROJET as PROJET_REEL
from recuperer_modules import ADDONS, read_lock
from tester_installation import DIR, INIT, OWN

PROJET = "ocnp-verification"
BASE_TESTS = "tests_ocnp"
# Au moins un test joué et aucun en échec. (?<!\d) : « 10 failed » contient « 0 failed ».
BILAN = re.compile(r"(?<!\d)0 failed, 0 error\(s\) of [1-9]\d* tests")


def script(nom: str, *args: str) -> None:
    print(f"--- {nom} {' '.join(args)}", flush=True)
    if subprocess.run([sys.executable, str(DIR / nom), *args]).returncode:
        sys.exit(f"ÉCHEC : {nom}")


def compose(*args: str) -> list:
    return ["docker", "compose", "-p", PROJET, "-f", str(DIR / "compose.yaml"), *args]


def tests_des_modules() -> None:
    """Les tests de tous les modules d'OCNP sur une base neuve : un nouveau n'a rien à déclarer ici."""
    print("--- tests des modules d'OCNP", flush=True)
    subprocess.run(compose("up", "-d", "--wait", "db"), check=True)
    subprocess.run(compose("exec", "-T", "db", "dropdb", "-U", "odoo", "--if-exists", "--force", BASE_TESTS),
                   check=True)
    subprocess.run(compose("run", "--rm", "--no-deps", "-T", "--entrypoint", "bash", "odoo",
                           "-c", INIT, "bash", "FR", BASE_TESTS), check=True)
    modules = sorted(chemin.parent.name for chemin in OWN.glob("*/__manifest__.py"))
    commande = compose("run", "--rm", "--no-deps", "-T", "odoo", "odoo", "-d", BASE_TESTS,
                       "-i", ",".join(modules), "--test-enable",
                       "--test-tags", ",".join(f"/{module}" for module in modules), "--stop-after-init")
    bilan = False
    with subprocess.Popen(commande, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
                          encoding="utf-8", errors="replace") as process:
        for ligne in process.stdout:
            print(ligne, end="", flush=True)
            bilan = bilan or bool(BILAN.search(ligne))
    if process.returncode or not bilan:
        sys.exit("ÉCHEC : tests des modules d'OCNP")


def base_vierge(rapport: Path) -> None:
    # Hérités par les scripts lancés : projet à part, et un port libre choisi par Docker.
    os.environ.update(COMPOSE_PROJECT_NAME=PROJET, OCNP_PORT="0")
    marque = ADDONS / ".sources.json"
    verrou = {ligne["module"]: ligne["commit"] for ligne in read_lock()}
    # Déjà aux commits verrouillés : rien à télécharger de nouveau.
    if not (marque.is_file() and json.loads(marque.read_text(encoding="utf-8")) == verrou):
        script("recuperer_modules.py")
    script("tester_installation.py", "--simultanes", "2", *(["--rapport", str(rapport)] if rapport else []))
    tests_des_modules()
    script("installer_essai.py", "--demo", "--remplacer")
    subprocess.run(compose("down", "--volumes"), check=True)


def usage_reel(port_http: int, port_https: int) -> None:
    script("essayer_exploitation.py", "--port-http", str(port_http), "--port-https", str(port_https))
    # L'essai laisse ses volumes. Il refuse de démarrer s'il en existait : ceux-ci sont les siens.
    subprocess.run(["docker", "compose", "-p", PROJET_REEL, "down", "--volumes"], check=True)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    os.environ["PYTHONIOENCODING"] = "utf-8"
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("partie", nargs="?", choices=["tout", "base", "reel"], default="tout")
    parser.add_argument("--rapport", type=Path, help="écrire aussi le rapport de la base vierge ici")
    parser.add_argument("--port-http", type=int, default=8280, help="pour « reel » (8280 par défaut)")
    parser.add_argument("--port-https", type=int, default=8643, help="pour « reel » (8643 par défaut)")
    args = parser.parse_args()
    if args.partie in ("tout", "base"):
        base_vierge(args.rapport)
    if args.partie in ("tout", "reel"):
        usage_reel(args.port_http, args.port_https)
    print("Vérification réussie.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
