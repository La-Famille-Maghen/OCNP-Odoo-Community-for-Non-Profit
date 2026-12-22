#!/usr/bin/env python3
"""Contrôle du site généré : liens internes, métadonnées, ressources tierces, restes de copie."""
import re
import sys
from pathlib import Path

FORBIDDEN = re.compile(r"e-?photo[ -]?id|posthog|supabase", re.IGNORECASE)


def main(site: Path) -> int:
    errors, titles = [], {}
    pages = sorted(site.rglob("*.html"))
    if not pages:
        errors.append(f"aucune page dans {site}")

    for page in pages:
        html = page.read_text(encoding="utf-8")
        rel = page.relative_to(site).as_posix()

        title = re.search(r"<title>(.*?)</title>", html, re.S)
        if not title or not title.group(1).strip():
            errors.append(f"{rel} : titre manquant")
        elif title.group(1) in titles:
            errors.append(f"{rel} : titre identique à {titles[title.group(1)]}")
        else:
            titles[title.group(1)] = rel
        if not re.search(r'<meta name="description" content="[^"]{10,}', html):
            errors.append(f"{rel} : description manquante")

        for link in re.findall(r'(?:href|src)="(/[^"#?]*)', html):
            target = site / link.lstrip("/")
            if link.endswith("/"):
                target = target / "index.html"
            if not target.is_file():
                errors.append(f"{rel} : lien interne cassé {link}")

        if re.search(r'<(?:script|img)[^>]+src="https?://', html):
            errors.append(f"{rel} : ressource tierce chargée")
        # La CSP interdit tout style ou script en ligne.
        if re.search(r'\sstyle="|<script(?![^>]*(?:src=|ld\+json))[^>]*>', html):
            errors.append(f"{rel} : style ou script en ligne")
        if FORBIDDEN.search(html):
            errors.append(f"{rel} : reste de la copie e-PhotoID")

    for error in errors:
        print(error, file=sys.stderr)
    print(f"{len(pages)} pages contrôlées, {len(errors)} erreur(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else "web_seo/_site")))
