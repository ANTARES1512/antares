# ANTARES — A journal of astronomy

Static site. No build step. Two desks.

## Structure
```
index.html                             page d'accueil (dernier article en haut)
about.html                             manifeste, méthode, corrections
why-your-head-is-older-than-your-feet.html   Explained 01
article-the-missing-periods.html             Monograph 01
assets/style.css                       feuille de style unique
assets/hero.jpg                        visuel de une
assets/logo_mark.svg                   emblème
```

## Les deux rubriques
| Desk | Cadence | Format |
|---|---|---|
| **Explained** | 1 par jour | ~900-1 200 mots, une seule idée, une seule mesure qui contredit une évidence |
| **Monographs** | 1 par mois | 1 500-3 000 mots, données interrogées par nous-mêmes, sources primaires |

## Règle d'ordre — LE PLUS RÉCENT EN HAUT
1. Dans la section `#explained`, la carte la plus récente est **la première** du bloc `<div class="grid">`.
2. Idem pour `#monographs`.
3. Le hero de `index.html` pointe **toujours** sur le dernier article paru.
4. Numérotation : `Explained 01, 02, 03…` et `Monograph 01, 02…` **croissante**.
   Le numéro le plus élevé = le plus récent, et il est en haut.

## Ajouter un article
1. Copier `why-your-head-is-older-than-your-feet.html`, renommer, éditer.
2. Ajouter une carte **en premier** dans la bonne section de `index.html`.
3. Mettre à jour le hero si c'est le dernier paru.
4. Uploader sur GitHub (Add file -> Upload files) et commit.

## Deploy
Settings -> Pages -> Deploy from a branch -> main -> / (root).
URL : https://antares1512.github.io/antares/
