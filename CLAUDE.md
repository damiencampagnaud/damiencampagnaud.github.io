# Site de Damien Campagnaud : guide pour Claude

Site d'un professeur de SVT en collège : une page d'accueil, des activités, et le jeu « La vie en mouvement ». Public : des élèves de 12 à 15 ans sur les ordinateurs de la salle ou un téléphone, et des collègues qui projettent. Tout doit se lire du fond de la classe et s'utiliser sans explication.

Réponds en français, tutoie Damien, explique simplement : il enseigne les sciences, il n'est pas développeur.

## Les dossiers

| Dossier | Contenu |
|---|---|
| `index.html`, `ressources/`, `publications/`, `contact/` | Les quatre pages du site |
| `accueil/` | Leurs styles, leurs programmes et leurs images |
| `la-vie-en-mouvement/` | Le jeu : `index.html`, `app.js` (moteur), `contenu.js` (textes), `extinctions.js`, `geo.js` (positions) |
| `la-vie-en-mouvement/3d/` | Globe (`globe3d.js`), vitrines (`milieux3d.js`, `vitrines/`), animaux seuls (`especes3d/`), modèles `.glb`, décors |
| `systeme/` | Le système de design : `systeme.css`, `themes/strates.css`, `DESIGN.md`, `guide/` |
| `modele/` | Un petit jeu prêt à copier pour créer une nouvelle activité |
| `outils-3d/` | Fabrication des modèles avec Blender, et son mode d'emploi `PRODUCTION.md` |
| `outils-test/` | Vérifications dans un vrai navigateur |
| `apocalypse/`, `nouveaux-alleles/`, `monsieur-lapin/` | Les activités recréées depuis Genially |
| `assets/pdf/` | Les fiches à télécharger. Ne pas changer leurs noms : elles sont déjà partagées |
| `v2/`, `voyage-des-continents/`, `genially/`, `publications/creationdusite/`, `publications/explodingplanet/` | Renvois des anciennes adresses vers les nouvelles : ne rien y ajouter, ne pas les supprimer |
| `recherche/` | Les sources : dates, roches, gisements, espèces ajoutées |
| `A-VERIFIER.md` | Tout ce qui a été supposé et que Damien doit contrôler |

Lancer le site : à la racine du dépôt, `python3 servir.py`, puis http://localhost:8770.

## Règles à ne jamais enfreindre

1. **Les textes du jeu sont dans `contenu.js` et `extinctions.js`.** Ne change jamais leur format. Ne réécris pas un texte de Damien sans qu'il le demande.
2. **Rien d'inventé en sciences.** Une taille, une date, un régime alimentaire, une plante : soit c'est dans ses fiches, soit c'est sourcé, soit c'est ajouté à `A-VERIFIER.md` et dit à Damien. En cas de doute, ne le fais pas. Une taille peu sûre s'écrit « taille estimée : … » plutôt que rien, avec sa source dans `recherche/`.
3. **Une vitrine réunit des animaux de la même période, du même grand milieu et du même continent (ou des mêmes mers)** (regroupements raisonnés, choix de Damien du 28 décembre 2026). Une ou deux vitrines par période, une troisième si les milieux sont franchement différents, quatre à la fin du Crétacé. Si plus de 5 millions d'années environ les séparent, une phrase le dit dans la vitrine. La carte ancienne ne montre que ces écosystèmes (`vitrines` dans `contenu.js`) ; les gisements et leurs fiches apparaissent avec « Et aujourd'hui ? ». Les 31 vitrines sont faites ; les anciennes sont dans `a-valider/anciennes-vitrines/`.
4. **Une échelle est vraie**, ou l'image porte « pas à l'échelle ». Chaque nombre a son unité, une virgule décimale et un vrai signe moins : −2,5 Ma.
5. **Rien n'est envoyé en ligne sans son accord** : ni commit, ni push, ni publication.
6. **Fais ce qui est demandé**, de la façon la plus simple, sans dépendance nouvelle. Le site est en HTML, CSS et JavaScript simples, sans étape de construction.

## Système de design

La version complète est dans `systeme/DESIGN.md`, la version vivante dans `systeme/guide/index.html`. L'essentiel :

**Deux étages.** La maison ne change jamais (logo, couleurs, police de lecture, boutons, quiz, fenêtres, frise). L'univers appartient à chaque jeu et tient dans un seul fichier (`da/strates.css` pour La vie en mouvement) : la couleur du chapitre, une police de titre, la scène, un détail propre au jeu.

**Chaque page charge**, dans cet ordre : `systeme/systeme.css`, puis `systeme/themes/strates.css`, puis sa propre feuille.

**Couleurs : toujours par leur rôle, jamais par leur code.**

| Rôle | Variable | Valeur (thème Strates, sombre) |
|---|---|---|
| Fond de page | `--fond` | `oklch(.205 .028 218)` |
| Carte, fenêtre | `--carte` | `oklch(.262 .032 216)` |
| Champ, réponse | `--champ` | `oklch(.3 .034 215)` |
| Creux | `--creux` | `oklch(.34 .036 214)` |
| Texte | `--encre` | `oklch(.955 .01 200)` |
| Texte secondaire | `--doux` | `oklch(.8 .026 206)` |
| Filets | `--bord`, `--bord-fort` | l'encre à 11 % et 30 % |
| Action (un seul bleu clair) | `--accent`, texte `--sur-accent` | `oklch(.82 .095 200)` |
| Juste / à revoir / alerte | `--ok`, `--essai`, `--alerte` | vert, ambre, rouge, chacun avec son fond `-fond` |
| Contour au clavier | `--foyer` | `oklch(.9 .14 95)` |
| Couleur du chapitre | `--p`, texte `--pt`, titre `--pc` | couleur officielle de la période |

- Les périodes géologiques gardent les couleurs de la charte stratigraphique internationale (dans `contenu.js`). Le nom d'une période s'écrit dans sa couleur (`--pc`), éclaircie seulement si le contraste tombe sous 4,5:1.
- Pas de noir ni de blanc purs, pas de dégradé de teinte, pas d'ombre colorée, pas d'effet de verre.

**Textes.** Lecture : Atkinson (`--texte`, `--titre`). Titres du jeu : Saira Stencil (`--lettrage`), jamais pour du texte courant. Tailles : `--t1` 14 px (légende, jamais plus petit), `--t2` 16, `--t3` 20, `--t4` 26, `--t5` 34, `--t6` et `--t7` pour les titres d'écran. Lignes de 70 caractères au plus. Phrases courtes, minuscules sauf en début de phrase, pas de point final sur un bouton ou un titre, pas de point d'exclamation dans l'interface, aucun emoji.

**Espaces.** Toujours un multiple de 4 : `--e1` 4, `--e2` 8, `--e3` 12, `--e4` 16, `--e5` 24, `--e6` 32, `--e7` 48, `--e8` 72. Arrondis : `--r1` 4, `--r2` 6, `--r3` 8.

**Mouvement.** `--vite` (0,16 s) pour un survol, `--lent` (0,36 s) pour une apparition, avec `--courbe`. Un mouvement montre quelque chose (un continent dérive, un animal réagit). Rien ne tourne en boucle à côté d'un texte, sauf la ligne ADN et séisme des quatre pages du site, voulue par Damien. Le réglage « réduire les animations » est respecté.

**Composants** (classes de `systeme.css`) :

| Besoin | Classe |
|---|---|
| Bouton principal, un seul par écran | `.btn` |
| Boutons secondaires | `.btn.blanc`, `.btn.discret`, `.lien` |
| Avancer, reculer | `.etape`, `.etape.avant` |
| Barre du haut | `.barre`, `.marque`, `.logo` |
| Frise à l'échelle | `.frise` (`--de`, `--l` en %) |
| Ligne ADN et séisme, sous le titre des pages du site | `.ligne` (accueil), `.ligne.fine` (autres pages, plus petite), suivie de la mention `.mots`, dont le « et » reste centré sous le point ; dans `accueil/pages.css`, animée par `accueil/ligne.js` |
| Vignettes de Ressources, un clic les agrandit | `.activites` > `.activite` (`pages.css`, `pages.js`). `/ressources/#apocalypse` ouvre directement une fiche |
| Fenêtre | `dialog`, `.corps`, `.pied`, `.fermer` |
| Quiz | `.rep`, `.retour` |
| Choisir, ranger, associer | `.tuiles`, `.tuile` |
| Ce que l'élève a gagné | `.lettres`, `.progression`, `.album` |
| Étiquette, alerte, rien à montrer | `.etiquette`, `.alerte`, `.vide-etat` |
| Icônes (Lucide) | `<i class="ic ic-nom">`, toujours à côté d'un mot |

**Accessibilité, à vérifier à chaque changement.** Contraste du texte d'au moins 4,5:1 ; tout ce qui se clique fait 44 px au moins et marche au clavier, avec un contour visible ; une couleur n'est jamais la seule information ; pas de défilement horizontal à 390 px de large.

**Si un réglage sert à deux jeux, il monte dans `systeme.css`. S'il ne sert qu'à un, il reste dans son univers.**

## Tâches courantes

- **Changer un texte, un quiz, une énigme du jeu** : `la-vie-en-mouvement/contenu.js`, rien d'autre. Quiz : la réponse doit se trouver dans la fiche de l'animal ou à l'étape. Énigmes : nos modèles (`-n`, ou `-r` quand le nôtre porte ce nom dans `images.js`), jamais les dessins des autres.
- **Ajouter une activité au site** : une entrée dans `index.html` et dans `ressources/index.html` (même structure que les autres), son image en `.webp` dans `accueil/images/`.
- **Ajouter une publication** : dans `publications/index.html`, sous son année scolaire, la plus récente en haut. La plus récente est aussi recopiée en entier dans « Publication à la une » de `index.html` (`<article class="fiche">`) : modifier les deux ensemble.
- **Remplacer un Genially par une page web** : la page prend sa place dans l'accueil et les ressources ; une nouvelle publication annonce le changement et garde le lien vers l'ancien Genially. La nouvelle vignette remplace l'ancienne (celle d'Apocalypse montrait The Walking Dead : ne pas la remettre).
- **Créer un nouveau jeu** : copier `modele/`, écrire les questions dans son `contenu.js`, lui donner son univers dans `univers.css`.
- **Ajouter ou refaire une vitrine 3D, ou un animal** : suivre `outils-3d/PRODUCTION.md`, `PRODUCTION-2.md` (dont la compression des modèles) et `PRODUCTION-3.md` (vitrines de gisement). La vitrine est dans `3d/vitrines/<vitrine>.js` ; elle apparaît sur la carte quand elle est inscrite dans `vitrines` de sa période (`contenu.js`). Son image sur la carte se fabrique avec `node outils-test/vignettes.mjs <vitrine>`, à relancer si le décor ou les animaux changent. Puis `node outils-test/vitrines.mjs` contrôle que chaque animal est dans une seule vitrine et que rien ne manque. Un banc ou un petit près de l'adulte : `copies` dans `milieu.animaux` (exemple : `mesosaure.js`). Un animal seul : `3d/especes3d/<animal>.js`.
- **Ajouter un fossile au jeu** (avec sa fiche) : une entrée dans `ESPECES`, son nom dans la liste `especes` de son gisement, puis `node recherche/ajoute-fossiles.js`, qui lui donne sa place sur les cartes (`geo.js`). Pour un gisement nouveau, ajouter d'abord sa latitude, sa longitude et sa position ancienne dans ce script (le mode d'emploi est en tête du fichier). Chaque animal modélisé a sa fiche. **Images** : la liste est dans `images.js` (fichier, ce que montre l'image, crédit, page source), les fichiers dans `especes/` : `-f`, `-f2`, `-f3` pour ce qu'on a trouvé (trois au plus), `-r`, `-r2`, `-r3` pour les reconstitutions, `-n` pour la nôtre (`outils-3d/reconstitution.py`). Dire ce que montre vraiment la photo : « Fossile » pour un fossile dans sa roche ou une coquille, « Squelette » pour un squelette monté, sinon « Crâne », « Dents », « Moulage »… (demande de Damien, 29 décembre 2026). Une autre espèce se dit dans le crédit (« une espèce voisine : … »). Licence libre vérifiée, auteur et lien ; jamais d'adresse mail dans un crédit ; 1 100 px de large au plus. Les images des autres auteurs gardent leur fond, blanc compris : les détourer automatiquement donnait des bords bizarres (refusé par Damien, 29 décembre 2026). Seuls nos modèles sont sur fond transparent (`reconstitution.py`) ; le nôtre est toujours la première des reconstitutions, avec la légende « Reconstitution 3D » et le nom de Damien (jamais « notre » : ce n'est pas celle de l'élève qui lit). Sans photo libre : `sansF: true`. **Mesure** : l'animal et l'humain (ou la main, sous 95 cm) sont nos modèles vus à plat, `-m`, faits par `outils-3d/mesure.py` ; ses tailles vont dans `MESURES`, à la fin d'`images.js`. `outils-test/vitrines.mjs` contrôle que rien ne manque.
- **« Qui mange qui ? »** : la table `LIENS` de `app.js`, uniquement avec ce que disent ses fiches.

## Outils et skills à utiliser

| Pour | Outil |
|---|---|
| Voir le site | le navigateur intégré de Claude, sur http://localhost:8770 |
| Dessiner une planche anatomique, un fond peint, une texture | le connecteur **Creator** de LottieFiles (`creator_generate_media`, puis `creator_download_file`). Environ 2 crédits par image : demander avant d'en lancer plus de quelques-unes |
| Sculpter un animal | **Blender**, lancé en ligne de commande avec les scripts de `outils-3d/` |
| Écrire du code three.js | le connecteur **Context7** pour la documentation à jour (three.js r188, réduit dans `3d/three.min.js`) |
| Fabriquer plusieurs animaux à la fois | des sous-agents, un par vitrine, avec `outils-3d/PRODUCTION.md` comme consigne |
| Dessiner ou revoir une interface | le skill **impeccable** |
| Chasser l'aspect « fait par une IA » | le skill **unslop** (de Damir Sokolovsky, licence CC BY 4.0) |
| Liste de contrôle accessibilité et ergonomie | le skill **ui-ux-pro-max** |
| Toucher au logo | le skill **logo-design** |
| Garder le code court | le skill **ponytail** |

Creator et Frolic font de l'animation en 2D : ils ne produisent pas de modèle 3D. Si un skill n'est pas installé, les règles du système de design ci-dessus suffisent.

## Installer les mêmes outils

Ce guide suffit pour travailler : Claude Code le lit tout seul dès qu'il travaille dans ce dossier. Pour refaire tout ce qui a été fait pendant la refonte, il faut en plus :

| Outil | Pour | Comment l'avoir |
|---|---|---|
| Python 3 | lancer le site (`servir.py`) | déjà présent sur un Mac |
| Node.js (version 24 utilisée) | les vérifications | nodejs.org, puis dans `outils-test/` : `npm install` et `npx playwright install chromium` |
| Blender (version 5.3 utilisée) | sculpter les modèles 3D | blender.org, gratuit |
| `npx @gltf-transform/cli` | compresser un modèle | rien à installer, Node.js le télécharge |
| Connecteur Creator (LottieFiles) | planches anatomiques, fonds peints | facultatif ; un compte LottieFiles, payant en crédits |
| Connecteur Context7 | documentation de three.js | facultatif |
| Plugin ponytail | garder le code court | dépôt GitHub `DietrichGebert/ponytail` |
| Skills impeccable, unslop, ui-ux-pro-max, logo-design | dessiner et relire une interface | facultatifs : ce qu'ils imposent ici est déjà écrit dans « Système de design » |

Sans Blender ni Creator, tout marche sauf la fabrication de nouveaux modèles 3D. Les planches de référence des modèles (`outils-3d/ref/`, 200 Mo) ne sont pas dans le dépôt : elles sont restées sur l'ordinateur où la refonte a été faite.

## Vérifier avant de dire que c'est fini

Dans `outils-test/` (une fois : `npm install`, puis `npx playwright install chromium`), le site étant lancé :

| Commande | Ce qu'elle vérifie |
|---|---|
| `node vitrines.mjs` | les fichiers : chaque animal dans une seule vitrine, images et modèles présents, poids |
| `node partie.mjs 1366x650` (puis `390x844`, `844x390`) | une partie entière : quiz, 13 énigmes, extinctions, mot de la fin |
| `node ecosystemes.mjs 1366x650` (puis `390x844`) | les 31 vitrines, chaque animal, son cartel et sa fiche |
| `node divers.mjs 1366x650` | une ancienne partie enregistrée, le clavier, les crédits, les 31 écosystèmes sans 3D |
| `node spe.js <animal>` | un animal seul |
| `node mouv.js <étape> <animal>` | le geste d'un animal, en 8 images |
| `node tour.js` | chaque fossile peut être amené devant sur le globe |
| `node ext.js` | les cinq extinctions |
| `node contraste.js` | les contrastes du thème |

Regarde toujours les captures (`outils-test/captures/`) : un test qui passe ne dit pas si c'est beau ou juste. Dis ce que tu n'as pas pu vérifier.

## État

Cette version, d'abord essayée à l'adresse `/v2/`, remplace l'ancien site. L'ancien site complet (Jekyll) est gardé dans l'étiquette `ancien-site` du dépôt.

Tout envoi sur `main` met le site en ligne. GitHub recopie les fichiers tels quels ; `_config.yml` dit seulement ce qui reste hors ligne et ce qui n'apparaît pas dans le plan du site. Une nouvelle note ou un nouvel outil de travail doit être ajouté à sa liste `exclude`. Le site doit être trouvable par les moteurs de recherche : ne pas remettre `noindex` sur les quatre pages ni sur le jeu, et garder la ligne `google-site-verification` de `index.html`.

« La vie en mouvement » s'appelait « Le voyage des continents » jusqu'au 30 décembre 2026 : Damien ne voulait plus laisser croire que les continents bougent seuls, ce sont les plaques. L'ancienne adresse renvoie à la nouvelle, vitrine comprise. La progression des élèves garde son ancien nom dans le navigateur (`voyage-continents-2`) : ne pas le changer, elle serait perdue. Vignette et image de partage (`apercu.jpg`) : `outils/apercu-vie-en-mouvement.html`, hors de ce dépôt ; les refaire ensemble.

Titre des vignettes (accueil et Ressources) : il n'apparaît qu'au survol ou au clavier, jamais sous l'image, téléphone compris (demande de Damien). Il est donc nécessaire que l'image porte le titre.

Les points de science en attente sont dans `A-VERIFIER.md`.
