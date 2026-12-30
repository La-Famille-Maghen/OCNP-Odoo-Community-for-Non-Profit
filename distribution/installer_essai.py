#!/usr/bin/env python3
"""Crée la base d'essai « ocnp_complet » avec tous les modules, sans jouer les tests.

    python distribution/recuperer_modules.py
    python distribution/installer_essai.py          # base réglée sur la France
    python distribution/installer_essai.py --demo   # avec l'association d'exemple

Une base existante n'est jamais effacée, sauf avec --remplacer. Ce n'est pas une installation de
production : voir docs/guides/installation.md.
"""
import argparse
import csv
import http.cookiejar
import sys
import time
import urllib.request

from tester_installation import (A_LA_DEMANDE, APPS, DEMO, DIR, FACULTATIFS, FULL, LOCK, OWN, compose, in_db,
                                 install)


def modules_a_installer(demo: bool) -> list:
    """Modules verrouillés, modules d'OCNP et applications d'Odoo Community de applications.txt."""
    with LOCK.open(encoding="utf-8", newline="") as handle:
        verrou = sorted(row["module"] for row in csv.DictReader(handle))
    absents = [m for m in verrou if not (DIR / "addons" / m / "__manifest__.py").is_file()]
    if absents:
        sys.exit("Modules non téléchargés. Lancer d'abord : python distribution/recuperer_modules.py")
    propres = sorted(path.parent.name for path in OWN.glob("*/__manifest__.py"))
    lignes = APPS.read_text(encoding="utf-8").splitlines()
    applications = [x.strip() for x in lignes if x.strip() and not x.startswith("#")]
    ecartes = {*A_LA_DEMANDE, *FACULTATIFS} if demo else {*A_LA_DEMANDE, *FACULTATIFS, DEMO}
    return [m for m in verrou + propres if m not in ecartes] + applications


def base_existe() -> bool:
    requete = f"select 1 from pg_database where datname = '{FULL}'"
    return in_db("psql", "-U", "odoo", "-d", "postgres", "-tAc", requete).stdout.strip() == "1"


def serveur_pret(adresse: str, delai: int = 300) -> str:
    """Attend que la page de connexion réponde. Renvoie "" si oui, sinon la dernière erreur.

    Le serveur n'écoute pas dès son démarrage. Les cookies sont gardés : quand il contient plusieurs
    bases, Odoo redirige d'abord en posant celui qui désigne la base demandée.
    """
    cookies = urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar())
    ouvrir = urllib.request.build_opener(urllib.request.ProxyHandler({}), cookies).open
    fin = time.monotonic() + delai
    erreur = "délai dépassé"
    while time.monotonic() < fin:
        try:
            with ouvrir(adresse, timeout=delai):
                return ""
        except OSError as exception:
            erreur = str(exception)
            time.sleep(2)
    return erreur


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--demo", action="store_true", help="ajouter l'association d'exemple")
    parser.add_argument("--pays", default="FR", help="pays de la base (code à deux lettres, FR par défaut)")
    parser.add_argument("--remplacer", action="store_true", help=f"effacer la base {FULL} existante")
    args = parser.parse_args()

    modules = modules_a_installer(args.demo)
    print("Préparation de l'image…", flush=True)
    compose("build", "odoo")
    compose("up", "-d", "--wait", "db")
    if base_existe() and not args.remplacer:
        sys.exit(
            f"La base {FULL} existe déjà : rien n'a été changé.\n"
            "Pour l'ouvrir : docker compose -f distribution/compose.yaml up -d\n"
            "Pour l'effacer avec tout ce qui y a été saisi et recommencer : ajoutez --remplacer"
        )

    # Le serveur ne doit pas tourner pendant l'installation : il garderait l'ancienne liste des modules.
    compose("stop", "odoo")
    print("Installation de la base (quelques minutes)…", flush=True)
    rapport = install(FULL, modules, args.pays)
    if not rapport["installe"]:
        print("L'installation a échoué :")
        print("\n".join(rapport["erreurs"]))
        return 1
    compose("up", "-d", "odoo")
    port = compose("port", "odoo", "8069").stdout.strip().rsplit(":", 1)[-1]
    print(f"Base créée en {rapport['secondes']} s. Démarrage du serveur…", flush=True)
    erreur = serveur_pret(f"http://127.0.0.1:{port}/web/login?db={FULL}")
    if erreur:
        print(f"Le serveur ne répond pas : {erreur}")
        print("Détails : docker compose -f distribution/compose.yaml logs odoo")
        return 1
    print(f"Prêt. Ouvrez http://localhost:{port}/web?db={FULL} (identifiant admin, mot de passe admin).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
