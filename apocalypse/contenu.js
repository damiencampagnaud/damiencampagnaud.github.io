/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/apocalypse/ */
/* Tous les textes de l'activité. C'est le seul fichier à modifier pour changer un dialogue,
   une question ou un crédit.
   Couleurs des mots : <r>…</r> = rouge (mots importants), <c>…</c> = bleu clair (patient zéro, bactérie, virus),
   <j>…</j> = jaune (transmission), <o>…</o> = orange (contamination), <v>…</v> = vert (infection). */

const CREDITS = [
  { quoi: "Décor du laboratoire avec les scientifiques", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Décor du laboratoire vide", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Scientifique en combinaison", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Morsure", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Décor de la ville abandonnée", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Décor du désert", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Décor de la nuit", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Coffre de la voiture, fermé et ouvert", source: "Images de synthèse 3D créées pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Objets de la trousse de secours", source: "Images de synthèse 3D créées pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Jeu de course", source: "Dessins en pixels, sons et programme créés pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Zombie", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Vidéo du journal télévisé", source: "Zombie Outbreak News Report, <a href='https://www.youtube.com/watch?v=4myB_dEbiSM' target='_blank' rel='noopener'>Silent Studios, YouTube</a>, sous-titres ajoutés." },
  { quoi: "Vidéo du masque (imagerie Schlieren)", source: "© <a href='https://www.lavision.de/en/news/2020/4302/' target='_blank' rel='noopener'>LaVision</a>, 31 mars 2020." },
  { quoi: "Bactéries au microscope", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Virus au microscope", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Champignons (levures) au microscope", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Schéma de la division des bactéries", source: "Image de synthèse 3D créée pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Animation de la multiplication d'un virus", source: "Film en images de synthèse 3D créé pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Dessins des enfants et des zombies", source: "Images générées par une intelligence artificielle, puis retouchées pour cette activité." },
  { quoi: "Émojis « pathogène » et « non pathogène »", source: "Dessins créés pour cette activité, avec l'aide d'une intelligence artificielle." },
  { quoi: "Cri du zombie", source: "Zombie Scream Sound Effect, <a href='https://www.youtube.com/watch?v=cbVLG0mPKRw' target='_blank' rel='noopener'>Free SFX, YouTube</a>, licence <a href='https://creativecommons.org/licenses/by/4.0/deed.fr' target='_blank' rel='noopener'>Creative Commons Attribution</a>." },
];

const AVERTISSEMENT = `
  <p>Cette activité a été conçue par <strong>Damien Campagnaud</strong>, collège Jean Jaurès de Cenon, pour un cours de SVT de 3ème. Elle est gratuite et sans but commercial.</p>
  <p>L'histoire est une fiction : ce virus n'existe pas. Les notions scientifiques, elles, sont bien réelles.</p>
  <p>Les images servent uniquement à illustrer ce cours et restent la propriété de leurs auteurs. Ce site n'est ni affilié à ces ayants droit, ni approuvé par eux.</p>
  <p class="attention">Certaines images et certains sons peuvent surprendre ou faire peur (zombies, blessure). Tu peux couper le son et les animations avec les boutons en bas de la page.</p>`;

/* Affiché en haut de « Sources et crédits ». */
const DROITS = `
  <p><strong>© 2026 Damien Campagnaud. Tous droits réservés.</strong><br>Les textes, les questions, le scénario et le programme de cette activité ne peuvent pas être copiés, modifiés ou republiés sans son autorisation écrite. Les images, les vidéos, les sons et les polices d'autres auteurs gardent leurs propres droits, indiqués ci-dessous.</p>`;

const EQUIPE = "fond-labo-equipe.webp", LABO = "fond-labo.webp", DESERT = "fond-desert.webp", NUIT = "fond-nuit.webp", VILLE = "fond-ville.webp";
const CARACTERISTIQUES = "Les caractéristiques de cet agent pathogène non identifié sont les suivantes : il fait <r>0,5 µm</r>, il ne dispose <r>pas de noyau</r>, l'<r>ADN</r> se trouve <r>dans une enveloppe</r> et il ne peut se reproduire qu'en présence d'un <r>hôte viable</r>.";
const ENTREE = "L'entrée des micro-organismes dans l'organisme", MULTIPLICATION = "La multiplication des micro-organismes pathogènes dans l'organisme";

/* Zones cliquables du laboratoire vide : contours en pixels de la scène (1280 × 720). */
const ECRAN_GAUCHE = "55,293 294,293 294,417 55,417", ECRAN_DROIT = "986,293 1225,293 1225,417 986,417";
const HOLO_GAUCHE = "349,408 335,421 316,421 302,408 302,388 316,375 335,375 349,388", HOLO_DROIT = "978,408 964,421 945,421 931,408 931,388 945,375 964,375 978,388";
const HOLO_CENTRE = "725,347 675,397 605,397 555,347 555,277 605,227 675,227 725,277";

const SCENES = {
  accueil: { type: "titre", titre: "Apocalypse", auteur: "Campagnaud Damien", college: "Collège Jean Jaurès – Cenon", suivant: "avertissement" },
  avertissement: { type: "avertissement", precedent: "accueil", suivant: "intro" },
  intro: { type: "video", fichier: "journal.mp4", affiche: "journal.webp", titre: "Flash spécial : le journal télévisé", precedent: "avertissement", suivant: "mission" },
  mission: { type: "mission", titre: "Mission", texte: `
      <p>Vous faites partie de l'équipe scientifique du professeur Campagnaud en charge d'identifier la <r>cause</r> d'une nouvelle <r>pandémie mondiale</r> affectant tous les êtres humains.</p>
      <p>Si vous ne savez pas où aller, cherchez ce qui brille dans le décor : c'est cliquable.</p>`, precedent: "intro", suivant: "labo1" },

  /* ---------- Partie 1 : l'agent pathogène. Les pages s1 à s7 sont le Document 1 de la fiche (pas d'étiquette à l'écran : le personnage nous parle). ---------- */
  labo1: { type: "lieu", fond: EQUIPE, texte: "Bienvenue, c'est le professeur Campagnaud qui t'envoie ?<br>Ici, notre première tâche est d'<r>identifier l'agent pathogène</r> responsable de la pandémie. Mon collègue à droite t'en dira plus sur le déroulé des évènements.",
    zones: [{ nom: "Le collègue", vers: "s0", forme: "1028,329 1048,320 1067,326 1077,342 1078,367 1100,383 1109,417 1118,453 1116,469 1107,478 1106,492 1103,508 1090,519 1091,534 1093,578 1086,606 1084,638 1067,646 1050,638 1056,606 1046,600 1044,618 1017,624 1004,614 1017,594 1008,556 1009,489 1014,444 989,427 987,404 979,389 1012,384 1026,377 1019,366 1020,355 1027,351" }], precedent: "mission" },
  s0: { type: "dialogue", fond: LABO, perso: true, texte: "Pas le temps de faire les présentations, le temps presse.<br><r>Écoute-moi bien et prends des notes</r>, je n'ai pas envie de me répéter.", precedent: "labo1", suivant: "s1" },
  s1: { type: "dialogue", fond: LABO, perso: true, texte: "Le <c>patient zéro</c>, <r>première</r> personne à avoir été <r>contaminée</r> par l'<r>agent pathogène</r>, a été localisé dans le métro de New York.<br>Des scientifiques ont donc parcouru les rames de métro avec l'objectif de réaliser la liste des <r>bactéries</r> qui y vivent.", precedent: "s0", suivant: "s2" },
  s2: { type: "dialogue", fond: LABO, perso: true, texte: "Avec des cotons-tiges, les scientifiques ont frotté toutes les surfaces touchées par les 5,5 millions de voyageurs quotidiens : poignées, sièges, barres, tourniquets, etc.<br>Au total, ils comptabilisent <r>637 espèces</r>, surtout des <r>bactéries</r>.", precedent: "s1", suivant: "s3" },
  s3: { type: "dialogue", fond: LABO, perso: true, texte: "La plupart des espèces identifiées ont un impact <r>neutre, voire positif</r> (<r>agents non pathogènes</r>) mais certaines sont à l'origine de <r>maladies</r> (<r>agents pathogènes</r>).", precedent: "s2", suivant: "s4" },
  s4: { type: "dialogue", fond: LABO, perso: true, texte: "À l'hôpital, l'équipe médicale a découvert que le <c>patient zéro</c> présentait un <r>agent pathogène inconnu</r> du CDC (Centers for Disease Control and Prevention, que l'on pourrait traduire par : Centres pour le Contrôle et la Prévention des Maladies).", precedent: "s3", suivant: "s5" },
  s5: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: CARACTERISTIQUES, precedent: "s4", suivant: "s6" },
  s6: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, photo: "morsure.webp", alt: "Photographie d'une morsure à la base du cou", texte: "Il semblerait que le <c>patient zéro</c> ait <r>mordu</r> plusieurs personnels du corps médical avant qu'il ne s'échappe de l'hôpital d'une manière encore inexpliquée.", precedent: "s5", suivant: "s7" },
  s7: { type: "dialogue", fond: LABO, perso: true, texte: "Ces personnes ont <r>toutes</r> présenté l'<r>agent pathogène inconnu</r> dans leur sang. Elles sont <r>décédées</r> cliniquement peu de temps après mais sont instantanément revenues à la vie.", precedent: "s6", suivant: "compris" },
  compris: { type: "dialogue", fond: LABO, perso: true, texte: "Est-ce que tu as bien <r>tout</r> compris ? Ou dois-je me répéter ?", choix: [["Compris !", "pret"], ["Répète...", "s1"]] },
  pret: { type: "dialogue", fond: LABO, perso: true, texte: "Très bien, dans ce cas réponds à mes questions. Que je sois certain qu'on puisse avancer avec toi.", choix: [["Compris !", "q1"], ["Répète...", "s1"]] },

  /* Questions : « bonnes » donne la position des bonnes réponses, en comptant à partir de 0. L'ordre est mélangé à l'écran, sauf avec « fixe ». */
  q1: { type: "question", fond: LABO, perso: true, question: "Qu'est-ce qu'un <c>patient zéro</c> ?", reponses: ["Le premier patient à avoir été guéri de l'agent pathogène", "La première personne à avoir été contaminée par l'agent pathogène"], bonnes: [1], suivant: "q2", faux: "boucle" },
  q2: { type: "question", fond: LABO, perso: true, question: "Combien d'<r>espèces</r> ont été retrouvées dans le métro ?", reponses: ["527", "537", "627", "637"], bonnes: [3], suivant: "q3", faux: "boucle" },
  q3: { type: "question", fond: LABO, perso: true, question: "Comment appelle-t-on les espèces de bactéries à l'origine de <r>maladies</r> ?", reponses: ["Bactérie Alpha", "Non pathogène", "Pathogène", "Virus"], bonnes: [2], suivant: "q4", faux: "boucle" },
  q4: { type: "question", fond: LABO, perso: true, question: "Comment je m'appelle ?", reponses: ["Damien", "Malik", "Jack", "Arthur"], bonnes: [0, 1, 2, 3], suivant: "loupe", faux: "boucle" },
  loupe: { type: "dialogue", fond: LABO, perso: true, texte: "Loupé ! Mais je ne te l'ai pas dit, donc c'est normal ! Hahaha !<br>Bien, maintenant que je sais que tu es capable de nous aider, nous pouvons passer à la suite des opérations.", suivant: "labo2" },
  boucle: { type: "minuteur", fond: LABO, perso: true, secondes: 10, texte: "Bon ok, tu n'as absolument rien écouté...<br>Il est hors de question que je vienne avec toi tant que tu n'as pas tout compris. Prends 10 secondes, le temps de reprendre tes esprits.<br>On recommence, mais cette fois-ci, <r>prends des notes</r>.", suivant: "s1" },

  labo2: { type: "lieu", fond: EQUIPE, texte: "Bien, maintenant que tu as toutes les informations, mettons-nous rapidement au travail.<br>Rapproche-toi de l'<r>agent pathogène</r> au centre de la pièce et <r>identifie-le</r> !",
    zones: [{ nom: "L'agent pathogène", vers: "labo3", forme: HOLO_CENTRE }] },
  labo3: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: CARACTERISTIQUES + " Je te conseille de le noter.", precedent: "labo2", suivant: "recherche" },
  recherche: { type: "lieu", fond: LABO, texte: "Nous te laissons la pièce pour faire tes recherches. Sers-toi des <r>ordinateurs</r> sur les côtés pour en apprendre plus sur les <c>bactéries</c> et les <c>virus</c>.<br>Une fois que tu as <r>identifié</r> l'agent pathogène, reviens vers nous.",
    zones: [
      { nom: "Document 2 : les bactéries", vers: "doc2b", forme: ECRAN_GAUCHE, vignette: "bacteries-3d.webp" },
      { nom: "Document 2 : les virus", vers: "doc2v", forme: ECRAN_DROIT, vignette: "virus-3d.webp" },
      { nom: "L'agent non identifié", vers: "agent", forme: HOLO_GAUCHE },
      { nom: "L'agent non identifié", vers: "agent", forme: HOLO_DROIT },
      { nom: "Le tableau comparatif", vers: "tableau", forme: HOLO_CENTRE },
    ], precedent: "labo3" },
  agent: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: CARACTERISTIQUES, suivant: "recherche" },
  doc2b: { type: "document", titre: "Document 2 : les bactéries", image: "bacteries-3d.webp", alt: "Image en 3D : bactéries en forme de bâtonnets, l'une d'elles en train de se diviser, observées au microscope électronique à balayage",
    legende: `<p>Image en 3D de <c>bactéries</c>, telles qu'on les voit au microscope électronique à balayage</p><p><r>Taille</r> : 0,5 à 15 µm<br>Organismes <r>unicellulaires sans noyau</r><br><r>ADN</r> directement dans le cytoplasme<br><r>Reproduction</r> autonome par division</p>`,
    texte: `<p>Dans et sur notre corps, on dénombre 1 cellule qui nous est propre pour <r>1 bactérie</r>. Autrement dit, <r>environ la moitié</r> des cellules de notre corps ne nous appartiennent pas !</p>
      <p>L'ensemble de ces micro-organismes s'appelle le <r>microbiote</r>. Ces bactéries jouent un rôle fondamental dans le fonctionnement de notre organisme (protection, digestion par exemple).</p>
      <p>Certains micro-organismes sont utilisés pour notre <r>alimentation</r>. La fabrication du yaourt nécessite la présence de bactéries afin de transformer le lait en yaourt. La fabrication du pain nécessite la présence de levures (champignons microscopiques).</p>`, suivant: "recherche" },
  doc2v: { type: "document", titre: "Document 2 : les virus", image: "virus-3d.webp", alt: "Image en 3D : virus de forme arrondie, couverts de petites pointes, observés au microscope électronique à balayage",
    legende: `<p>Image en 3D de <c>virus</c>, tels qu'on les voit au microscope électronique à balayage</p><p><r>Taille</r> : 0,01 à 0,5 µm<br>Organismes <r>non constitués d'une cellule</r><br><r>ADN</r> dans une enveloppe virale<br><r>Reproduction</r> par infection d'une cellule</p>`,
    /* Film 3D : `noms` = [texte, position en % depuis la gauche et le haut, seconde d'apparition, seconde de disparition], puis, si le nom se déplace : [position d'arrivée, seconde d'arrivée].
       `etapes` = [texte, début, fin, seconde montrée quand les animations sont coupées]. */
    film: { fichier: "infection-virus", alt: "Animation en 3D. 1 : le virus entre dans la cellule de l'organisme. 2 : il s'y multiplie. 3 : de nombreux virus sortent et la cellule meurt.",
      noms: [["virus", 12, 5.5, .1, 3.4, 25.5, 13, 2.2], ["cellule de<br>l'organisme", 77, 50, .1, 13.6], ["fragments<br>de virus", 69, 78.5, 12.2, 15.4]],
      etapes: [["Entrée du virus", 0, 7.2, 3.2], ["Multiplication du virus", 7.2, 14.3, 13], ["Sortie de nombreux virus et mort de la cellule", 14.3, 21.4, 17.2]] },
    texte: `<p>Les <r>virus</r> sont <r>incapables</r> de se reproduire seuls, ils ont besoin d'un <r>hôte</r>. Lorsqu'un virus pénètre dans une cellule, il s'y multiplie puis sort en détruisant la cellule : c'est l'<r>infection</r>.‍‌‌‌‍‌‌‍‌‌‌‌‍‍‌‍‍‌‌‍‌‌‍‍‌‍‍‌</p>
      <p>Chaque cellule <r>infectée</r> libère des milliers de virus dans le corps, chacun pouvant pénétrer dans une nouvelle cellule.</p>`, suivant: "recherche" },
  tableau: { type: "tableau", colonnes: ["Bactérie", "Virus", "Agent pathogène<br>non identifié"],
    images: ["bacteries-3d.webp", "virus-3d.webp"], // en tête des colonnes ; l'agent inconnu reste caché tant que le tableau n'est pas juste
    lignes: [
      ["Taille", "0,5 à 15 µm", "0,01 à 0,5 µm", "0,5 µm"],
      ["Structure", "Unicellulaire sans noyau", "Non constitué d'une cellule", "Sans noyau"],
      ["Localisation de l'ADN", "Dans le cytoplasme", "Dans une enveloppe virale", "Dans une enveloppe"],
      ["Reproduction", "Autonome par division", "Par infection d'une cellule (hôte)", "Par infection d'un hôte viable"],
    ], aide: "Glisse chaque étiquette dans le tableau, ou clique sur l'étiquette puis sur la case.", erreur: "Warning – Error 404 : replacer les informations au bon endroit dans l'ordinateur.", retour: "recherche", suivant: "comparer" },
  /* Déduction : comparer, écarter le champignon, écrire la réponse, puis résumé par le scientifique. « correspond » : une ligne par ligne du tableau, dans l'ordre [bactérie, virus].
     1 = la case peut correspondre à l'agent, 0 = elle ne correspond pas, "?" = juste, mais l'oublier n'est pas compté comme une erreur. */
  comparer: { type: "enquete", correspond: [[1, 1], [1, 1], ["?", 1], [0, 1]],
    aide: "À toi de <c>déduire</c> ! Compare chaque case avec la colonne de l'<r>agent non identifié</r>.<br>Clique sur <v>toutes celles qui peuvent lui correspondre</v>.",
    erreur: "Les cases en rouge ne correspondent pas à l'agent non identifié.", manque: "Il manque au moins une case qui correspond.",
    juste: "Bien vu ! Un virus n'a pas de cellule, donc pas de noyau. Et le cytoplasme est dans une enveloppe : la membrane.<br>Compte les points communs... Mais n'oublie-t-on personne ?", bouton: "Et un champignon ?", suivant: "champignon" },
  champignon: { type: "enquete", image: "levures-3d.webp", colonne: "Champignon", cases: ["Environ 5 µm", "Cellules<br>avec un noyau", "Dans le noyau", "Autonome,<br>par des spores"],
    aide: "Dans certaines histoires de zombies, le coupable est un <r>champignon</r>. Et ici ?<br>Clique sur <r>tout ce qui ne colle pas</r> avec l'agent non identifié.",
    manque: "Il reste au moins une différence à trouver.",
    juste: "Champignon écarté ! Il en existe un qui prend vraiment le contrôle des fourmis,<br>mais il n'infecte pas l'être humain.", question: "L'agent pathogène non identifié est un", reponse: "virus", rate: "Ce n'est pas ça. Relis le tableau.", suivant: "identifie" },
  identifie: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "Un <c>virus</c>, bien sûr ! Ce n'est pas un <r>champignon</r> : il n'a pas de <r>noyau</r>. Ce n'est pas non plus une <r>bactérie</r> : il ne peut pas se reproduire tout seul.<br>Il a besoin d'un <r>hôte</r>.", suivant: "bien-joue" },
  /* Tableau rempli, seulement pour compléter sa fiche à la fin. */
  "tableau-fini": { type: "tableau", fini: true, bouton: "Agent pathogène non identifié : virus", suivant: "bien-joue" },
  "bien-joue": { type: "lieu", fond: EQUIPE, texte: "Bien joué !<br>Nous savons désormais que l'agent pathogène non identifié est un <c>virus</c>.<br>Rejoins-nous dehors pour la suite des opérations.", zones: [], choix: [["Continuer", "dehors"]] },

  dehors: { type: "lieu", fond: DESERT, texte: "Pour étudier le <j>mode de transmission</j> de ce <c>virus</c> et créer un vaccin, il nous faut des échantillons de sang du <c>patient zéro</c> et un carnet de recherche. Une autre équipe les a laissés dans le coffre de sa <r>voiture</r>. Va les chercher, mais reste près de moi : la nuit ne va pas tarder à tomber et il reste pas mal de danger dehors.",
    zones: [{ nom: "La voiture de l'autre équipe", vers: "coffre", forme: "478,495 522,457 552,423 664,420 681,450 699,455 703,480 691,503 672,512 630,513 625,530 608,530 600,515 533,517 533,528 513,528 500,515 481,510" }] },
  /* Énigme du coffre : « code » suit l'ordre des indices. Après une erreur, on dit seulement quels documents relire (« relire »). */
  coffre: { type: "coffre", fond: "fond-coffre.webp", texte: "Le coffre est fermé par un code à 4 chiffres. Ils ont laissé une note pour ne pas l'oublier...<br>Tu as appris tout ça au laboratoire !",
    titre: "Note laissée sur le coffre", indices: [
      "Le premier chiffre du nombre d'<r>espèces</r> retrouvées dans le métro de New York",
      "Le nombre de <r>noyaux</r> dans une <c>bactérie</c>",
      "Le nombre de <c>bactéries</c> pour <r>1 cellule</r><br>de notre corps",
      "Le chiffre après la virgule dans la <r>taille</r><br>de l'<r>agent pathogène non identifié</r>, en µm",
    ], code: "6015", aide: "Règle les 4 chiffres dans l'ordre de la note.", erreur: "Le coffre reste fermé. Relis tes notes : Documents 1 et 2.", secondes: 5, relire: [["Document 1", "s1"], ["Document 2", "doc2b"]], suivant: "coffre-ouvert" },
  "coffre-ouvert": { type: "lieu", fond: "fond-coffre-ouvert.webp", bas: true, texte: "Bien joué ! Tout est là : les <r>échantillons de sang</r> du <c>patient zéro</c><br>et le <r>carnet de recherche</r>.<br>Prends-les et rentrons vite au laboratoire, il commence à faire sombre.", zones: [], precedent: "dehors", suivant: "nuit" },
  nuit: { type: "lieu", fond: NUIT, texte: "La nuit est déjà tombée et nous n'avons encore croisé personne...<br>Oh attends, j'ai cru entendre quelque chose...", zones: [], precedent: "coffre-ouvert", suivant: "bruit" },
  bruit: { type: "surprise", fond: NUIT, image: "zombie.webp", alt: "Un zombie surgit, le visage en sang", son: "cri.mp3", secondes: 5, suivant: "mordu" },
  mordu: { type: "dialogue", fond: NUIT, perso: true, grand: true, texte: "Tu as été <r>mordu</r>,<br>retournons vite au labo !", suivant: "soin" },
  /* Trousse de secours : chaque objet [image, nom, étiquette, groupe] se range dans la case de son groupe, puis l'élève répond aux `questions` en cliquant sur le bon `objet` (son nom exact). Définitions : celles du cours. */
  soin: { type: "soin", fond: LABO, titre: "Avec quoi traiter ta morsure ?", aide: "Pour le savoir, range d'abord chaque objet dans la bonne case.", erreur: "Certains objets sont mal rangés. Relis les définitions et les étiquettes.",
    questions: [
      { titre: "Avec quoi traiter ta morsure ?", texte: "Tout est bien rangé.<br>Maintenant, clique sur l'objet qui va <r>traiter ta morsure</r>.", objet: "Antiseptique", rate: "Cet objet ne traite pas ta morsure. Relis les définitions." },
      { titre: "Comment protéger ta plaie ?", texte: "Ta morsure est traitée avec l'<r>antiseptique</r>.<br>Clique sur l'objet à mettre sur la plaie pour <r>éviter une surinfection</r>.", objet: "Compresse stérile", rate: "Cet objet ne se met pas sur la plaie pour la protéger. Relis les étiquettes." },
    ],
    fini: { titre: "Ta plaie est soignée !", texte: "<r>Antisepsie</r> : l'antiseptique détruit les micro-organismes.<br><r>Asepsie</r> : la compresse stérile évite la surinfection." },
    objets: [
      ["soin-gants.webp", "Gants stériles", "À enfiler avant le soin", "asepsie"],
      ["soin-compresse.webp", "Compresse stérile", "Couvre et protège la plaie", "asepsie"],
      ["soin-antiseptique.webp", "Antiseptique", "À appliquer sur la plaie", "antisepsie"],
      ["soin-antibiotique.webp", "Antibiotique", "Élimine certaines bactéries", "inutile"],
    ],
    groupes: [
      { cle: "asepsie", nom: "Asepsie", places: 2, texte: "Méthode de <r>prévention</r> qui vise à <r>protéger</r> le corps de toute contamination par des micro-organismes." },
      { cle: "antisepsie", nom: "Antisepsie", places: 1, texte: "Méthode <r>curative</r> qui permet de <r>détruire</r> les micro-organismes qui se sont déposés dans une plaie." },
      { cle: "inutile", nom: "Sans effet", places: 1, texte: "Ne peut rien faire contre un <c>virus</c>." },
    ], suivant: "soigne" },
  /* Soin terminé, seulement pour compléter ses définitions à la fin. */
  "soin-fini": { type: "soin", de: "soin", suivant: "danger" },
  soigne: { type: "dialogue", fond: LABO, perso: true, texte: "Bien joué, ta plaie est propre et protégée.<br>Mais l'antiseptique n'agit que <r>dans la plaie</r>...<br>Le <c>virus</c> est peut-être déjà entré dans ton corps.", suivant: "urgence" },

  /* ---------- Partie 2 : contamination, infection et transmission ---------- */
  urgence: { type: "dialogue", fond: LABO, perso: true, texte: "Bon, il va falloir agir vite.<br>Heureusement, tu as rapporté les <r>échantillons de sang</r> du <c>patient zéro</c><br>et le <r>carnet de recherche</r>.<br>Mais nous ne sommes pas encore certains du <j>mode de transmission</j> du <c>virus</c>... Tu cours un grand danger.", suivant: "danger" },
  danger: { type: "lieu", fond: LABO, texte: "Comme la dernière fois, nous laissons le laboratoire à ton entière disposition. Les <r>ordinateurs</r> sur les côtés te permettront de mieux comprendre le <j>mode de transmission</j> de l'agent pathogène. Mets-toi vite au travail. Si tu veux survivre...",
    zones: [
      { nom: "Document 3 : contamination et infection", vers: "doc3", forme: ECRAN_DROIT },
      { nom: "Document 4 : modes de transmission", vers: "doc4", forme: ECRAN_GAUCHE, vignette: "morsure.webp" },
      { nom: "Ce que l'on sait du virus", vers: "info-virus", forme: HOLO_GAUCHE },
      { nom: "Ce que l'on sait du virus", vers: "info-virus", forme: HOLO_DROIT },
      { nom: "Je suis prêt(e)", vers: "sur1", forme: HOLO_CENTRE },
    ] },
  "info-virus": { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "Pour l'instant, voici ce que nous savons sur cet agent pathogène : il fait <r>0,5 µm</r>, il ne dispose <r>pas de noyau</r>, l'<r>ADN</r> se trouve <r>dans une enveloppe</r> et il ne peut se reproduire qu'en présence d'un <r>hôte viable</r>. C'est donc un <c>virus</c>. Tu dois absolument définir son <j>mode de transmission</j> pour savoir si tu as une chance de survie.", suivant: "danger" },
  doc3: { type: "document", titre: "Document 3 : contamination et infection",
    gauche: `<p>La <r>peau</r> et les <r>muqueuses</r> (couches de cellules qui tapissent les cavités de l'organisme communiquant avec l'extérieur : bouche, intestin, etc.) sont des <r>barrières naturelles</r> qui empêchent l'entrée des micro-organismes dans le corps.</p>
      <p>La peau est une barrière efficace, mais la moindre piqûre ou égratignure devient une porte d'entrée pour les micro-organismes.</p>
      <p>Lorsque les micro-organismes sont <o>entrés</o> dans notre corps, c'est la <o>contamination</o>.</p>`,
    texte: `<p>Une fois à l'intérieur du corps, le <r>micro-organisme pathogène</r> va se <v>multiplier</v> : c'est l'<v>infection</v>.</p>
      <p>Précédemment, nous avons vu que les <c>bactéries</c> se reproduisent de manière autonome par <r>division</r> à l'intérieur du corps.</p>
      <p>Au contraire, les <c>virus</c> sont incapables de se reproduire seuls, ils ont besoin d'un <r>hôte</r>. Lorsqu'un virus pénètre dans une cellule, il s'y multiplie puis sort en détruisant la cellule. Chaque <r>cellule infectée</r> libère des milliers de virus dans le corps, chacun d'entre eux pouvant pénétrer dans une nouvelle cellule à son tour.</p>`, suivant: "danger" },
  doc4: { type: "document", titre: "Document 4 : modes de transmission", image: "morsure.webp", alt: "Photographie d'une morsure à la base du cou",
    legende: `<p>Photographie de la morsure infligée à un personnel médical par le patient zéro</p><p>Cette <r>morsure</r> ressemble très fortement à la tienne.</p>`,
    texte: `<p>Quand une personne malade <r>tousse</r> ou <r>éternue</r>, elle projette dans l'air de <r>fines gouttelettes</r> contenant une multitude de <r>micro-organismes pathogènes</r> qui peuvent être inhalés par l'entourage, c'est le mode de <j>transmission directe</j> le plus courant pour la grippe ou le rhume par exemple.</p>
      <p>La <j>transmission directe</j> de micro-organismes pathogènes peut aussi se faire par une poignée de main, des rapports sexuels, le sang ou encore la salive.</p>
      <p>La transmission peut aussi être due à des animaux, des aliments, des objets, de l'eau ou de la terre contaminés, c'est ce qu'on appelle une <j>transmission indirecte</j>.</p>`, suivant: "danger" },

  sur1: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "Es-tu bien sûr(e) d'avoir <r>TOUT</r> regardé ?<br>Si tu échoues ici, tu mourras et tu ne pourras PAS revenir !", choix: [["Je suis prêt(e) !", "sur2"], ["Non, attends...", "danger"]] },
  sur2: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "Je ne le répèterai pas, c'est ta <r>dernière chance</r> pour revenir en arrière.", choix: [["Je suis prêt(e) !", "parti"], ["Non, attends...", "danger"]] },
  parti: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "Bon, eh bien c'est parti... On n'a plus le choix de toute façon.<br>Bonne chance à toi...", suivant: "isoler" },
  isoler: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "L'ordinateur a commencé à isoler le <c>virus</c> dans les <r>échantillons de sang</r> que tu as rapportés, pour étudier son <j>mode de transmission</j>. En attendant, il faut que tu lui fournisses les informations concernant la <o>contamination</o> et l'<v>infection</v>. On reprend tout ce que l'on a vu depuis le début...", suivant: "c1" },
  c1: { type: "question", fond: EQUIPE, zoom: true, perso: true, question: "Ok c'est parti ! Je vais t'aider à rentrer les informations, contente-toi de répondre à mes questions. Concernant la <o>contamination</o>, c'est :", reponses: [MULTIPLICATION, ENTREE], bonnes: [1], suivant: "c2", faux: "mort1" },
  c2: { type: "question", fond: EQUIPE, zoom: true, perso: true, question: "Très bien, donc l'<v>infection</v> c'est :", reponses: [MULTIPLICATION, ENTREE], bonnes: [0], suivant: "images", faux: "mort1" },
  images: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "C'est bien, on avance... L'ordinateur va te présenter des images, il faut que tu associes les termes <o>contamination</o> et <v>infection</v> en fonction de l'image. Bonne chance !", suivant: "i1" },
  i1: { type: "choix-image", titre: "<o>La contamination</o>", images: [["contamination-toux.webp", "Un enfant éternue sur un autre"], ["infection-fievre.webp", "Deux enfants malades, avec de la fièvre"]], bonnes: [0], suivant: "i2", faux: "mort1" },
  i2: { type: "choix-image", titre: "<v>L'infection</v>", images: [["contamination-toux.webp", "Un enfant éternue sur un autre"], ["infection-fievre.webp", "Deux enfants malades, avec de la fièvre"]], bonnes: [1], suivant: "i3", faux: "mort1" },
  i3: { type: "choix-image", titre: "<o>La contamination</o>", images: [["contamination-chute.webp", "Un enfant tombe et s'écorche le genou"], ["infection-plaie.webp", "Un enfant dont la plaie au genou est gonflée"]], bonnes: [0], suivant: "i4", faux: "mort1" },
  i4: { type: "choix-image", titre: "<v>L'infection</v>", images: [["contamination-chute.webp", "Un enfant tombe et s'écorche le genou"], ["infection-plaie.webp", "Un enfant dont la plaie au genou est gonflée"]], bonnes: [1], suivant: "i5", faux: "mort1" },
  i5: { type: "choix-image", titre: "<o>La contamination</o>", images: [["contamination-morsure.webp", "Un zombie mord un enfant"], ["infection-zombies.webp", "Deux enfants devenus zombies"]], bonnes: [0], suivant: "i6", faux: "mort1" },
  i6: { type: "choix-image", titre: "<v>L'infection</v>", images: [["contamination-morsure.webp", "Un zombie mord un enfant"], ["infection-zombies.webp", "Deux enfants devenus zombies"]], bonnes: [1], suivant: "synthese", faux: "mort1" },
  synthese: { type: "synthese", images: [["contamination-morsure.webp", "Un zombie mord un enfant", "<o>La contamination</o>"], ["infection-zombies.webp", "Deux enfants devenus zombies", "<v>L'infection</v>"]],
    texte: "C'est bien, nous avons une première étape de franchie. Le moment de la <o>contamination</o> est donc la <o>morsure</o> par une personne infectée. L'<v>infection</v>, c'est le <c>virus</c> qui se <v>multiplie</v> dans ton corps. Devenir un <v>zombie</v> en est le symptôme...", suivant: "certitude" },
  certitude: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "OK ! Bravo ! C'est donc une certitude que tu as été <o>contaminé</o>...<br>Mais ce n'est pas fini. Tu dois continuer les recherches.<br>Il ne nous reste plus beaucoup de temps. Passons au <j>mode de transmission</j>...", suivant: "masque" },
  masque: { type: "masque", texte: "Cette vidéo a été obtenue grâce à l'<r>imagerie Schlieren</r> permettant de voir les mouvements de l'air avec les microparticules (ici en bleu/violet). Le but était de voir l'efficacité du masque contre la propagation du <r>coronavirus</r>. C'était un virus apparu il y a fort longtemps.", suivant: "m1" },
  m1: { type: "question", video: "masque.mp4", question: "Mais alors, lorsqu'une personne malade éternue sur une autre personne, la <j>transmission</j> de la maladie est :", reponses: ["Indirecte", "Directe"], bonnes: [1], fixe: true, suivant: "m2", faux: "mort1" },
  m2: { type: "question", image: "transmission-moustiques.webp", alt: "Un enfant se fait piquer par des moustiques, puis il est malade", question: "<j>Mode de transmission</j>", reponses: ["Indirecte", "Directe"], bonnes: [0], fixe: true, suivant: "m3", faux: "mort1" },
  m3: { type: "question", image: "transmission-objet.webp", alt: "Un enfant touche une poignée de porte couverte de microbes, puis porte la main à sa bouche", question: "<j>Mode de transmission</j>", reponses: ["Indirecte", "Directe"], bonnes: [0], fixe: true, suivant: "m4", faux: "mort1" },
  m4: { type: "question", image: "transmission-chute.webp", alt: "Un enfant tombe et s'écorche le genou, puis sa plaie gonfle", question: "<j>Mode de transmission</j>", reponses: ["Indirecte", "Directe"], bonnes: [0], fixe: true, suivant: "m5", faux: "mort1" },
  m5: { type: "question", image: "transmission-morsure.webp", alt: "Un zombie mord un enfant, puis ils sont tous les deux zombies", question: "<j>Mode de transmission</j>", reponses: ["Indirecte", "Directe"], bonnes: [1], fixe: true, suivant: "gagne1", faux: "mort1" },
  gagne1: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "Bien, tu as terminé toutes les recherches. Et grâce à toi, nous avons pu identifier le <c>virus</c> responsable de cette pandémie mondiale ainsi que son <j>mode de transmission</j>. Avec les <r>échantillons de sang</r> et le <r>carnet de recherche</r> que tu as rapportés, nous allons pouvoir continuer les recherches pour créer un vaccin contre cette maladie.", suivant: "gagne2" },
  gagne2: { type: "dialogue", fond: EQUIPE, zoom: true, perso: true, texte: "Malheureusement te concernant, l'<v>infection</v> est trop avancée pour pouvoir te sauver... Je suis vraiment désolé.<br>Je vais tenter une dernière chose pour que tu puisses t'en sortir.", suivant: "victoire" },

  /* ---------- Une erreur dans la partie 2 : mort, puis résurrection ---------- */
  mort1: { type: "dialogue", fond: LABO, perso: true, teinte: "rouge", texte: "Je suis désolé, nous ne pourrons pas te sauver à temps...<br>On se retrouvera peut-être un jour de l'autre côté. Adieu.", suivant: "mort2" },
  mort2: { type: "annonce", teinte: "rouge", titre: "Échec de la mission", texte: "Tu es mort (vivant).<br>Recommence et prends le temps de lire avant de répondre.", boutons: [["Recommencer", "ressusciter"]], boutonsFin: [["Recommencer", "bien-joue"]] }, // boutonsFin : deuxième mort, on reprend juste avant de sortir
  ressusciter: { type: "annonce", teinte: "verte", titre: "Ressusciter", texte: "Tu vas pouvoir revenir à la vie et ne pas perdre ta progression, mais pour réussir on va voir si tu te souviens de tout.<br>Sinon il va falloir tout recommencer ! Attention...", boutons: [["Ressusciter", "r1"]] },
  r1: { type: "question", titre: "Question 1", question: "Le <c>patient zéro</c> est :", reponses: ["La première personne à avoir été contaminée par l'agent pathogène", "La première personne à avoir guéri de l'agent pathogène"], bonnes: [0], suivant: "r2", faux: "perdu" },
  r2: { type: "memory", titre: "Question 2", texte: "Associe chaque image à son mot !", paires: 6, suivant: "r3" },
  r3: { type: "question", titre: "Question 3", question: "Je promets de ne <r>RIEN</r> faire au hasard et de faire l'<r>EFFORT</r> de bien lire <r>TOUS</r> les documents avant de répondre ?", reponses: ["Oui !", "Non ?"], bonnes: [0], fixe: true, suivant: "revenu", faux: "perdu" },
  perdu: { type: "annonce", teinte: "rouge", titre: "Dommage", texte: "Sois plus attentif et lis bien <r>tous</r> les documents avant de répondre aux questions !", boutons: [["Recommencer", "bien-joue"]] },
  revenu: { type: "annonce", teinte: "verte", titre: "Ressusciter", texte: "Tu as le droit à une seconde chance.<br>Ne la gaspille pas !", boutons: [["Ressusciter", "danger"]] },

  /* ---------- Bilan : les mots entre crochets sont à replacer ---------- */
  victoire: { type: "annonce", teinte: "verte", titre: "Victoire", texte: "Malheureusement, tu es mort (vivant).<br>Nous n'avons rien pu faire pour te sauver.<br>Pour t'en sortir il faut noter le... <r>BILAN</r> (et les <r>définitions</r>) !", boutons: [["Bilan", "def1"]] },
  def1: { type: "trous", titre: "Définitions", texte: "<p><r>Bactérie :</r> être vivant [unicellulaire] sans [noyau] qui se reproduit de manière [autonome] par [division].</p>", suivant: "def2" },
  def2: { type: "trous", titre: "Définitions", texte: "<p><r>Virus :</r> organisme sans [cellule] possédant de l'[ADN] ou de l'<r>ARN</r> et qui ne peut se reproduire que dans les [cellules] d'un [être vivant].</p>", precedent: "def1", suivant: "def3" },
  def3: { type: "trous", titre: "Définitions", texte: "<p><r>Microbiote :</r> ensemble des [micro-organismes] qui se trouvent à l'[intérieur] et [sur] notre [corps].</p>", precedent: "def2", suivant: "def4" },
  def4: { type: "trous", titre: "Définitions", texte: "<p><r>Pathogène :</r> [pouvant déclencher] une maladie.</p><p><r>Non pathogène :</r> [ne déclenchant pas] une maladie.</p>", precedent: "def3", suivant: "def5" },
  def5: { type: "trous", titre: "Définitions", texte: "<p><r>Contamination :</r> [entrée] des micro-organismes dans l'organisme.</p><p><r>Infection :</r> [multiplication] des micro-organismes pathogènes dans l'organisme.</p>", precedent: "def4", suivant: "def6" },
  def6: { type: "trous", titre: "Définitions", texte: "<p><r>Asepsie :</r> méthode de [prévention] qui vise à [protéger] le corps de toute contamination par des micro-organismes.</p><p><r>Antisepsie :</r> méthode [curative] qui permet de [détruire] les micro-organismes qui se sont déposés dans une plaie.</p>", precedent: "def5", suivant: "def7" },
  def7: { type: "trous", titre: "Définitions", texte: "<p><r>Épidémie :</r> [augmentation rapide] d'une maladie<br>en un lieu donné sur un moment donné.</p><p><r>Pandémie :</r> [épidémie] présente<br>sur une large zone géographique [internationale].</p>", precedent: "def6", suivant: "bilan1" },
  bilan1: { type: "trous", petit: true, titre: "1. Les micro-organismes dans notre environnement", texte: `<p>Les micro-organismes sont des organismes microscopiques : [bactéries, virus, champignons]. Ils sont omniprésents dans l'environnement, y compris sur et à l'intérieur du corps humain ([microbiote]).</p>
      <p>La plupart des micro-organismes hébergés par l'être humain ne sont pas dangereux et nous maintiennent en bonne santé. Certains micro-organismes peuvent entraîner une maladie : ils sont [pathogènes].</p>`, precedent: "def7", suivant: "bilan2" },
  bilan2: { type: "trous", petit: true, titre: "2. La transmission, la contamination et l'infection", texte: `<p>La [transmission] d'un micro-organisme s'effectue [directement] d'un individu à l'autre (toux, rapport sexuel…) ou [indirectement] (aliments, objets contaminés…).</p>
      <p>La peau et les muqueuses sont des barrières naturelles contre les micro-organismes mais ces derniers peuvent cependant franchir ces barrières : c'est la [contamination].</p>
      <p>Après la contamination, les micro-organismes pathogènes trouvent dans notre corps les conditions favorables à leur multiplication : c'est l'[infection].</p>`, precedent: "bilan1", suivant: "bravo" },
  bravo: { type: "annonce", teinte: "verte", titre: "Bravo !", texte: "Tu peux désormais aller aider des camarades.<br>Ou refaire l'activité si tu as loupé quelque chose !", boutons: [["Compléter ma fiche", "completer"], ["Bilan", "recap1"], ["Bonus : jeu de paires", "memory"], ["Bonus : course", "course"], ["Accueil", "accueil"]] },
  /* Relecture : « de » donne les pages dont on reprend le texte complété. */
  recap1: { type: "recap", titre: "Définitions", de: ["def1", "def2", "def3"], precedent: "bravo", suivant: "recap2" },
  recap2: { type: "recap", titre: "Définitions", de: ["def4", "def5"], precedent: "recap1", suivant: "recap2b" },
  recap2b: { type: "recap", titre: "Définitions", de: ["def6", "def7"], precedent: "recap2", suivant: "recap3" },
  recap3: { type: "recap", petit: true, de: ["bilan1"], precedent: "recap2b", suivant: "recap4" },
  recap4: { type: "recap", petit: true, de: ["bilan2"], precedent: "recap3", suivant: "bravo" },
  /* Course infinie. Réglages (vitesse, saut, points) et pseudos : en tête de course.js. */
  course: { type: "course", titre: "Sauve ta peau", texte: "Saute par-dessus les zombies<br>et ramasse les fioles !",
    fioles: [["sang", "Sang du patient zéro : 10 points"], ["rare", "Échantillon de virus : 50 points"]],
    bouton: "Jouer", aide: "Pour sauter : Espace, flèche du haut, clic ou doigt.<br>Appuie longtemps pour sauter plus haut.",
    records: "Records de cet ordinateur", vide: "Aucun record pour l'instant", pseudo: "Ton pseudo :", changer: "En tirer un autre",
    fin: "Contaminé !", mordu: "Un zombie t'a mordu<br>après", attrape: "Un zombie t'a attrapé en plein saut<br>après", perdu: "Perdu !", chute: "Chute dans une crevasse<br>après", choc: "Décharge électrique<br>après", nouveau: "Nouveau record !", rejouer: "Rejouer", pause: "Pause", reprendre: "Reprendre",
    description: "Jeu de course : un scientifique en combinaison court la nuit et saute par-dessus des zombies.", precedent: "bravo" },
  memory: { type: "memory", titre: "Match to win", texte: "Associe chaque image à son mot !", paires: 10, precedent: "bravo", suivant: "bravo" },

  /* « fiche » : questions de la fiche élève concernées. */
  completer: { type: "completer", titre: "Ta fiche est-elle complète ?", texte: "S'il te manque quelque chose, clique sur l'endroit où tu veux retourner.",
    liens: [
      { nom: "Document 1", detail: "Les notes du professeur", fiche: "Questions 1, 4 et 5", vers: "s1" },
      { nom: "Document 2", detail: "Les bactéries", fiche: "Questions 1, 2 et 3", vers: "doc2b" },
      { nom: "Document 2", detail: "Les virus", fiche: "Questions 1 et 4", vers: "doc2v" },
      { nom: "Tableau", detail: "Bactérie, virus et agent inconnu", fiche: "Question 1 et 2e feuille", vers: "tableau-fini" },
      { nom: "Soin", detail: "L'asepsie et l'antisepsie", fiche: "Cahier", vers: "soin-fini" },
      { nom: "Document 3", detail: "La contamination et l'infection", fiche: "Question 4", vers: "doc3" },
      { nom: "Morsure", detail: "Le moment et les symptômes", fiche: "Question 4", vers: "synthese" },
      { nom: "Document 4", detail: "Les modes de transmission", fiche: "Question 5", vers: "doc4" },
      { nom: "Définitions", detail: "Les mots à connaître", fiche: "Cahier", vers: "recap1" },
      { nom: "Bilan", detail: "Ce qu'il faut retenir", fiche: "Cahier", vers: "recap3" },
    ], precedent: "bravo" },
};

/* Jeu de paires : une carte porte l'image, l'autre le mot. [image, description de l'image, mot].
   La « Question 2 » de la résurrection utilise les 6 premières, le bonus les 10. Les 6 premières ne parlent que de la première partie :
   elles ne doivent pas donner les réponses du test que l'élève va refaire (contamination, infection, transmission). */
const PAIRES = [
  ["virus-3d.webp", "Micro-organismes ronds couverts de petites pointes", "<c>Virus</c>"],
  ["bacteries-3d.webp", "Micro-organismes en forme de bâtonnets", "<c>Bactérie</c>"],
  ["division-bacteries.webp", "Une cellule en donne deux, puis quatre, puis huit", "Reproduction autonome par <r>division</r>"],
  ["infection-virus.webp", "De nombreux micro-organismes sortent d'une cellule détruite", "Reproduction par <r>infection d'une cellule</r>"],
  ["sain.svg", "Un visage en bonne santé", "Non pathogène"],
  ["malade.svg", "Un visage malade, avec de la fièvre", "Pathogène"],
  ["contamination-chute.webp", "Un enfant tombe et s'écorche le genou", "<o>Contamination</o> d'une plaie"],
  ["infection-plaie.webp", "Un enfant dont la plaie au genou est gonflée", "<v>Infection</v> d'une plaie"],
  ["transmission-morsure.webp", "Un zombie mord un enfant, puis ils sont tous les deux zombies", "Transmission <j>directe</j>"],
  ["transmission-objet.webp", "Un enfant touche une poignée de porte couverte de microbes, puis porte la main à sa bouche", "Transmission <j>indirecte</j>"],
];
