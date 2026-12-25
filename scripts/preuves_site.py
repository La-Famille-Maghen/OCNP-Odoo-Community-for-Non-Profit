#!/usr/bin/env python3
"""Transmet au site les résultats de l'essai sur base vierge (page « Où en est chaque fonction »).

Lit ``distribution/resultats-installation.json`` et écrit ``web_seo/src/lib/proofs.json`` : les
chiffres publiés ne sont ainsi jamais saisis à la main. Les phrases destinées au public sont ici ;
un parcours sans phrase fait échouer le script.

Usage (depuis la racine du dépôt) :
    python scripts/preuves_site.py
    python scripts/preuves_site.py --check   # échoue si le site n'est pas à jour
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT = ROOT / "distribution" / "resultats-installation.json"
OUTPUT = ROOT / "web_seo" / "src" / "lib" / "proofs.json"
MONTHS = (
    "janvier février mars avril mai juin juillet août septembre octobre novembre décembre"
).split()

# Début du libellé du scénario -> ce que lit le public.
JOURNEYS = {
    "Adhésion": {
        "title": "Adhésion et cotisation",
        "text": "Une commande de cotisation fait de la personne un membre ; la facture est réglée et "
        "enregistrée au compte des cotisations.",
    },
    "Don": {
        "title": "Don",
        "text": "Un don est facturé, réglé et enregistré au compte des dons.",
    },
    "Don régulier": {
        "title": "Don régulier",
        "text": "Un abonnement de don produit sa facture. Le prélèvement automatique n’est pas essayé.",
    },
    "Relevé bancaire": {
        "title": "Rapprochement bancaire",
        "text": "Une ligne de relevé est rapprochée d’une facture, qui passe à « payée ».",
        "reserve": "Il faut d’abord donner à la personne qui tient les comptes le rôle « Trésorier » : "
        "il n’est attribué à personne, pas même à l’administrateur.",
    },
    "Événement": {
        "title": "Événements",
        "text": "Des inscriptions remplissent les places, puis la présence est notée.",
    },
    "Mission bénévole": {
        "title": "Missions bénévoles",
        "text": "Une mission passe d’une étape à l’autre, jusqu’à « terminée » ; un bénévole sans compte "
        "interne ouvre et modifie celle qu’on lui partage.",
    },
    "Subvention": {
        "title": "Subventions",
        "text": "Un dossier de demande avance jusqu’à « gagné ».",
    },
    "Demande d'aide": {
        "title": "Demandes d’aide",
        "text": "Une demande est ouverte, puis close.",
    },
    "Document": {
        "title": "Documents",
        "text": "Une page modifiée garde ses versions successives.",
    },
}


def build() -> str:
    report = json.loads(REPORT.read_text(encoding="utf-8"))
    if report["sources"] != "commits verrouillés" or "scenarios" not in report:
        sys.exit("Le rapport ne porte pas sur les commits verrouillés avec les scénarios.")
    year, month, day = (int(part) for part in report["date"].split("-"))
    journeys = []
    for result in report["scenarios"]:
        key = result["scenario"].split(" : ")[0]
        public = JOURNEYS.get(key)
        if public is None:
            sys.exit(f"Aucune phrase publique pour le parcours « {key} » : compléter JOURNEYS.")
        status = "echec" if not result["reussi"] else "reserve" if result.get("reserve") else "reussi"
        note = ""
        if status == "reserve":
            note = public.get("reserve") or sys.exit(f"Réserve sans phrase publique : « {key} ».")
        journeys.append({"title": public["title"], "text": public["text"], "status": status, "note": note})
    modules = report["modules"].values()
    data = {
        "date": report["date"],
        # Espaces insécables : la date ne se coupe pas en fin de ligne.
        "dateLabel": "\u00a0".join(("1er" if day == 1 else str(day), MONTHS[month - 1], str(year))),
        "modules": {"installed": sum(m["installe"] is True for m in modules), "total": len(modules)},
        "together": report["ensemble"]["installe"] is True,
        "journeys": journeys,
    }
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="échoue si le site n'est pas à jour")
    args = parser.parse_args()
    text = build()
    if args.check:
        if OUTPUT.is_file() and OUTPUT.read_text(encoding="utf-8") == text:
            return 0
        print(f"périmé : {OUTPUT.relative_to(ROOT)}", file=sys.stderr)
        return 1
    OUTPUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"écrit : {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
