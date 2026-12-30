#!/usr/bin/env python3
"""Installe chaque module sur une base vierge, puis l'ensemble d'un coup.

Sont essayés les modules verrouillés et ceux d'OCNP (dossier modules/). L'ensemble comprend aussi les
modules d'Odoo Community de applications.txt, dans une base réglée sur la France. Le module d'exemple
ocnp_demo n'entre dans l'ensemble qu'avec --demo.

Un module est réussi si Odoo se termine sans erreur et le déclare installé. Cela ne prouve pas
que ses fonctions marchent : seulement qu'il s'installe. Les enchaînements de scenarios.py sont
ensuite joués sur la base qui réunit tout.

    python distribution/recuperer_modules.py
    python distribution/tester_installation.py
    python distribution/tester_installation.py --modules sign_oca,auditlog
    python distribution/tester_installation.py --demo

Le rapport resultats-installation.json n'est écrit que pour un essai complet fait sur les modules
téléchargés par recuperer_modules.py. La base « ocnp_complet » est conservée pour l'essayer.
"""
import argparse
import ast
import csv
import datetime
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DIR = Path(__file__).resolve().parent
LOCK = DIR / "modules.lock.csv"
APPS = DIR / "applications.txt"
SCENARIOS = DIR / "scenarios.py"
REPORT = DIR / "resultats-installation.json"
# Modules d'OCNP, versionnés ici. ocnp_demo est facultatif : il n'entre dans l'ensemble qu'à la demande.
OWN = DIR / "modules"
DEMO = "ocnp_demo"
# Modules de liaison vers une application qu'OCNP n'installe pas : Odoo les ajoute seul (auto_install)
# quand l'association installe cette application. Les demander ici la lui imposerait.
A_LA_DEMANDE = ["auditlog_base_automation"]
# Modules que l'association installe elle-même si elle les veut, jamais ajoutés d'office, même à la
# mise à jour. Les reçus fiscaux : réservés aux organismes qui ont le droit d'en émettre.
FACULTATIFS = ["donation_base", "l10n_fr_association_donation_tax_receipt"]
FULL = "ocnp_complet"
# Crée la base avec son pays avant toute application : le plan comptable et la monnaie en dépendent.
# Les accès à PostgreSQL viennent de l'environnement du conteneur.
INIT = ('odoo db --db_host "$HOST" --db_user "$USER" --db_password "$PASSWORD" '
        'init --language fr_FR --country "$1" "$2"')
# Nom d'import quand il diffère du nom de la bibliothèque.
IMPORTS = {"pdfminer.six": "pdfminer", "python-stdnum": "stdnum"}
LOG = re.compile(r" \d+ (WARNING|ERROR|CRITICAL) \S+ (.*)")
# Dernière ligne d'une trace Python : la cause, que le journal d'Odoo ne reprend pas.
CAUSE = re.compile(r"^(?:[\w.]+(?:Error|Exception)|Exception): .*", re.M)


def compose(*args: str, check: bool = True, stdin: str = None) -> subprocess.CompletedProcess:
    process = subprocess.run(
        ["docker", "compose", "-f", str(DIR / "compose.yaml"), *args],
        input=stdin,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=3600,
    )
    if check and process.returncode:
        sys.exit(f"docker compose {' '.join(args)} a échoué :\n{process.stderr[-3000:]}")
    return process


def in_odoo(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return compose("run", "--rm", "--no-deps", "-T", "odoo", *args, check=check)


def in_db(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return compose("exec", "-T", "db", *args, check=check)


def install(database: str, modules: list, country: str = "") -> dict:
    """Installe les modules sur une base neuve, créée pour le pays donné s'il y en a un."""
    in_db("dropdb", "-U", "odoo", "--if-exists", "--force", database)
    start = time.monotonic()
    if country:
        compose("run", "--rm", "--no-deps", "-T", "--entrypoint", "bash", "odoo",
                "-c", INIT, "bash", country, database)
    process = in_odoo(
        "odoo", "-d", database, "-i", ",".join(modules),
        "--stop-after-init", "--no-http",
        check=False,
    )
    seconds = round(time.monotonic() - start)
    lines = LOG.findall(process.stdout + "\n" + process.stderr)
    errors = [text for level, text in lines if level != "WARNING"]
    warnings = sorted({text for level, text in lines if level == "WARNING"})
    query = "select name from ir_module_module where state = 'installed'"
    result = in_db("psql", "-U", "odoo", "-d", database, "-tAc", query, check=False)
    installed = set(result.stdout.split())
    missing = sorted(set(modules) - installed)
    report = {
        "installe": process.returncode == 0 and not errors and not missing,
        "secondes": seconds,
        "avertissements": len(warnings),
    }
    if warnings:
        report["premiers_avertissements"] = [text[:200] for text in warnings[:3]]
    if not report["installe"]:
        report["non_installes"] = missing
        causes = CAUSE.findall(process.stderr)[-1:]
        report["erreurs"] = [text[:300] for text in causes + errors[:3]] or [process.stderr[-600:]]
    return report


def run_scenarios(database: str) -> list:
    """Joue scenarios.py dans « odoo shell » et relit ses lignes « SCENARIO »."""
    process = compose(
        "run", "--rm", "--no-deps", "-T", "odoo", "odoo", "shell", "-d", database, "--no-http",
        check=False,
        stdin=SCENARIOS.read_text(encoding="utf-8"),
    )
    prefix = "SCENARIO "
    results = [json.loads(line[len(prefix):]) for line in process.stdout.splitlines() if line.startswith(prefix)]
    expected = SCENARIOS.read_text(encoding="utf-8").count('\n@scenario(')
    if len(results) != expected:
        results.append({
            "scenario": "Exécution des scénarios",
            "reussi": False,
            "erreur": f"{len(results)} résultats sur {expected} : {process.stderr[-600:]}",
        })
    return results


def manifest(addons: Path, module: str) -> dict:
    folder = OWN if (OWN / module).is_dir() else addons
    return ast.literal_eval((folder / module / "__manifest__.py").read_text(encoding="utf-8"))


def missing_libraries(addons: Path, modules: list) -> dict:
    """Modules dont une bibliothèque Python manque à l'image utilisée."""
    needed = {}
    for module in modules:
        for spec in manifest(addons, module).get("external_dependencies", {}).get("python", []):
            name = re.split(r"[<>=!~ \[]", spec)[0]
            needed.setdefault(IMPORTS.get(name, name), set()).add(module)
    if not needed:
        return {}
    code = (
        "import importlib,sys\n"
        "for n in sys.argv[1:]:\n"
        "    try: importlib.import_module(n)\n"
        "    except ImportError: print('ABSENT', n)\n"
    )
    out = in_odoo("python3", "-c", code, *sorted(needed)).stdout
    return {
        module: line.split()[1]
        for line in out.splitlines()
        if line.startswith("ABSENT ")
        for module in needed[line.split()[1]]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--addons", type=Path, default=DIR / "addons", help="dossier des modules")
    parser.add_argument("--image", help="image Odoo déjà présente, au lieu de construire la nôtre")
    parser.add_argument("--modules", help="liste séparée par des virgules (sinon tous)")
    parser.add_argument("--pays", default="FR", help="pays de la base d'ensemble (FR par défaut)")
    parser.add_argument("--demo", action="store_true", help=f"ajouter {DEMO} à la base d'ensemble")
    parser.add_argument("--simultanes", type=int, default=3, help="installations en parallèle")
    parser.add_argument("--rapport", type=Path, help="écrire aussi le rapport à cet endroit")
    args = parser.parse_args()

    addons = args.addons.resolve()
    with LOCK.open(encoding="utf-8", newline="") as handle:
        lock = {row["module"]: row["commit"] for row in csv.DictReader(handle)}
    own = sorted(path.parent.name for path in OWN.glob("*/__manifest__.py"))
    modules = args.modules.split(",") if args.modules else sorted(lock) + own
    if args.demo and DEMO not in modules:
        modules.append(DEMO)
    absent = [m for m in modules if m not in own and not (addons / m / "__manifest__.py").is_file()]
    if absent:
        sys.exit(f"Modules absents de {addons} : {', '.join(absent)}. Lancer recuperer_modules.py.")
    marker = addons / ".sources.json"
    locked = marker.is_file() and json.loads(marker.read_text(encoding="utf-8")) == lock

    os.environ["OCNP_ADDONS"] = addons.as_posix()
    if args.image:
        os.environ["OCNP_IMAGE"] = args.image
    else:
        compose("build", "odoo")
    compose("up", "-d", "--wait", "db")

    skipped = missing_libraries(addons, modules)
    tested = [m for m in modules if m not in skipped]
    version = in_odoo("python3", "-c", "import odoo.release as r; print(r.version)").stdout.strip()
    print(f"Odoo {version} ; {len(tested)} modules à tester ; sources : "
          + ("commits verrouillés" if locked else "copie locale, commits non vérifiés"))

    def one(module: str):
        database = f"essai_{module}"[:63]
        report = install(database, [module])
        in_db("dropdb", "-U", "odoo", "--if-exists", "--force", database)
        print(f"{'ok   ' if report['installe'] else 'ÉCHEC'} {module} ({report['secondes']} s)", flush=True)
        return module, report

    with ThreadPoolExecutor(max_workers=args.simultanes) as pool:
        results = dict(pool.map(one, tested))
    for module, library in skipped.items():
        results[module] = {"installe": None, "raison": f"bibliothèque {library} absente de l'image"}

    # Un essai partiel n'ajoute pas les applications : il reste rapide.
    lines = APPS.read_text(encoding="utf-8").splitlines()
    apps = [] if args.modules else [x.strip() for x in lines if x.strip() and not x.startswith("#")]
    print("Installation de l'ensemble…", flush=True)
    # Un module en échec seul est écarté : il masquerait le résultat de tous les autres.
    broken = [m for m in tested if not results[m]["installe"]]
    left_out = list(broken)
    if not args.modules:
        left_out += A_LA_DEMANDE + FACULTATIFS + ([] if args.demo else [DEMO])
    together = install(FULL, [m for m in tested if m not in left_out] + apps, args.pays)
    together["pays"] = args.pays
    together["modules_odoo_ajoutes"] = len(apps)
    together["modules_ecartes"] = broken
    print(f"{'ok   ' if together['installe'] else 'ÉCHEC'} ensemble ({together['secondes']} s)")

    scenarios = []
    if together["installe"] and not args.modules:
        print("Scénarios d'usage…", flush=True)
        scenarios = run_scenarios(FULL)
        for item in scenarios:
            state = "ÉCHEC  " if not item["reussi"] else "RÉSERVE" if "reserve" in item else "ok     "
            note = item.get("erreur") or item.get("reserve")
            print(f"{state} {item['scenario']}" + (f" : {note}" if note else ""))

    report = {
        "date": datetime.date.today().isoformat(),
        "odoo": version,
        "sources": "commits verrouillés" if locked else "copie locale",
        "modules": dict(sorted(results.items())),
        "ensemble": together,
        "scenarios": scenarios,
    }
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.rapport:
        args.rapport.write_text(text, encoding="utf-8", newline="\n")
    if locked and not args.modules and not args.demo and args.pays == "FR":
        REPORT.write_text(text, encoding="utf-8", newline="\n")
        print(f"Rapport : {REPORT}")

    failures = [m for m, r in results.items() if r["installe"] is False]
    print(f"Réussis {sum(r['installe'] is True for r in results.values())} ; échecs {len(failures)} "
          f"{failures} ; non testés {len(skipped)} {sorted(skipped)}")
    broken_scenarios = sum(not item["reussi"] for item in scenarios)
    if scenarios:
        print(f"Scénarios réussis {len(scenarios) - broken_scenarios} sur {len(scenarios)}, "
              f"dont {sum('reserve' in item for item in scenarios)} avec réserve")
    return 1 if failures or not together["installe"] or broken_scenarios else 0


if __name__ == "__main__":
    sys.exit(main())
