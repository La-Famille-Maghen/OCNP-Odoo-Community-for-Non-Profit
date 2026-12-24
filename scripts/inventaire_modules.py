#!/usr/bin/env python3
"""Matrice des modules qu'OCNP distribue (``docs/compat.md``).

Lit le verrou ``distribution/modules.lock.csv`` (modules de l'OCA et leurs commits), les manifestes
des modules téléchargés dans ``distribution/addons/`` et ceux des modules propres à OCNP dans
``distribution/modules/``. La colonne des tests vient de
``distribution/resultats-installation.json``.

Usage :
    python distribution/recuperer_modules.py      # d'abord : télécharge les modules de l'OCA
    python scripts/inventaire_modules.py          # régénère la matrice
    python scripts/inventaire_modules.py --check  # échoue si la matrice est périmée

    python scripts/inventaire_modules.py --verrou CHEMIN
        # reprend le verrou depuis le catalogue addons.lock.csv d'un autre dépôt Odoo
"""
import argparse
import ast
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "docs" / "compat.md"
LOCK = ROOT / "distribution" / "modules.lock.csv"
ADDONS = ROOT / "distribution" / "addons"
OWN = ROOT / "distribution" / "modules"
REPORT = ROOT / "distribution" / "resultats-installation.json"


def read_lock() -> dict:
    with LOCK.open(encoding="utf-8", newline="") as handle:
        return {row["module"]: row for row in csv.DictReader(handle)}


def manifest(folder: Path) -> dict:
    return ast.literal_eval((folder / "__manifest__.py").read_text(encoding="utf-8"))


def describe(folder: Path, origin: str, repository: str = "", commit: str = "") -> dict:
    meta = manifest(folder)
    return {
        "name": folder.name,
        "origin": origin,
        "version": str(meta.get("version", "")),
        "license": meta.get("license", "non déclarée"),
        "repository": repository,
        "commit": commit[:12],
        "depends": meta.get("depends", []),
    }


def collect() -> list:
    """Modules propres à OCNP, puis modules de l'OCA aux commits du verrou."""
    lock = read_lock()
    marker = ADDONS / ".sources.json"
    fetched = json.loads(marker.read_text(encoding="utf-8")) if marker.is_file() else {}
    if fetched != {name: row["commit"] for name, row in lock.items()}:
        sys.exit(
            "Les modules téléchargés ne correspondent pas au verrou : lancez d'abord "
            "python distribution/recuperer_modules.py"
        )
    own = [describe(path.parent, "OCNP") for path in sorted(OWN.glob("*/__manifest__.py"))]
    oca = [
        describe(ADDONS / name, "OCA", row["repository"], row["commit"])
        for name, row in sorted(lock.items())
    ]
    return own + oca


def license_alerts(modules: list) -> list:
    """Modules non AGPL dépendant (directement ou non) d'un module AGPL."""
    by_name = {m["name"]: m for m in modules}

    def agpl_deps(name, seen):
        found = set()
        for dep in by_name.get(name, {}).get("depends", []):
            if dep in seen or dep not in by_name:
                continue
            seen.add(dep)
            if by_name[dep]["license"].startswith("AGPL"):
                found.add(dep)
            found |= agpl_deps(dep, seen)
        return found

    alerts = []
    for module in modules:
        if module["license"].startswith("AGPL"):
            continue
        deps = agpl_deps(module["name"], set())
        if deps:
            alerts.append((module["name"], module["license"], sorted(deps)))
    return alerts


def test_results() -> dict:
    """Résultats d'installation, seulement s'ils portent sur les commits verrouillés."""
    if not REPORT.is_file():
        return {}
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    if report["sources"] != "commits verrouillés":
        return {}
    day = "/".join(reversed(report["date"].split("-")))
    labels = {True: f"Installé le {day}", False: f"**Échec** le {day}", None: "Non fait"}
    return {name: labels[r["installe"]] for name, r in report["modules"].items()}


def render_markdown(modules: list) -> str:
    results = test_results()
    oca = sum(m["origin"] == "OCA" for m in modules)
    lines = [
        "# Matrice des modules OCNP (Odoo Community 19.0)",
        "",
        "> Fichier **généré** par `scripts/inventaire_modules.py` : ne pas le modifier à la main.",
        ">",
        "> Il recense les modules que la [distribution](../distribution/README.md) installe. La dernière",
        "> colonne porte sur leur **installation** sur une base vierge, pas sur le bon fonctionnement de",
        "> leurs écrans. Les licences du projet sont décrites dans [LICENSES.md](../LICENSES.md).",
        "",
        f"**{len(modules)} modules** ajoutés à Odoo Community : {oca} de l'OCA, "
        f"{len(modules) - oca} propres à OCNP.",
        "",
        "| Module | Origine | Version | Licence | Dépôt amont | Commit | Installation sur base vierge |",
        "|---|---|---|---|---|---|---|",
    ]
    for m in modules:
        lines.append(
            f"| `{m['name']}` | {m['origin']} | {m['version']} | {m['license']} "
            f"| {m['repository'] or '—'} | {('`' + m['commit'] + '`') if m['commit'] else '—'} "
            f"| {results.get(m['name'], 'Non fait')} |"
        )
    lines += ["", "## Cohérence des licences", ""]
    alerts = license_alerts(modules)
    if alerts:
        lines += [
            "Ces modules ne sont pas déclarés AGPL mais dépendent de modules AGPL : l'ensemble combiné",
            "est susceptible d'être soumis à l'AGPL-3.",
            "",
            "| Module | Licence déclarée | Dépendances AGPL |",
            "|---|---|---|",
        ]
        lines += [
            f"| `{name}` | {lic} | {', '.join(f'`{d}`' for d in deps)} |"
            for name, lic, deps in alerts
        ]
    else:
        lines.append("Aucun module non AGPL de cette liste ne dépend d'un module AGPL.")
    return "\n".join(lines) + "\n"


def lock_from(source: Path) -> str:
    """Verrou des modules de l'OCA présents dans un autre dépôt Odoo, à des commits complets."""
    catalogue = source / "addons.lock.csv"
    if not catalogue.is_file():
        sys.exit(f"addons.lock.csv introuvable dans {source}")
    with catalogue.open(encoding="utf-8", newline="") as handle:
        rows = sorted(
            (row["module"], row["repository"], row["commit"])
            for row in csv.DictReader(handle)
            if row["repository"].startswith("OCA/")
            and re.fullmatch(r"[0-9a-f]{40}", row["commit"])
            and any(
                (source / base / row["module"] / "__manifest__.py").is_file()
                for base in ("approved-addons", "vendor/oca")
            )
        )
    if not rows:
        sys.exit(f"aucun module de l'OCA à un commit précis dans {catalogue}")
    return "module,repository,commit\n" + "".join(",".join(row) + "\n" for row in rows)


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="échoue si la matrice est périmée")
    group.add_argument("--verrou", type=Path, help="reprend le verrou depuis un autre dépôt Odoo")
    args = parser.parse_args()

    if args.verrou:
        write(LOCK, lock_from(args.verrou))
        print(
            "Verrou mis à jour. Lancez distribution/recuperer_modules.py, "
            "tester_installation.py, puis ce script sans argument."
        )
        return 0

    modules = collect()
    text = render_markdown(modules)
    if args.check:
        if not MD.is_file() or MD.read_text(encoding="utf-8") != text:
            print(f"périmé : {MD.relative_to(ROOT)}", file=sys.stderr)
            return 1
        return 0
    write(MD, text)
    print(f"{len(modules)} modules inventoriés")
    return 0


if __name__ == "__main__":
    sys.exit(main())
