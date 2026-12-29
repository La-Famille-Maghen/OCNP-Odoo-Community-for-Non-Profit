#!/usr/bin/env python3
"""Télécharge les modules OCA aux commits de modules.lock.csv dans distribution/addons/.

Seuls les dossiers des modules listés sont extraits de chaque dépôt.

    python distribution/recuperer_modules.py
"""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

DIR = Path(__file__).resolve().parent
LOCK = DIR / "modules.lock.csv"
CACHE = DIR / ".cache"
ADDONS = DIR / "addons"
FORMATS = {
    "module": r"[a-z0-9_]+",
    "repository": r"OCA/[A-Za-z0-9._-]+",
    "commit": r"[0-9a-f]{40}",
}


def read_lock() -> list:
    with LOCK.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    for row in rows:
        for column, pattern in FORMATS.items():
            if not re.fullmatch(pattern, row[column]):
                sys.exit(f"{LOCK.name} : valeur inattendue pour {column} : {row[column]!r}")
    return rows


def git(directory: Path, *args: str) -> str:
    command = ["git", "-C", str(directory), "-c", "core.autocrlf=false", "-c", "core.longpaths=true", *args]
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout.strip()


def chemin_long(path: Path) -> str:
    """Sous Windows, ouvre aussi les fichiers dont le chemin dépasse 260 caractères."""
    return f"\\\\?\\{path.resolve()}" if os.name == "nt" else str(path)


def main() -> None:
    rows = read_lock()
    groups = defaultdict(list)
    for row in rows:
        groups[(row["repository"], row["commit"])].append(row["module"])

    # Préparé à côté puis mis en place d'un coup : un téléchargement interrompu laisse l'ancien intact.
    nouveaux = ADDONS.with_name(ADDONS.name + ".partiel")
    if nouveaux.exists():
        shutil.rmtree(chemin_long(nouveaux))
    nouveaux.mkdir()
    for (repository, commit), modules in sorted(groups.items()):
        source = CACHE / f"{repository.replace('/', '_')}_{commit[:12]}"
        if not (source / ".git").is_dir():
            source.mkdir(parents=True, exist_ok=True)
            git(source, "init", "-q")
            git(source, "remote", "add", "origin", f"https://github.com/{repository}.git")
        git(source, "sparse-checkout", "set", *modules)
        git(source, "fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", commit)
        git(source, "checkout", "-q", "-f", "--detach", commit)
        if git(source, "rev-parse", "HEAD") != commit:
            sys.exit(f"{repository} : commit obtenu différent de {commit}")
        # Git peut finir sans erreur en laissant des fichiers non écrits : le module serait à moitié là.
        incomplet = git(source, "status", "--porcelain", "--", *modules)
        if incomplet:
            sys.exit(f"{repository}@{commit[:12]} : fichiers manquants ou modifiés dans {source} :\n{incomplet[:800]}")
        for module in modules:
            if not (source / module / "__manifest__.py").is_file():
                sys.exit(f"{repository}@{commit[:12]} : module {module} introuvable")
            shutil.copytree(chemin_long(source / module), chemin_long(nouveaux / module))
        print(f"{repository}@{commit[:12]} : {', '.join(modules)}")

    # Marque lue par tester_installation.py : ces fichiers viennent bien des commits verrouillés.
    (nouveaux / ".sources.json").write_text(
        json.dumps({row["module"]: row["commit"] for row in rows}, indent=1), encoding="utf-8"
    )
    if ADDONS.exists():
        shutil.rmtree(chemin_long(ADDONS))
    nouveaux.rename(ADDONS)
    print(f"{len(rows)} modules dans {ADDONS}")


if __name__ == "__main__":
    main()
