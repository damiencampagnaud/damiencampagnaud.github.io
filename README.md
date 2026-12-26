# damiencampagnaud.github.io
Créations Genially et ressources en SVT — site Jekyll (thème Cayman) publié par GitHub Pages.

## Ajouter du contenu

- **Un Genially** : créer `_genially/<nom>.md` (copier un fichier existant).
  Champs : `title`, `niveau` (doit figurer dans `niveaux` de `_config.yml`), `image`,
  `genially_url`, `pdf_files` (liste `name` / `url`).
- **Une publication** : créer `_publications/<nom>.md`.
  Champs : `title`, `year` (ex. `"2026/2027"`), `date` (`AAAA-MM-JJ`), `image`, `links` (optionnel).
  La plus récente s'affiche « à la une » sur l'accueil ; une nouvelle année apparaît
  automatiquement sur la page Publications.
- Images dans `assets/images/`, PDF dans `assets/pdf/` (noms sans accents ni espaces).

## Structure

| Fichier | Rôle |
|---|---|
| `_layouts/default.html` | En-tête, navigation, pied de page |
| `_layouts/item.html` | Page individuelle d'un Genially / d'une publication |
| `_includes/publication-card.html` | Carte de publication (accueil + Publications) |
| `_includes/genially-card.html` | Carte Genially (Ressources) |
| `_includes/item-buttons.html` | Boutons Genially / PDF / liens |
| `_includes/search.html` | Barre de recherche (lunr) |
| `assets/css/main.css` | Tout le CSS du site |
| `assets/js/main.js` | Dépliage des cartes, recherche, copie des e-mails |
| `search-*.json` | Index de recherche générés par Jekyll |

## Le voyage des continents (activité interactive)

Dossier `voyage-des-continents/`, page autonome sans dépendance, servie telle quelle par Jekyll
à l'adresse `/voyage-des-continents/`.

- **Modifier les textes, les quiz ou les énigmes** : `contenu.js` uniquement.
- **Mode enseignant** (toutes les étapes ouvertes, énigmes facultatives) : ajouter `#prof` à la fin de l'adresse.
- **Ajouter une image manquante** : déposer `especes/<nom>-f.webp` (fossile) ou `-r.webp` (reconstitution),
  puis remplacer `sansF: true` / `sansR: true` par le crédit `cf: "…"` / `cr: "…"` dans `contenu.js`.
- **Remplacer l'image d'un écosystème** : déposer l'image dans `milieux/` (16/9, idéalement 1600 x 900),
  puis modifier `image` et `credit` dans le bloc `ecosysteme` de l'étape, dans `contenu.js`.
- **Déplacer une vignette** : `GEO.bulles` à la fin de `geo.js` (position à l'époque, puis aujourd'hui, repère 1200 x 600).
- `films/` : animation des continents dans les deux sens. Si on change l'âge d'une étape, il faut la recalculer.
- `geo.js` est généré (positions des gisements et contours, modèle de plaques PALEOMAP).

## Droits

© 2026 Damien Campagnaud. Tous droits réservés : aucune copie, modification ou republication sans autorisation écrite.
Les contenus d'autres auteurs (images, vidéos, sons, polices…) gardent leur propre licence. Détails dans [LICENSE](LICENSE).
