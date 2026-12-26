# Ammonites : gisements, tailles, photos

Recherche du 25 décembre 2026. « PBDB » = Paleobiology Database. Coordonnées actuelles, en degrés.
« Ammonites » est pris au sens large : au sens strict, les plus anciennes sont des ammonoïdes. Ce sont des étapes, pas une lignée directe.
Positions anciennes : service GPlates, modèle PALEOMAP. Contrôle sur le gisement de Zguilma : même résultat qu'avant.

## Gisements et tailles

- **Erbenoceras advolvens** : Filon Douze, Tafilalt, Maroc (30.95, -4.05), PBDB 91749, calcaire à Erbenoceras, Zlichovien, plateau au large. Diamètre maximal 156,2 mm et coquilles déroulées plus fragiles : [Klug 2007](https://www.app.pan.pl/archive/published/app52/app52-749.pdf) (le spécimen mesuré vient de Ouidane Chebbi, même région).
- **Goniatites crenistria** : région de Bowland, Angleterre (53.96, -2.55 : centre de la région, approximatif). Spécimen de référence étiqueté « Bolland », jusqu'à 70 mm : [Korn et Ebbighausen 2025](https://zenodo.org/records/15309846). Âge −340 à −330 Ma (Asbien à Brigantien, PBDB). Milieu : études des schistes de Bowland, pas de l'espèce.
- **Paratirolites kittli** : mont Baghuk, Iran (31.567, 52.444), PBDB 223111, Changhsingien, 254,14 à 251,9 Ma. Calcaire rougeâtre, mer profonde, oxygénée, presque sans lumière : Fossil Record 24 (2021) et [Korn et al. 2021](https://zenodo.org/records/5711330). Survie de quelques groupes puis diversification rapide : Acta Palaeontologica Polonica 58 (app.2011.0054), Brayard 2015.
- **Ceratites nodosus** : Gottwollshausen, Allemagne (49.12, 9.70), PBDB 66100, Ladinien, 241,5 à 237 Ma, position notée incertaine. Tailles : 12,8 cm (photo H. Zell), 14 cm (photo D. Descouens), 17 cm (musée de Münster, westfalen.museum-digital.de, objet 1563, qui donne ≈ 229 Ma).
- **Asteroceras obtusum** : Charmouth et Lyme Regis, PBDB 227267, Sinémurien, 199,5 à 192,9 Ma. Taille estimée d'après des spécimens en vente : aucune source scientifique trouvée.
- **Turrilites costatus** : Rouen (49.44, 1.10 : la ville, carrière inconnue), Cénomanien moyen. 11 cm : une seule source (Wikipédia). Enroulement à gauche : genre décrit ainsi, et conforme à la photo « Turrilites costatus (1) - pht.jpg ».
- **Hoploscaphites constrictus** : craie de Meerssen, Maastricht, PBDB 82496. 31 à 51 mm, présent jusqu'à la limite Crétacé-Paléogène, peut-être juste après : [Machalski 2005](https://www.app.pan.pl/archive/published/app50/app50-653.pdf).
- **Grandes coquilles vides de Lyme Regis** : certaines ammonites de Monmouth Beach dépassent 50 cm (ukfossils.co.uk). Celles de la vitrine font environ 18 à 52 cm et reprennent la forme d'Asteroceras, sans être cette espèce.

## Modèles 3D

Forme de la coquille d'après les fossiles. Supposés pour les sept : nombre et forme des bras, yeux, couleurs, sens de la nage.
L'animal qui rentre dans sa coquille : appuyé par une [étude de 2021](https://www.imperial.ac.uk/news/232464/rare-jurassic-fossil-reveals-never-before-seen-ammonite/) sur un fossile du Jurassique.
Scripts Blender : `outils-3d/ammo_commun.py` (commun), un fichier par espèce, et `coquille.py` (coquille vide). Mouvement : `3d/ammonite.js`.

## Photos (Wikimedia Commons)

| espèce | image | fichier | auteur | licence |
|---|---|---|---|---|
| Erbenoceras | fossile | [Atavistic Algorithms](https://commons.wikimedia.org/wiki/File:Atavistic_Algorithms_(9565941465).jpg) : Maroc, Emsien, espèce non nommée | Steve Jurvetson | CC BY 2.0 |
| Goniatites | fossile | [Glyphioceras crenistria](https://commons.wikimedia.org/wiki/File:Glyphioceras_crenistria_Carbonifero.jpg) : ancien nom | Ghedo | CC BY-SA 4.0 |
| Paratirolites | fossile | [Figure 30](https://commons.wikimedia.org/wiki/File:Paratirolites_kittli_(10.5852-ejt.2021.776.1559)_Figure_30.png) : recadrée, lettre effacée | Korn et al. | CC BY 4.0 |
| Ceratites | fossile | [MHNT](https://commons.wikimedia.org/wiki/File:Ceratites_nodosus_MHNT.PAL.CEP.2001.105.jpg) | Didier Descouens | CC BY-SA 4.0 |
| Asteroceras | fossile | [Museum Wales](https://commons.wikimedia.org/wiki/File:Amgueddfa_Cymru_-_Asteroceras_obtusum_-_212687.jpeg) | Amgueddfa Cymru | CC BY-SA 4.0 |
| Asteroceras | reconstitution | [Asteroceras BW](https://commons.wikimedia.org/wiki/File:Asteroceras_BW.jpg) | Nobu Tamura | CC BY 3.0 |
| Turrilites | fossile | [Turrilitidae](https://commons.wikimedia.org/wiki/File:Turrilitidae_-_Turrilites_costatus.JPG) | Hectonichus | CC BY-SA 3.0 |
| Hoploscaphites | fossile | [Hoploscaphites ammonite](https://commons.wikimedia.org/wiki/File:Hoploscaphites_ammonite.jpg) : genre, Dakota du Sud | DanielCD | CC BY-SA 3.0 |
| Hoploscaphites | reconstitution | [Hoploscaphites restoration](https://commons.wikimedia.org/wiki/File:Hoploscaphites_restoration.jpg) | El fosilmaníaco | CC BY-SA 4.0 |

Reconstitutions d'Erbenoceras, Goniatites, Paratirolites, Ceratites et Turrilites : images de nos propres modèles 3D, faites avec `outils-3d/reconstitution.py`. Aucun droit extérieur.
