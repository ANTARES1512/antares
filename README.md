# ANTARES — site statique

Journal d'astronomie. Trois pages publiques + un article par explication.

## Contenu du dossier

| Fichier | Rôle |
|---|---|
| `index.html` | accueil : hero (dernier article), index daté, méthode |
| `why-your-head-is-older-than-your-feet.html` | Explained 02 — Relativity (26 nov 2026) |
| `article-the-missing-periods.html` | Explained 01 — Variable stars (25 nov 2026) |
| `ten-kilometres-of-error-per-day.html` | Explained 03 — Navigation (26 nov 2026) |
| `about.html` | à propos, méthode, corrections |
| `assets/style.css` | la charte, en copie (les pages embarquent la même CSS en ligne) |
| `assets/logo_mark.svg`, `logo_full.svg`, `logo_profile.png`, `logo_wordmark.png` | identité |
| `.nojekyll` | empêche GitHub Pages d'ignorer certains fichiers |

## Déploiement

1. Déposer le contenu du zip à la racine du dépôt (pas le zip).
2. Settings → Pages → Source : `Deploy from a branch` → `main` → `/ (root)`.
3. URL : `https://<compte>.github.io/<depot>/`.

## Charte (v2, 26 nov 2026)

- Fond `#05060A`, papier `#F4EFE3`, or `#C8A24A`, rouille `#C1440E`.
- Fraunces (titres) · Source Serif 4 (texte) · IBM Plex Mono (métatdonnées) · Inter (interface).
- Gabarit article : entête pleine largeur, corps en 70 caractères, sommaire collant en marge,
  sections numérotées, tableaux défilants, sources en fin d'article.
- Responsive : 1 colonne sous 940 px, tableaux en défilement horizontal, cibles tactiles ≥ 44 px.
- Aucun traqueur, aucun cookie, aucune police chargée en local (Google Fonts avec repli système).

## Ajouter un article

Les pages sont générées par `site_build.py` (gabarit + extraction du texte des articles).
Pour un nouvel article : copier la structure d'une page existante, mettre à jour le bloc
`.idx` de `index.html` (numéro, rubrique, date, temps de lecture) et le `Vol./No.` de l'entête.
