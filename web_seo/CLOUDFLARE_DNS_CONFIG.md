# Configuration DNS Cloudflare — ocnp.maghen.org

Ce document décrit la configuration DNS Cloudflare et les secrets GitHub requis
pour que le workflow `deploy.yml` déploie le site sur GitHub Pages et purge le
cache Cloudflare automatiquement à chaque commit.

---

## 1. DNS Cloudflare

Les IPs officielles GitHub Pages sont les suivantes (source : docs.github.com) :

```
185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153
```

### Enregistrements à créer dans Cloudflare (zone `maghen.org`)

| Type  | Nom  | Valeur                        | Proxy        |
|-------|------|-------------------------------|--------------|
| A     | ocnp | 185.199.108.153               | DNS only (gris) |
| A     | ocnp | 185.199.109.153               | DNS only (gris) |
| A     | ocnp | 185.199.110.153               | DNS only (gris) |
| A     | ocnp | 185.199.111.153               | DNS only (gris) |

> **Pourquoi "DNS only" (nuage gris) ?**
> GitHub Pages gère lui-même le certificat TLS via Let's Encrypt. Si le proxy
> Cloudflare est activé (nuage orange), GitHub ne peut pas valider le domaine
> et le certificat ne se génère pas. Laisser le proxy désactivé sur ces
> enregistrements A.

### SSL/TLS Cloudflare

- Mode : **Full** (pas Full Strict, car le certificat est émis par GitHub/Let's Encrypt)
- "Always Use HTTPS" : activé

---

## 2. Commandes CLI `gh` — configuration GitHub Pages

Ces commandes sont à exécuter une seule fois depuis la racine du dépôt cloné.

```bash
# Activer GitHub Pages avec GitHub Actions comme source
gh api \
  --method POST \
  -H "Accept: application/vnd.github+json" \
  /repos/{owner}/{repo}/pages \
  -f source='{"branch":"main","path":"/"}' \
  -f build_type="workflow"

# Définir le domaine personnalisé
gh api \
  --method PUT \
  -H "Accept: application/vnd.github+json" \
  /repos/{owner}/{repo}/pages \
  -f cname="ocnp.maghen.org"
```

Remplacer `{owner}` et `{repo}` par les valeurs réelles, ou utiliser
`$(gh repo view --json owner,name -q '.owner.login + "/" + .name')`.

Vérifier l'état :

```bash
gh api /repos/{owner}/{repo}/pages
```

---

## 3. Secrets GitHub requis par le workflow

Le step "Purge Cloudflare cache" du workflow utilise deux secrets.
Les ajouter dans **Settings → Secrets and variables → Actions** du dépôt.

### Créer le token API Cloudflare

1. Cloudflare Dashboard → **My Profile → API Tokens → Create Token**
2. Utiliser le template **"Edit zone DNS"** ou créer un token personnalisé avec :
   - Permission : **Zone → Cache Purge → Purge**
   - Zone Resources : **Include → Specific zone → maghen.org**
3. Copier le token généré (affiché une seule fois).

### Récupérer le Zone ID

Dans Cloudflare Dashboard → zone `maghen.org` → colonne de droite → **Zone ID**.

### Ajouter les secrets via CLI `gh`

```bash
# Token API Cloudflare (permission Cache Purge sur la zone maghen.org)
gh secret set CLOUDFLARE_API_TOKEN --body "<coller-le-token-ici>"

# Zone ID de maghen.org
gh secret set CLOUDFLARE_ZONE_ID --body "<coller-le-zone-id-ici>"
```

Vérifier que les secrets sont bien enregistrés :

```bash
gh secret list
```

---

## 4. Vérification end-to-end

```bash
# Déclencher le workflow manuellement sans pousser de commit
gh workflow run deploy.yml

# Suivre l'exécution en temps réel
gh run watch

# Consulter les logs du dernier run
gh run view --log
```

Une fois le déploiement réussi, vérifier :

```bash
curl -I https://ocnp.maghen.org
# Attendre : HTTP/2 200 et header "x-github-request-id"
```

---

## 5. Récapitulatif des prérequis

| Élément | Valeur attendue |
|---|---|
| DNS A records | 4 IPs GitHub Pages, proxy désactivé |
| GitHub Pages source | GitHub Actions |
| GitHub Pages custom domain | `ocnp.maghen.org` |
| Secret `CLOUDFLARE_API_TOKEN` | Token avec permission Cache Purge |
| Secret `CLOUDFLARE_ZONE_ID` | Zone ID de `maghen.org` dans Cloudflare |
