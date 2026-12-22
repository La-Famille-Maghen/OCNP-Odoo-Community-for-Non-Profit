# DNS de ocnp.maghen.org

État vérifié le 22/12/2026 : `ocnp.maghen.org` est un `CNAME` vers
`la-famille-maghen.github.io`, **sans** proxy Cloudflare (nuage gris). Le certificat TLS
est géré par GitHub Pages, HTTPS est forcé.

| Type | Nom | Valeur | Proxy |
|---|---|---|---|
| CNAME | ocnp | la-famille-maghen.github.io | DNS only |

Le domaine personnalisé se règle dans GitHub (Settings → Pages). Sans proxy, Cloudflare ne
met rien en cache : aucune purge n'est nécessaire et les secrets `CLOUDFLARE_API_TOKEN` et
`CLOUDFLARE_ZONE_ID` de ce dépôt ne sont plus utilisés.
