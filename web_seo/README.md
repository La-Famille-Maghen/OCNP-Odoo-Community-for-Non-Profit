# Mini-site OCNP (Jekyll)

Site public : <https://ocnp.maghen.org>

```bash
bundle install
bundle exec jekyll serve            # http://localhost:4000
bundle exec jekyll build
python ../scripts/verifier_site.py _site
```

| Fichier | Rôle |
|---|---|
| `_data/besoins.yml` | Périmètre fonctionnel et état de chaque besoin (modifier ici) |
| `_data/modules.json` | **Généré** par `scripts/inventaire_modules.py`, ne pas modifier |
| `_layouts/default.html` | En-tête, pied de page, métadonnées, CSP |
| `assets/` | Feuille de style, script du diagnostic, polices et images |

Déploiement : `.github/workflows/deploy.yml` à chaque poussée sur `main`.

Règles : aucun traceur, aucune ressource tierce, aucune fonction annoncée comme disponible
sans preuve. GitHub Pages ignore les en-têtes HTTP personnalisés : la CSP est posée en
balise `<meta>` (donc pas de `style=""` ni de script en ligne).
