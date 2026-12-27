# Système Damien Campagnaud

Les règles communes à toutes les activités de SVT. La version vivante, avec les composants qui fonctionnent, est dans `guide/index.html`.

Public : élèves de collège sur les ordinateurs de la salle ou un téléphone, et des collègues qui projettent. Tout doit se lire du fond de la classe et s'utiliser sans explication.

## Deux étages

**La maison** ne change jamais : logo, bleu et vert, police de lecture, boutons, quiz, tuiles, fenêtres, frise, sources.

**L'univers** appartient à chaque jeu et tient dans un seul fichier, `univers.css` (ou `da/…css` pour Le voyage des continents) :

1. la couleur du chapitre : `--p` et la couleur du texte posé dessus, `--pt` ;
2. une police de titre, pas deux ;
3. la scène : carte, coupe, paysage, préparation microscopique ;
4. un détail que seul ce jeu possède.

Si un réglage sert à deux jeux, il monte dans `systeme.css`. S'il ne sert qu'à un, il reste dans son univers.

## Fichiers

| Fichier | Rôle |
|---|---|
| `systeme.css` | Espacements, tailles, composants |
| `themes/strates.css` | Couleurs, police, arrondis, logo, figurés de roches |
| `icones.css` | Icônes Lucide, chargées par `systeme.css` |
| `logos/` | Symbole, version avec le nom (`-nom`), icône d'onglet (`-favicon`) |
| `polices/` | Polices hébergées ici : rien ne part vers Google |
| `../modele/` | Activité jouable à copier pour en commencer une nouvelle |

## Couleurs

On écrit toujours un rôle, jamais un code : `var(--accent)`, pas `#0B5D3B`.

| Rôle | Usage |
|---|---|
| `--fond`, `--carte`, `--creux`, `--champ` | Page, bloc ou fenêtre, zone en retrait, champ et réponse |
| `--encre`, `--doux` | Texte, texte secondaire |
| `--accent`, `--sur-accent` | L'action principale et son texte |
| `--ok`, `--essai`, `--alerte` (et `-fond`) | Juste, à revoir, problème |
| `--p`, `--pt` | Chapitre en cours |

Les périodes géologiques gardent les couleurs de la charte stratigraphique internationale dans tous les thèmes. Texte foncé dessus, sauf sur le Trias. Tout texte atteint un contraste de 4,5 pour 1.

## Textes

Tailles `--t1` (14 px, légendes) à `--t7`. Le texte courant fait 16 px au moins. On tutoie l'élève. Pas de majuscules pour insister, pas d'émoji, pas de point à la fin d'un bouton.

## Composants

| Classe | Règle |
|---|---|
| `.btn`, `.btn.blanc`, `.btn.discret` | Un seul bouton plein par écran |
| `.etape` | Deux gros boutons pour avancer et reculer. La destination est écrite dessus |
| `.frise` | `--de` et `--l` en pourcentage. `.verticale` : le plus ancien en bas |
| `.surface`, `dialog` | Bloc clair, fenêtre |
| `.rep` + `.retour` | Réponses, puis une phrase qui dit quoi regarder |
| `.tuiles` > `.tuile` | Choisir, ranger, associer. `.pris`, `.juste` |
| `.lettres`, `.progression`, `.album` | Ce que l'élève a gagné |
| `.etiquette`, `.alerte`, `.vide-etat`, `.vignette` | Niveau et durée, problème, rien à montrer, activité dans une liste |

Tout ce qui se touche fait 44 px au moins, et se fait aussi au clavier.

## Règles de sciences

- Une échelle est vraie, ou l'image porte la mention « pas à l'échelle ».
- Chaque nombre a son unité, une virgule décimale et un vrai signe moins : −2,5 Ma.
- Noms latins en italique : *Tiktaalik roseae*.
- Auteur et licence sous chaque image.
- Une couleur n'est jamais la seule information.

## Mouvement

`--vite` pour un survol, `--lent` pour une apparition, toujours avec `--courbe`. Un mouvement montre quelque chose : un continent qui dérive, un magma qui monte. Rien ne tourne en boucle à côté d'un texte. Le réglage « réduire les animations » de l'ordinateur est respecté.

## À éviter

Dégradé, ombre colorée, bordure épaisse sur un seul côté, texte sur une image chargée, plus de deux polices, deux boutons pleins côte à côte.

## Vitrines en 3D

Un clic sur la carte d'un écosystème ouvre une vitrine. Moteur et décors : `voyage-des-continents/3d/milieux3d.js`. Une vitrine montre seulement des animaux trouvés sur le même site et de la même époque.

- Tailles vraies : 1 unité vaut 1 cm sous la mer, 1 m sur terre. L'échelle est gravée sur le socle.
- Chaque animal a un modèle `.glb`, un repère cliquable et un bouton en bas, utilisable au clavier.
- Le cartel reprend les textes de `contenu.js`. Il dit que les couleurs sont supposées.
- Sans 3D sur l'ordinateur, l'illustration s'affiche à la place.

Dans une vitrine : garder le clic enfoncé fait tourner autour de l'animal choisi, un clic à côté ou Échap revient à la vue d'ensemble, un clic sur l'animal rejoue son geste. Un arbre placé entre l'œil et l'animal s'efface.

Pour un grand animal, la méthode qui donne le meilleur résultat : une planche anatomique de profil (générée avec Creator, puis vérifiée), posée sur une grille en mètres ; `outils-3d/sculpte2.py` sculpte le volume sur ce contour et y projette la peau.

## Globe

`voyage-des-continents/3d/globe3d.js` enroule les planisphères (projection de Mollweide) sur une sphère par le calcul inverse : aucun continent n'est redessiné. Les gisements gardent la latitude et la longitude du modèle PALEOMAP, contrôlées avec GPlates (0,2° d'écart au plus). Avant −300 Ma, la longitude est une estimation : le dire quand on en parle.

## Couleur des périodes

Le nom d'une période s'écrit dans sa couleur officielle (`--pc`), éclaircie seulement si le contraste sur le fond tombe sous 4,5:1. La frise garde la couleur exacte.

Les treize écosystèmes ont leur vitrine. Chacune tient dans un fichier `voyage-des-continents/3d/vitrines/<étape>.js` (décor, animaux, gestes) et un modèle `.glb` par animal ; le jeu la trouve tout seul. La marche à suivre complète est dans `outils-3d/PRODUCTION.md`, et les points de science à contrôler dans `A-VERIFIER.md`.
