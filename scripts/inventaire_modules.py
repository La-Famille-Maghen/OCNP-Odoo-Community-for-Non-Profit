#!/usr/bin/env python3
"""Inventaire des modules Odoo d'OCNP (étape 1 de la feuille de route).

Lit les manifestes d'un dépôt Odoo local (``approved-addons/``, ``vendor/oca/``)
et son catalogue ``addons.lock.csv``, puis génère ``docs/compat.md``, matrice lisible sur GitHub,
et ``distribution/modules.lock.csv``, les modules OCA que la distribution publique installe.
La colonne des tests vient de ``distribution/resultats-installation.json``.

Seules des métadonnées publiables sont exportées (nom, version, licence,
dépendances, dépôt amont, commit). Aucun paramétrage, aucune donnée de base.

Usage :
    python scripts/inventaire_modules.py ../maghen.org
    python scripts/inventaire_modules.py ../maghen.org --check   # CI / revue
"""
import argparse
import ast
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "docs" / "compat.md"
LOCK = ROOT / "distribution" / "modules.lock.csv"
REPORT = ROOT / "distribution" / "resultats-installation.json"


def read_lock(source: Path) -> dict:
    with (source / "addons.lock.csv").open(encoding="utf-8", newline="") as handle:
        return {row["module"]: row for row in csv.DictReader(handle)}


def origin_of(repository: str, name: str, author: str) -> str:
    if name.startswith("maghen_"):
        return "La Famille Maghen"
    if repository.startswith("OCA/"):
        return "OCA"
    # Module maison destiné à l'OCA : pas de préfixe ni encore de dépôt amont.
    if not repository and "La Famille Maghen" in author:
        return "La Famille Maghen"
    return "Tiers gratuit"


def collect(source: Path) -> list:
    lock = read_lock(source)
    modules = []
    for manifest in sorted(source.glob("approved-addons/*/__manifest__.py")) + sorted(
        source.glob("vendor/oca/*/__manifest__.py")
    ):
        name = manifest.parent.name
        meta = ast.literal_eval(manifest.read_text(encoding="utf-8"))
        row = lock.get(name, {})
        repository = row.get("repository", "")
        origin = origin_of(repository, name, str(meta.get("author", "")))
        commit = row.get("commit", "")
        modules.append(
            {
                "name": name,
                "version": str(meta.get("version", "")),
                "license": meta.get("license", "non déclarée"),
                "origin": origin,
                "repository": "" if origin == "La Famille Maghen" else repository,
                # Un vrai SHA seulement : certaines lignes portent une version.
                "commit": commit[:12] if len(commit) == 40 else "",
                "sha": commit if len(commit) == 40 else "",
                "depends": meta.get("depends", []),
                "locked": bool(row),
            }
        )
    return sorted(modules, key=lambda m: (m["origin"], m["name"]))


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


def render_lock(modules: list) -> str:
    rows = sorted(
        (m["name"], m["repository"], m["sha"]) for m in modules if m["origin"] == "OCA" and m["sha"]
    )
    return "module,repository,commit\n" + "".join(",".join(row) + "\n" for row in rows)


def test_results() -> tuple:
    """Résultats d'installation, seulement s'ils portent sur les commits verrouillés."""
    if not REPORT.is_file():
        return {}, ""
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    if report["sources"] != "commits verrouillés":
        return {}, ""
    day = "/".join(reversed(report["date"].split("-")))
    labels = {True: f"Installé le {day}", False: f"**Échec** le {day}", None: "Non fait"}
    return {name: labels[r["installe"]] for name, r in report["modules"].items()}, day


def render_markdown(modules: list) -> str:
    results, day = test_results()
    lines = [
        "# Matrice des modules OCNP (Odoo Community 19.0)",
        "",
        "> Fichier **généré** par `scripts/inventaire_modules.py` : ne pas le modifier à la main.",
        ">",
        "> Il recense les modules présents dans l'instance interne de LFM. La présence d'un module",
        "> **ne prouve pas** qu'il fonctionne sur une base vierge.",
        ">",
        "> La dernière colonne ne porte que sur l'**installation** des modules OCA par",
        "> [`distribution/`](../distribution/README.md), pas sur le bon fonctionnement de leurs écrans.",
        "",
        f"**{len(modules)} modules** hors cœur Odoo.",
        "",
        "| Module | Origine | Version | Licence | Dépôt amont | Commit | Test sur base vierge |",
        "|---|---|---|---|---|---|---|",
    ]
    for m in modules:
        lines.append(
            f"| `{m['name']}` | {m['origin']} | {m['version']} | {m['license']} "
            f"| {m['repository'] or '—'} | {('`' + m['commit'] + '`') if m['commit'] else '—'} "
            f"| {results.get(m['name'], 'Non fait')} |"
        )
    lines += ["", "## Points de licence à faire valider", ""]
    alerts = license_alerts(modules)
    if alerts:
        lines += [
            "Ces modules ne sont pas déclarés AGPL mais dépendent de modules AGPL. L'ensemble combiné",
            "est susceptible d'être soumis à l'AGPL-3 : à confirmer par une personne compétente en droit",
            "avant toute publication.",
            "",
            "| Module | Licence déclarée | Dépendances AGPL |",
            "|---|---|---|",
        ]
        lines += [
            f"| `{name}` | {lic} | {', '.join(f'`{d}`' for d in deps)} |"
            for name, lic, deps in alerts
        ]
    else:
        lines.append("Aucune incohérence détectée automatiquement.")
    unlocked = [m["name"] for m in modules if not m["locked"]]
    if unlocked:
        lines += [
            "",
            "## Modules absents du catalogue verrouillé",
            "",
            "À ajouter dans `addons.lock.csv` pour garantir une construction reproductible :",
            "",
        ]
        lines += [f"- `{name}`" for name in unlocked]
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("source", type=Path, help="dépôt Odoo contenant addons.lock.csv")
    parser.add_argument("--check", action="store_true", help="échoue si la matrice est périmée")
    args = parser.parse_args()

    if not (args.source / "addons.lock.csv").is_file():
        parser.error(f"addons.lock.csv introuvable dans {args.source}")

    modules = collect(args.source)
    if not modules:
        parser.error("aucun manifeste trouvé")

    outputs = {MD: render_markdown(modules), LOCK: render_lock(modules)}
    if args.check:
        stale = [p for p, text in outputs.items() if not p.is_file() or p.read_text(encoding="utf-8") != text]
        for path in stale:
            print(f"périmé : {path.relative_to(ROOT)}", file=sys.stderr)
        return 1 if stale else 0

    for path, text in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(modules)} modules inventoriés")
    return 0


if __name__ == "__main__":
    sys.exit(main())
