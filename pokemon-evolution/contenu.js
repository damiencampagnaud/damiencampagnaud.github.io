/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/pokemon-evolution/ */
"use strict";
/* Tous les textes de « Pokémon Évolution ». C'est le seul fichier à modifier pour changer le contenu.
   <r>mot</r> : mot à retenir, en rouge. Le nom de chaque page est sa clé (SCENES).
   Questions : « bonne » donne la position de la bonne réponse dans la liste écrite ici (0 = la première) ; l'ordre est mélangé à l'écran. */

const NOMS = { chenipan: "Chenipan", salameche: "Salamèche", rafflesia: "Rafflesia",
  girafarig: "Girafarig", roucarnage: "Roucarnage", amonita: "Amonita", relicanth: "Relicanth", mewtwo: "Mewtwo" };

/* ---------- les zones ----------
   docs : les documents à lire avant le combat, dans l'ordre de leur numéro.
   caches : les buissons, du plus loin au plus près. [x, y, largeur] de l'image dans la scène (donnés par outils/pokemon/preparer.swift).
     poke : qui s'y cache (rien = buisson vide) ; sort : où il atterrit [milieu, bas, hauteur] ;
     matiere : ce qui vole quand on fouille (feuille, sable, goutte, plume, caillou) ;
     genre : "ciel" (il vole d'un bord à l'autre) ou "mer" (son ombre nage) : dans ces deux cas on clique sur le Pokémon lui-même.
       "brume" (la montagne) : une ombre passe dans le brouillard du lac, à l'un des endroits de « lieux » [milieu, bas, hauteur], puis s'efface.
       Il faut l'attraper une fois de plus qu'il n'y a de phrases dans « fuites » ; « patience » : la réponse à un clic trop tôt.
   apres : la zone à gagner avant d'entrer dans celle-ci. */
const ZONES = {
  foret: {
    nom: "Forêt de Jade", docs: ["chenipan", "salameche", "rafflesia"], decor: "foret", combat: "combat-foret",
    caches: [
      { image: "buisson3", place: [603, 381, 202], nom: "le buisson du fond", poke: "rafflesia", sort: [852, 482, 104] },
      { image: "buisson2", place: [1014, 328, 248], nom: "le buisson au pied de l'arbre, à droite" },
      { image: "buisson4", place: [306, 424, 226], nom: "le buisson de gauche", poke: "chenipan", sort: [470, 650, 138] },
      { image: "buisson1", place: [840, 416, 280], nom: "le buisson de droite", poke: "salameche", sort: [1092, 652, 172] },
      { image: "buisson5", place: [638, 525, 309], nom: "le buisson le plus proche" },
    ],
  },
  baie: {
    nom: "Baie Azur", docs: ["girafarig", "roucarnage", "amonita", "relicanth"], decor: "baie", combat: "combat-baie", apres: "foret",
    caches: [
      { genre: "ciel", matiere: "plume", place: [742, 176, 216], nom: "le ciel", poke: "roucarnage", sort: [398, 474, 170], apres: "girafarig", loin: "Cet oiseau vole beaucoup trop loin ! Cherche d'abord ailleurs : il finira peut-être par s'approcher." },
      { genre: "mer", matiere: "goutte", place: [462, 398, 150], nom: "l'ombre dans l'eau", poke: "relicanth", sort: [690, 506, 118] },
      { image: "arbustes", place: [971, 389, 309], nom: "les buissons, sous les pins", poke: "girafarig", sort: [902, 592, 214] },
      { image: "rocher", matiere: "caillou", place: [258, 543, 203], nom: "les rochers", vide: "Rien ici, à part des algues." },
      { image: "sable", matiere: "sable", place: [620, 566, 196], nom: "le tas de sable", poke: "amonita", sort: [968, 708, 122] },
      { image: "conque", matiere: "sable", place: [1048, 587, 81], nom: "le gros coquillage", vide: "Rien ici : ce coquillage est vide." },
    ],
  },
  montagne: {
    nom: "Montagne", docs: ["mewtwo"], decor: "montagne", combat: "combat-montagne", apres: "baie",
    caches: [
      { genre: "brume", poke: "mewtwo", sort: [664, 548, 262], lieux: [[470, 470, 118], [842, 484, 136], [640, 516, 158]],
        patience: "Tu ne vois rien d'autre que le brouillard.<br>Observe bien le lac...", fuites: ["Une ombre ! Elle disparaît dans le brouillard...", "Encore l'ombre ! Le brouillard commence à se lever."] },
      { image: "sapin", matiere: "neige", place: [985, 319, 295], nom: "les sapins", vide: "Rien ici : seulement de la neige qui tombe des branches." },
      { image: "eboulis", matiere: "neige", place: [239, 529, 218], nom: "les rochers", vide: "Rien ici : personne derrière ces rochers." },
      { image: "congere", matiere: "neige", place: [769, 579, 217], nom: "le tas de neige", vide: "Rien ici : ce n'est qu'un tas de neige." },
    ],
  },
};

/* ---------- les niveaux ----------
   Les zones de chaque niveau, dans l'ordre. Le labo vient toujours en dernier. */
const NIVEAUX = { "3ème": ["foret", "baie"], "2nde": ["foret", "baie", "montagne"] };

/* ---------- les repères de la carte ----------
   place : la pointe du repère ; pied : où s'arrête Évoli ; image : la vignette ; en pixels de la scène (1280 × 720).
   CHEMINS : la route d'une étape à l'autre, en tracé SVG, d'un « pied » au suivant. */
const REPERES = {
  foret: { nom: "Forêt de Jade", place: [864, 512], pied: [980, 500], image: "foret-fond" },
  baie: { nom: "Baie Azur", place: [372, 206], pied: [474, 224], image: "baie-fond" },
  montagne: { nom: "Montagne", place: [1054, 170], pied: [952, 204], image: "montagne-fond" },
  labo: { nom: "Labo d'Illumis", place: [692, 246], pied: [808, 268] },
};
/* ce que devient Évoli : la pierre, puis le Pokémon obtenu */
const PIERRES = { aquali: ["pierre-eau", "Pierre Eau", "Aquali"], pyroli: ["pierre-feu", "Pierre Feu", "Pyroli"], voltali: ["pierre-foudre", "Pierre Foudre", "Voltali"] };
const CHEN = "Prof Chen", LABO = { titre: "Tes découvertes", valider: "Valider", champ: "Ta découverte", faux: "Ce n'est pas le bon mot.", revoir: "Revoir", garder: "Garder Évoli" };
/* questions de rappel : après une erreur, l'attente en secondes */
const RAPPEL = { secondes: 10, faux: "Ce n'est pas ça.", encore: "Recommencer", juste: "Bonne réponse !" };
const DEPART = [858, 632];
const CHEMINS = {
  "-foret": "M858 632C850 585 905 575 930 550S955 505 980 500",
  "foret-baie": "M980 500C975 410 850 405 770 350S640 335 590 285 530 236 474 224",
  "baie-labo": "M474 224C540 215 590 325 670 335S780 320 808 268",
  "baie-montagne": "M474 224C540 215 590 325 670 335S790 320 815 260 880 215 952 204",
  "montagne-labo": "M952 204C900 208 850 225 808 268",
};

const SCENES = {
  accueil: { type: "titre", titre: "Pokémon Évolution", auteur: "Damien Campagnaud", college: "Collège Jean Jaurès, Cenon", suivant: "avertissement",
    choix: "Choisis ta classe", retour: "Retour" },
  avertissement: { type: "avertissement", titre: "Avant de commencer", bouton: "J'ai compris, c'est parti !", suivant: "bienvenue" },

  /* ---------- la mission, dans le labo du professeur Chen ----------
     ecran : ce que montre le grand écran (bienvenue, mondes, mission, evoli, evolutions). accepter : le bouton qui remplace la flèche. */
  bienvenue: {
    type: "mission", ecran: "bienvenue", suivant: "mission",
    bienvenue: { titre: "Bienvenue !", images: ["pikachu", "salameche", "rafflesia", "amonita"] },
    texte: "Mon nom est Chen ! Les gens m'appellent souvent le <b>Prof Pokémon</b> ! Pour certains, les Pokémon sont des animaux domestiques, pour d'autres, un moyen de combattre. Pour ma part... l'étude des Pokémon est ma profession.",
  },
  mission: {
    type: "mission", ecran: "mondes", precedent: "bienvenue", suivant: "mission-2",
    mondes: [["salameche", "Mon monde"], ["photo-salamandre", "Ton monde"]],
    texte: "Ici, les Pokémon <b>évoluent</b> d'une manière particulière. J'ai cru comprendre que dans ton monde, les scientifiques avaient établi une <r>théorie de l'évolution</r> sur les êtres vivants. C'est fascinant !",
  },
  "mission-2": {
    type: "mission", ecran: "mission", precedent: "mission", suivant: "defi", accepter: "J'accepte la mission !",
    mission: { titre: "Ta mission", question: "La théorie de l'évolution peut-elle s'appliquer aux Pokémon ?" },
    texte: "Mes recherches portent actuellement sur le Pokémon <b>Évoli</b>. Toi qui viens d'un autre univers, peux-tu m'aider ?",
  },

  /* ---------- le rappel des activités précédentes (arbre de parenté, ancêtre commun) ----------
     type « rappel » : avant de recevoir Évoli ; type « piege » : au labo. Une erreur : attente, puis retour à la première question de la page.
     tableau : ce que montre le grand écran pendant la question ; indice : la seule aide après une erreur, selon la classe. */
  defi: {
    type: "mission", ecran: "tableau", precedent: "mission-2", suivant: "rappel", accepter: "C'est parti !",
    tableau: { genre: "photos", titre: "Trois êtres vivants de ton monde", images: [["photo-sardine", "Sardine"], ["photo-chat", "Chat"], ["photo-pigeon", "Pigeon"]] },
    texte: "Avant de te confier Évoli, montre-moi que tu connais bien ton monde !",
  },
  rappel: {
    type: "rappel", suivant: "evoli",
    questions: [
      { q: "Pour savoir si deux espèces sont proches parentes, que compare-t-on ?", r: ["Leurs caractères", "Leur milieu de vie", "Leur mode de vie", "Leur type : feu, eau, plante..."], bonne: 0,
        indice: { "3ème": "Revois l'activité 2 dans ton cahier.", "2nde": "Revois les relations de parenté." },
        tableau: { genre: "photos", titre: "Qui est proche de qui ?", images: [["photo-sardine", "Sardine"], ["photo-chat", "Chat"], ["photo-pigeon", "Pigeon"]] } },
      { q: "Sur cet arbre, que représente le point rouge entre le chat et le pigeon ?", r: ["Leur ancêtre commun", "Le premier chat", "Un pigeon très ancien", "La sardine"], bonne: 0,
        indice: { "3ème": "Revois l'activité 2 dans ton cahier.", "2nde": "Revois les relations de parenté." },
        tableau: { genre: "arbre", titre: "Un arbre de parenté", images: [["photo-sardine", "Sardine"], ["photo-chat", "Chat"], ["photo-pigeon", "Pigeon"]] } },
      { q: "Avec qui l'Homme a-t-il un ancêtre commun ?", r: ["Le chimpanzé et le ver de terre", "Le chimpanzé seulement", "Le ver de terre seulement", "Aucun des deux"], bonne: 0,
        indice: { "3ème": "Revois l'activité 3 dans ton cahier.", "2nde": "Revois les relations de parenté." },
        tableau: { genre: "photos", titre: "L'Homme et deux autres espèces", images: [["photo-chimpanze", "Chimpanzé"], ["homme", "Homme"], ["photo-ver", "Ver de terre"]] } },
    ],
  },
  evoli: {
    type: "mission", ecran: "evoli", precedent: "mission-2", suivant: "evoli-2", cadeau: true,
    evoli: { titre: "Évoli", traits: ["Longues oreilles pointues", "Gros col de fourrure crème", "Rare à l'état sauvage"] },
    texte: "Tiens, prends ce Pokémon avec toi ! On dit qu'Évoli a une <b>structure génétique irrégulière</b>, qui lui permet de s'habituer à tous types d'environnements.",
  },
  "evoli-2": {
    type: "mission", ecran: "evolutions", precedent: "evoli", suivant: "carte",
    evolutions: { titre: "Quelques évolutions d'Évoli", images: [["aquali", "Aquali"], ["voltali", "Voltali"], ["pyroli", "Pyroli"]] },
    texte: "Il peut évoluer en huit espèces différentes à ce jour, selon son environnement. Ceci reste à confirmer... Bonne chance, et reviens me voir avec tes découvertes !",
  },

  /* ---------- la carte ---------- */
  carte: {
    type: "carte", titre: "Carte de Kalos",
    depart: "Va à la rencontre des dresseurs, dans l'ordre des numéros. Fais tes recherches dans chaque zone, puis affronte-les !",
    etapes: { baie: "Red est vaincu ! Prochaine étape : la <r>Baie Azur</r>, où Blue t'attend.", montagne: "Blue est vaincu ! Prochaine étape : la <r>montagne</r>, où Green t'attend.",
      labo: "Tu as vaincu tous les dresseurs ! Rapporte tes découvertes au professeur Chen, dans son labo d'<r>Illumis</r>." },
    ferme: "Pas encore ! Il faut d'abord finir cette étape :",
    entrer: "Y aller", essai: "Essai : tout ouvrir",
    plus: { bouton: "Découvrir Kalos", titre: "La région de Kalos", texte: `<p>Kalos est divisée en trois parties : les Côtes à l'ouest, le Centre, et les Monts à l'est.</p>
      <p>Elles ont chacune leur couleur : bleu, blanc et rouge, dans l'ordre. Comme un certain drapeau !</p>
      <p>La région entière rappelle la forme d'un pentagone. Et sa plus grande ville, Illumis, abrite la Tour Prismatique...</p>` },
  },

  /* ---------- le labo du professeur Chen ----------
     ecran : ce que montre le grand écran (decouvertes, lignee, savants, pierres, choix).
     Les pages « ecrire » : mot = la découverte attendue. Majuscules, accents, article et une lettre fausse sont acceptés.
     niveau : page réservée à ce niveau. suivant et precedent peuvent dépendre du niveau. */
  labo: {
    type: "labo", ecran: "decouvertes", suivant: "decouverte-1",
    texte: "Re-bonjour ! Tu as enfin terminé d'explorer le monde de Kalos ? Dis-moi tout, qu'as-tu découvert sur les différents <r>mécanismes de l'évolution</r> ?",
  },
  "decouverte-1": {
    type: "ecrire", mot: "spéciation", lieu: "foret", precedent: "labo", suivant: "labo-2",
    question: "La première découverte que tu as faite sur l'évolution, dans la forêt :",
    texte: "Écris ta découverte sur le grand écran.",
  },
  "labo-2": {
    type: "labo", ecran: "decouvertes", precedent: "decouverte-1", suivant: "labo-3",
    texte: "Très bien, je vois... L'accumulation de différences génétiques entre des populations peut conduire à l'apparition de nouvelles espèces : c'est la <r>spéciation</r> !",
  },
  "labo-3": {
    type: "labo", ecran: "lignee", precedent: "labo-2", suivant: "labo-4",
    lignee: { titre: "La lignée évolutive de Chenipan", images: [["chenipan", "Chenipan"], ["chrysacier", "Chrysacier", "Niv. 7"], ["papilusion", "Papilusion", "Niv. 10"]] },
    texte: "En effet, on ne peut pas l'appliquer au monde des Pokémon... Ils évoluent en fonction de leur niveau, ou selon des critères bien spécifiques. Leurs évolutions sont définies par leur <b>lignée évolutive</b>.",
  },
  "labo-4": {
    type: "labo", ecran: "decouvertes", precedent: "labo-3", suivant: "decouverte-2",
    texte: "Mais il y a encore de l'espoir pour Évoli, à qui ces règles ne s'appliquent pas. Je t'en dirai un peu plus tout à l'heure. Qu'as-tu découvert de plus ?",
  },
  "decouverte-2": {
    type: "ecrire", mot: "sélection naturelle", lieu: "baie", precedent: "labo-4", suivant: "labo-5",
    question: "Le mécanisme de l'évolution que tu as découvert à la Baie Azur :",
    texte: "Écris ta découverte sur le grand écran.",
  },
  "labo-5": {
    type: "labo", ecran: "savants", precedent: "decouverte-2", suivant: { "3ème": "labo-7", "2nde": "decouverte-3" },
    savants: { titre: "Des scientifiques et leurs idées", images: [["photo-lamarck", "Lamarck"], ["photo-darwin", "Darwin"], ["photo-wallace", "Wallace"]] },
    texte: "Hum, la <r>sélection naturelle</r>... Tous ces scientifiques qui se battent pour leurs idées. Ça m'inspire fortement ! Je rêve d'avoir une théorie à mon nom, un jour.",
  },
  "decouverte-3": {
    type: "ecrire", niveau: "2nde", mot: "dérive génétique", lieu: "montagne", precedent: "labo-5", suivant: "labo-6",
    question: "Le mécanisme de l'évolution que tu as découvert à la montagne :",
    texte: "Et à la montagne, qu'as-tu découvert ? Écris-le sur le grand écran.",
  },
  "labo-6": {
    type: "labo", niveau: "2nde", ecran: "decouvertes", precedent: "decouverte-3", suivant: "labo-7",
    texte: "La <r>dérive génétique</r> ! Le hasard change donc la fréquence des allèles, surtout dans les petites populations. Voilà qui expliquerait bien des choses...",
  },
  "labo-7": {
    type: "labo", ecran: "decouvertes", moumouton: "Un Moumouton", precedent: { "3ème": "labo-5", "2nde": "labo-6" }, suivant: "piege",
    texte: "Mais revenons à nos <b>Moumoutons</b>.",
  },
  piege: {
    type: "piege", suivant: "piege-2",
    questions: [
      { q: "Évoli est-il l'ancêtre commun d'Aquali, Voltali et Pyroli ?", r: ["Non : c'est un individu qui se transforme", "Non : ils n'ont aucun caractère commun", "Oui : ils viennent tous d'Évoli", "Oui : ils se ressemblent"], bonne: 0,
        indice: { "3ème": "Revois ce qu'est un ancêtre commun, dans l'activité 2 de ton cahier.", "2nde": "Revois ce qu'est un ancêtre commun, dans les relations de parenté." },
        tableau: { genre: "evoli", titre: "Évoli et trois de ses évolutions", images: [["aquali", "Aquali"], ["voltali", "Voltali"], ["pyroli", "Pyroli"]] } },
    ],
  },
  "piege-2": {
    type: "labo", ecran: "tableau", precedent: "labo-7", suivant: "labo-8",
    tableau: { genre: "evoli", titre: "Ce n'est pas un arbre de parenté !", images: [["aquali", "Aquali"], ["voltali", "Voltali"], ["pyroli", "Pyroli"]] },
    texte: "Bien vu ! Un <r>ancêtre commun</r> est une <b>population très ancienne</b>, pas un Pokémon que tu tiens dans tes bras !",
  },
  "labo-8": {
    type: "labo", ecran: "decouvertes", precedent: "piege-2", suivant: "labo-9",
    texte: "C'est vrai que les Pokémon ne font pas face aux mêmes adversités que les espèces de ton monde. Et surtout, chez eux, un <b>individu</b> change d'un coup. Chez toi, ce sont les <r>populations</r> qui évoluent, au fil des générations. La <r>théorie de l'évolution</r> ne peut donc pas s'appliquer à Évoli.",
  },
  "labo-9": {
    type: "labo", ecran: "pierres", precedent: "labo-8", suivant: "labo-10",
    texte: "Pendant que tu parcourais Kalos, j'ai fait une découverte : Évoli évolue grâce à des <b>pierres</b> spécifiques. Elles émettent des radiations reliées à un élément : eau, feu, électricité...",
  },
  "labo-10": {
    type: "labo", ecran: "pierres", precedent: "labo-9", suivant: "labo-11",
    texte: "On pourrait croire que les Évolis s'adaptent à leur environnement, mais c'est une erreur. Dommage ! Vu leur grande adaptabilité, la théorie de l'évolution était une solution... élégante.",
  },
  "labo-11": {
    type: "labo", ecran: "choix", precedent: "labo-10",
    choix: { titre: "Mission réussie !", question: "Souhaites-tu faire évoluer ton Évoli ?" },
    texte: "Merci encore, je vais m'intéresser à ça de plus près. Maintenant que tu sais comment faire « évoluer » ton Pokémon, je te laisse décider de ce que tu veux faire avec ton Évoli !",
  },
  evolution: {
    type: "evolution", precedent: "labo-11", suivant: "bilan",
    quoi: "Quoi ? Évoli évolue !",
    fini: "Félicitations ! Ton Évoli a évolué en <b>%s</b> ! Dans ton monde, un individu ne peut pas évoluer d'un coup, grâce à une pierre : ce sont les <r>populations</r> qui évoluent, au fil des générations.",
    garde: "Ton Évoli reste comme il est, et il a l'air ravi !",
  },
  bilan: {
    type: "bilan", titre: "Pour récapituler", sous: "Note ces définitions dans ton cahier.", precedent: "evolution", suivant: "fiche",
    notions: [
      { nom: "Spéciation", dessin: "speciation", texte: "L'accumulation de <r>différences génétiques</r> entre des populations peut conduire à l'apparition de <r>nouvelles espèces</r>." },
      { nom: "Sélection naturelle", dessin: "selection", texte: "Les individus les plus <r>avantagés</r> dans leur milieu survivent et se reproduisent davantage. Leurs caractères deviennent plus <r>fréquents</r>." },
      { nom: "Dérive génétique", dessin: "derive", niveau: "2nde", texte: "La fréquence des allèles change au <r>hasard</r>, surtout dans les <r>petites populations</r>." },
    ],
    evoli: "Évoli, lui, évolue seul, d'un coup, grâce à une pierre : ce n'est <r>pas l'évolution de notre monde</r>.",
  },
  fiche: {
    type: "fiche", titre: "Corrige ton évaluation diagnostique", precedent: "bilan",
    texte: "Reprends ton questionnaire du début et corrige tes réponses.<br>Un doute ? Clique sur un document pour le relire.",
    themes: { chenipan: "Métamorphose", salameche: "Espèce et spéciation", rafflesia: "Linné et le fixisme", girafarig: "Lamarck et la girafe", roucarnage: "Darwin et la sélection", amonita: "Fossiles et biodiversité", relicanth: "« Fossile vivant »", mewtwo: "Dérive génétique" },
    merci: "Merci d'avoir joué !",
  },

  /* ---------- le bonus : la chasse aux Chenipan (règles et réglages dans bonus.js) ----------
     {n}, {faim}... : remplacés par les nombres de la partie ; deux mots entre crochets : singulier, puis pluriel. */
  bonus: {
    type: "bonus", precedent: "fiche", titre: "À table, Roucarnage !", bouton: "Bonus : À table, Roucarnage !",
    regle: "Roucarnage a faim : attrape <b>12</b> Chenipan avant la fin du temps.<br>La chasse dure <b>10</b> générations, avec de moins en moins de temps.<br>Un clic dans le vide te fait perdre 2 secondes.<br>Trois repas manqués et la partie est finie.",
    boutons: { normal: "Normal", facile: "Facile" }, modes: { normal: "mode normal", facile: "mode facile" }, lancer: "À table !", retour: "Retour",
    image: "Des Chenipan verts et bruns posés dans le feuillage", panne: "Le jeu n'a pas pu se charger. Recharge la page pour réessayer.",
    // pendant la partie
    generation: "Génération", manges: "Mangés :", score: "Score :",
    manque: "Repas manqué : {n} sur {faim}.", ponte: "Les survivants deviennent des Papilusion,<br>puis ils pondent.",
    secheresse: "Des années de sécheresse : la forêt brunit.", pluie: "Des années de pluie : la forêt reverdit.", tempete: "Une tempête ! Elle emporte des Chenipan au hasard.",
    repu: "Roucarnage n'a plus faim !", dernierManque: "Dernier repas manqué :<br>la chasse est finie.", perdue: "Roucarnage a trop faim :<br>il part chasser ailleurs.",
    pause: "Pause", attend: "Le temps est arrêté.", reprendre: "Reprendre", quitter: "Quitter le bonus",
    // à la fin
    chasseFinie: "La chasse est finie !", arretee: "Fin de la chasse à la génération {n}", points: "points", niveauAtteint: "niveau", secondes: ["seconde d'avance", "secondes d'avance"], coeurs: ["cœur", "cœurs"],
    prochain: "Niveau {rang} à partir de {n} points.", nouveau: "Nouveau record !",
    foretVerte: "forêt verte", foretBrune: "forêt brune", orage: "tempête", verts: "verts", bruns: "bruns", vertsN: ["vert", "verts"], brunsN: ["brun", "bruns"],
    legende: "Nombre de Chenipan verts et bruns à chaque génération", bulle: "Génération {n} : {verts}, {bruns}",
    cles: "Plein : survivant. Barré : mangé par Roucarnage.", clesOrage: "Vide : emporté par la tempête.", bulleManges: "Génération {n} : mangés, {mv} sur {v} et {mb} sur {b}",
    lecon: "Aucun Chenipan n'a changé de couleur : c'est la population qui a évolué.",
    mutation: "À chaque génération, un petit naît d'une autre couleur que son parent : c'est une mutation, due au hasard.",
    derive: "La tempête, elle, n'a pas choisi : c'est la dérive génétique.", essaie: "Tu peux aussi essayer le mode facile.",
    rejouer: "Rejouer", voirManges: "Qui a été mangé ?", voirCourbe: "Voir la courbe", debut: "Changer de mode",
    records: "Records de cet ordinateur", aucun: "Aucun record pour l'instant.", pseudo: "Ton pseudo :", changer: "Changer",
    pseudos: ["Plume", "Serre", "Griffe", "Fougère", "Chrysalide", "Cocon", "Antenne", "Brindille", "Mousse", "Nectar", "Pollen", "Ramage"],
  },

  /* ---------- zone 1 : la forêt ---------- */
  foret: {
    type: "recherche", zone: "foret", qui: "Red", image: "red",
    accueil: [
      "Salut, je suis <r>Red</r>, dresseur de Pokémon. Le professeur m'a dit que je devais t'aider à étudier les Pokémon de la forêt.",
      "Tu te trouves dans la <r>forêt de Jade</r>. N'hésite pas à fouiller tous les recoins : tu trouveras certainement des Pokémon qui pourront te servir dans tes recherches.",
    ],
    trouve: {
      chenipan: "En fouillant dans les broussailles,<br>un <r>Chenipan</r> apparaît !",
      salameche: "Tu entends des bruits de pas.<br>Tout à coup, tu aperçois un <r>Salamèche</r> !",
      rafflesia: "Dans le fond de la forêt, tu trouves une plante qui bouge.<br>C'est un <r>Rafflesia</r> !",
    },
    vide: "Rien ici, à part des feuilles.",
    ouvrir: "Ouvrir le Pokédex",
    encore: "Cherche encore : il reste des Pokémon à trouver dans la forêt.",
    pret: "Tu as fini tes recherches ? Viens combattre, je testerai tes connaissances !",
    combattre: "Combattre Red",
  },

  chenipan: {
    type: "document", zone: "foret", lu: "chenipan", numero: 1, titre: "Chenipan",
    figure: { genre: "stades", rangees: [
      { titre: "Dans le jeu : l'« évolution » de Chenipan", images: [["chenipan", "Chenipan"], ["chrysacier", "Chrysacier"], ["papilusion", "Papilusion"]] },
      { titre: "Dans notre monde : la métamorphose de Papilio troilus", photo: true, images: [["photo-troilus-chenille", "Chenille"], ["photo-troilus-chrysalide", "Chrysalide"], ["photo-troilus-papillon", "Papillon"]] },
    ] },
    texte: `<p>Chenipan ressemble à une chenille, la larve d'un papillon.</p>
      <p>La chenille devient une chrysalide, puis un papillon : c'est une <r>métamorphose</r>. Au cours de sa vie, l'animal passe d'une forme larvaire à une forme adulte. Au XVIIIe siècle, le scientifique <b>Réaumur</b> a étudié ce phénomène. Le papillon est toujours de la même espèce que la chenille.</p>
      <p>Dans le jeu, Chenipan « évolue » en Chrysacier, puis en Papilusion. On devrait plutôt parler de métamorphose !</p>`,
    plus: { titre: "Réaumur et la chenille", image: ["photo-reaumur", "Portrait gravé de René-Antoine Ferchault de Réaumur"], texte: `<p>Voici ce qu'écrit René-Antoine Ferchault de Réaumur, en vieux français (accroche-toi !) :</p>
      <blockquote>L'insecte qui était chenille « paroît, après quelques instans, crisalide. Il ne faut de même que quelques instans pour que l'insecte qui étoit crisalide, soit papillon. »</blockquote>
      <p>La chenille verte aux gros faux yeux qui ressemble à Chenipan existe vraiment : c'est celle de <b>Papilio troilus</b>, un papillon d'Amérique du Nord.</p><img src="images/photo-chenille-troilus.webp" alt="Chenille verte de Papilio troilus, avec deux grandes taches jaunes et noires qui ressemblent à des yeux">` },
  },

  salameche: {
    type: "document", zone: "foret", numero: 2, titre: "Salamèche", suivant: "salameche-2", large: true,
    sous: "L'apparition d'une nouvelle espèce",
    compare: {
      colonnes: [["Chez les Pokémon", ["salameche", "reptincel", "dracaufeu"], "Salamèche, Reptincel et Dracaufeu"], ["Dans notre monde", ["photo-salamandre"], "Une salamandre tachetée, noire et jaune"]],
      lignes: [
        ["Elle est <b>instantanée</b>", "Elle prend de <b>longues périodes de temps</b>"],
        ["Un <b>individu</b> évolue", "Une <r>population</r> évolue"],
        ["Le Pokémon devient <b>plus fort</b>", "Il n'y a <b>pas de but</b> : l'Homme n'est pas plus évolué qu'une salamandre"],
      ],
    },
  },
  "salameche-2": {
    type: "document", zone: "foret", lu: "salameche", numero: 2, titre: "Salamèche", precedent: "salameche",
    sous: "La spéciation",
    figure: { genre: "speciation", etapes: ["Une population", "Elle se divise en deux sous-populations isolées", "Les différences génétiques s'accumulent", "Deux espèces"] },
    texte: `<p>Selon le biologiste <b>Ernst Mayr</b> (1942), une <r>espèce</r> est un groupe de populations dont les individus peuvent se reproduire entre eux et avoir des petits fertiles. Ils ne le peuvent pas avec ceux des autres groupes.</p>
      <p>Une population peut se diviser en sous-populations <b>isolées</b>, par exemple par un bras de mer. Au cours du temps, elles accumulent des différences génétiques. Quand leurs individus ne peuvent plus se reproduire entre eux, chaque sous-population forme une nouvelle espèce : c'est la <r>spéciation</r>.</p>`,
    plus: { titre: "Et l'espèce chez les Pokémon ?", texte: `<p>Dans le jeu, une espèce de Pokémon a un nom unique, une apparence et un ou deux types (feu, eau, plante...). Salamèche, Reptincel et Dracaufeu sont donc trois espèces différentes.</p>
      <p>Dans notre monde, la définition d'<b>Ernst Mayr</b> est la plus utilisée : elle repose sur la reproduction, pas sur l'apparence.</p>` },
  },

  rafflesia: {
    type: "document", zone: "foret", lu: "rafflesia", numero: 3, titre: "Rafflesia",
    figure: { genre: "duo", images: [["rafflesia", "Rafflesia, dans le jeu"], ["photo-rafflesia", "La vraie Rafflesia arnoldii", true], ["photo-linne", "Carl von Linné", true], ["photo-systema", "Son livre, Systema naturae", true]] },
    texte: `<p>Rafflesia porte le nom d'une vraie plante : <b>Rafflesia arnoldii</b>.</p>
      <p>Ce nom double (le genre, puis l'espèce) suit la méthode de <b>Carl von Linné</b>. Au XVIIIe siècle, il classe les végétaux et les animaux dans son livre <r>Systema naturae</r>. On utilise encore cette méthode aujourd'hui.</p>
      <p>Pour Linné, les espèces ont été créées par Dieu et ne changent jamais : c'est le <r>fixisme</r>. Selon cette idée, la spéciation n'existe pas.</p>`,
    plus: { titre: "Un nom en deux mots", texte: `<p>Donner un nom de genre, puis un nom d'espèce, s'appelle la <b>nomenclature binomiale</b>. Elle permet d'identifier précisément les êtres vivants.</p>
      <p>Le fixisme est le plus souvent <b>créationniste</b> : selon cette croyance, le monde et les espèces ont été créés par Dieu.</p>` },
  },

  "combat-foret": {
    type: "combat", zone: "foret", qui: "Red", image: "red", adversaire: ["pikachu", "Pikachu"], attaque: "Tonnerre", coup: "foudre", victoire: "gagne-foret",
    force: 6, ripostes: [["Éclair", 14, "foudre"], ["Vive-Attaque", 0, "charge"], ["Étincelle", 20, "foudre"], ["Queue de Fer", 18, "charge"], ["Coup d'Jus", 24, "foudre"]], // après chaque bonne réponse : attaque, vie perdue par Évoli (0 = il esquive), effet
    debut: ["Red veut se battre !", "Red envoie Pikachu. À toi de jouer, Évoli !"],
    questions: [
      { q: "Quel phénomène de notre monde, étudié par Réaumur, ressemble à l'évolution de Chenipan ?", r: ["La métamorphose", "La sélection naturelle", "La dérive génétique", "La spéciation"], bonne: 0, doc: "chenipan" },
      { q: "Dans quel livre, qui fait penser au Pokédex, Carl von Linné classe-t-il les êtres vivants ?", r: ["Systema naturae", "Classification", "Phylogénie", "Les êtres vivants"], bonne: 0, doc: "rafflesia" },
      { q: "Selon le fixisme de Linné, les espèces :", r: ["n'évoluent pas", "évoluent lentement", "évoluent rapidement", "évoluent grâce à Dieu"], bonne: 0, doc: "rafflesia" },
      { q: "Contrairement à celle des Pokémon, l'évolution des êtres vivants se fait à l'échelle :", r: ["des populations", "des individus", "des écosystèmes", "des cellules"], bonne: 0, doc: "salameche" },
      { q: "Dans notre monde, quand dit-on que deux individus sont de la même espèce ?", r: ["Ils peuvent se reproduire entre eux et leurs petits sont fertiles", "Ils se ressemblent beaucoup et ils ont la même couleur", "Ils vivent au même endroit et mangent la même chose", "Ils sont du même type : feu, eau, plante..."], bonne: 0, doc: "salameche" },
      { q: "Des populations isolées accumulent des différences génétiques, jusqu'à former de nouvelles espèces. C'est :", r: ["la spéciation", "la métamorphose", "le fixisme", "la sélection naturelle"], bonne: 0, doc: "salameche" },
    ],
  },
  "gagne-foret": {
    type: "dialogue", zone: "foret", qui: "Red", image: "red", suivant: "gagne-foret-2",
    texte: "Bravo ! Tu m'as vaincu ! Tu viens de faire une sacrée découverte ! Quand des populations accumulent des différences génétiques, de nouvelles espèces peuvent apparaître : c'est la <r>spéciation</r>. Note-le !",
  },
  "gagne-foret-2": {
    type: "dialogue", zone: "foret", qui: "Red", image: "red", precedent: "gagne-foret", suivant: "carte",
    texte: "Évoli ressemble tellement aux êtres vivants de ton monde que la <r>théorie de l'évolution</r> pourrait peut-être s'appliquer à lui. Tu devrais rejoindre <b>Blue</b> sur la <b>Baie Azur</b> : il pourrait peut-être te renseigner un peu plus sur cette fameuse théorie.",
  },

  /* ---------- zone 2 : la baie ---------- */
  baie: {
    type: "recherche", zone: "baie", qui: "Blue", image: "blue",
    accueil: [
      "Salut, je suis <r>Blue</r>. T'as déjà dû voir mon rival Red dans la forêt de Jade. Cet incompétent t'a appris quelque chose, au moins ?",
      "Bref, mon grand-père m'a prévenu de ton arrivée. Donc regarde autour de toi, et viens te battre une fois que t'as fait le tour. J'ai pas l'temps, là.",
    ],
    trouve: {
      girafarig: "Un animal au long cou broute des feuilles d'arbres.<br>C'est un <r>Girafarig</r> !",
      roucarnage: "En regardant le ciel, tu observes un oiseau qui s'envole.<br>C'est un <r>Roucarnage</r> !",
      amonita: "Sur la plage, tu découvres un gros coquillage. Le Pokémon à l'intérieur sort et te fait sursauter : c'est un <r>Amonita</r> !",
      relicanth: "En t'approchant de l'océan, tu aperçois une énorme masse dans l'eau. C'est un <r>Relicanth</r> !",
    },
    ouvrir: "Ouvrir le Pokédex",
    encore: "T'as pas fini le tour : il reste des Pokémon à trouver dans la baie.",
    pret: "T'as fait le tour ? Alors viens te battre. J'ai pas l'temps, là.",
    combattre: "Combattre Blue",
  },

  girafarig: {
    type: "document", zone: "baie", lu: "girafarig", numero: 4, titre: "Girafarig",
    figure: { genre: "duo", images: [["girafarig", "Girafarig, dans le jeu"], ["photo-girafe", "Une girafe", true], ["photo-lamarck", "Jean-Baptiste Lamarck", true], ["photo-philosophie", "Son livre, publié en 1809", true]] },
    texte: `<p>Girafarig ressemble à une girafe, l'exemple célèbre de <b>Jean-Baptiste Lamarck</b> (1744-1829).</p>
      <p>Contrairement aux fixistes, Lamarck pense que les espèces se transforment : c'est le <r>transformisme</r>. Selon lui, un animal change au cours de sa vie pour s'adapter à son milieu, puis transmet ces changements à ses petits. C'est la <r>transmission des caractères acquis</r>.</p>
      <p>On sait aujourd'hui qu'une girafe n'allonge pas son cou à force de tirer dessus, et que ses petits n'en hériteraient pas.</p>`,
    video: { youtube: "ylT0AJdE3Qw", titre: "Qu'est-ce que la théorie de Lamarck ?", duree: "1 min 20" }, // lue depuis la chaîne officielle, jamais hébergée ici
    plus: { titre: "Lamarck et la biologie", texte: `<p>Jean-Baptiste Lamarck est un naturaliste français. C'est notamment le fondateur de la <b>biologie</b> en tant que science de la vie.</p>
      <p>Sa théorie, le transformisme, repose sur deux principes :</p>
      <ol><li>l'organisation des êtres vivants devient de plus en plus complexe ;</li><li>ils se diversifient en espèces différentes, en adaptant leur comportement ou leurs organes à leur milieu.</li></ol>` },
  },

  roucarnage: {
    type: "document", zone: "baie", numero: 5, titre: "Roucarnage", suivant: "roucarnage-2",
    sous: "Le voyage de Darwin",
    figure: { genre: "duo", images: [["roucarnage", "Roucarnage, dans le jeu"], ["photo-darwin", "Charles Darwin", true], ["photo-beagle", "Le Beagle, pendant le voyage", true], ["photo-origine", "L'Origine des espèces, 1859", true]] },
    texte: `<p>En 1831, <b>Charles Darwin</b> a 22 ans. Il embarque sur le Beagle pour un tour du monde de près de cinq ans.</p>
      <p>Il observe de nombreuses espèces, actuelles et fossiles. En 1859, il publie <r>L'Origine des espèces</r>.</p>
      <p>Un autre scientifique, <b>Alfred Wallace</b>, a eu la même idée que lui.</p>`,
    plus: { titre: "Alfred Wallace", image: ["photo-wallace", "Photographie d'Alfred Russel Wallace"], texte: `<p>En 1858, Alfred Russel Wallace envoie à Darwin un texte qui décrit la même idée que la sienne.</p>
      <p>Leurs travaux sont présentés ensemble à Londres la même année. L'Origine des espèces paraît un an plus tard.</p>` },
  },
  "roucarnage-2": {
    type: "document", zone: "baie", numero: 5, titre: "Roucarnage", precedent: "roucarnage", suivant: "roucarnage-3",
    sous: "Les pinsons des Galápagos",
    figure: { genre: "duo", images: [["photo-pinsons", "Quatre espèces de pinsons, dans un livre de Darwin", true], ["photo-pinson-gros", "Un pinson au gros bec", true], ["photo-pinson-fin", "Même espèce, bec plus fin", true]] },
    texte: `<p>Aux Galápagos, Darwin récolte des pinsons aux becs différents : il y en a plusieurs espèces.</p>
      <p>Des pinsons de la <b>même espèce</b> s'installent sur une île. Il y a beaucoup de fruits à coque et peu d'insectes. Certains pinsons ont un gros bec, d'autres un bec fin.</p>
      <p>Ceux au gros bec se nourrissent mieux : ils survivent mieux et ont plus de petits, qui héritent de leur bec.</p>
      <p>Au fil des générations, le gros bec devient <b>de plus en plus fréquent</b>.</p>`,
  },
  "roucarnage-3": {
    type: "document", zone: "baie", lu: "roucarnage", numero: 5, titre: "Roucarnage", precedent: "roucarnage-2",
    sous: "La sélection naturelle",
    video: { youtube: "6-7qvnnlhhM", titre: "Qu'est-ce que la théorie de Darwin ?", duree: "1 min 21" },
    figure: { genre: "generations", etapes: ["Au départ, les becs sont différents", "Les gros becs ont plus de petits", "Le gros bec est devenu fréquent"],
      milieux: ["Beaucoup de <b>fruits à coque</b>,<br>peu d'insectes", "Peu de fruits à coque,<br>beaucoup d'<b>insectes</b>"], changer: ["Changer le milieu", "Revenir au premier milieu"],
      ensuite: ["Le milieu vient de changer", "Les becs fins ont plus de petits", "Le bec fin est devenu fréquent"] },
    texte: `<p>Les individus d'une même espèce sont différents, à cause de <b>mutations</b> dues au hasard et du <b>brassage génétique</b> lors de la reproduction sexuée.‍‌‌‌‍‌‌‍‌‌‌‌‍‍‌‍‍‌‌‍‌‌‍‍‌‍‍‌</p>
      <p>Dans un milieu donné, les plus avantagés survivent et se reproduisent davantage. Ils transmettent leurs caractères à leurs descendants : c'est la <r>sélection naturelle</r>.</p>
      <p>Si le <b>milieu change</b>, ce ne sont plus les mêmes qui sont avantagés. Essaie avec les pinsons !</p>`,
    plus: { titre: "Toutes les espèces évoluent", texte: `<p>Darwin a étudié surtout des animaux et des végétaux. Depuis, les scientifiques ont montré que toutes les espèces évoluent, même les bactéries !</p>
      <p>Au cours des temps géologiques (des milliers à des millions d'années), de nouvelles espèces apparaissent et d'autres disparaissent.</p>` },
  },

  amonita: {
    type: "document", zone: "baie", lu: "amonita", numero: 6, titre: "Amonita",
    figure: { genre: "duo", images: [["amonita", "Amonita, dans le jeu"], ["photo-ammonite", "Ammonite fossile", true], ["photo-nautile", "Nautile, vivant aujourd'hui", true]] },
    texte: `<p>Amonita ressemble à une <b>ammonite</b>, un mollusque marin disparu.</p>
      <p>Les ammonites ont existé pendant plus de 300 millions d'années et ont formé des milliers d'espèces. Elles ont disparu il y a 66 millions d'années, en même temps que de nombreux dinosaures.</p>
      <p>Les fossiles montrent que la biodiversité change sans cesse. Les espèces actuelles ne sont qu'une <r>petite fraction</r> de toutes celles qui ont existé.</p>
      <p>Dans le jeu, son fossile s'appelle « Nautile ». C'est une erreur : le nautile vit encore aujourd'hui !</p>`,
    plus: { titre: "Des fossiles pour dater les roches", texte: `<p>Les ammonites ont vécu du Dévonien à la fin du Crétacé, dans des milieux marins très variés.</p>
      <p>Leurs espèces se sont succédé au cours du temps. Trouver l'une d'elles dans une roche aide donc à connaître son âge : les ammonites sont des <b>marqueurs des temps géologiques</b>.</p>` },
  },

  relicanth: {
    type: "document", zone: "baie", lu: "relicanth", numero: 7, titre: "Relicanth",
    figure: { genre: "duo", images: [["relicanth", "Relicanth, dans le jeu"], ["photo-coelacanthe", "Cœlacanthe actuel (reconstitution)", true], ["photo-coelacanthe-fossile", "Cœlacanthe fossile", true]] },
    texte: `<p>Relicanth ressemble au <b>cœlacanthe</b>. On croyait ce poisson disparu depuis 66 millions d'années, jusqu'à ce qu'on en pêche un en 1938 !</p>
      <p>Il ressemble beaucoup à ses ancêtres fossiles. On l'appelle donc souvent « fossile vivant », même dans le Pokédex.</p>
      <p>Ce terme est <r>trompeur</r> : il laisse croire que le cœlacanthe n'a pas évolué. Son apparence a peu changé, mais son ADN a continué à se modifier. Les créationnistes utilisent ce terme pour nier l'évolution.</p>`,
    plus: { titre: "Un poisson des profondeurs", texte: `<p>Le cœlacanthe vit le plus souvent entre 180 et 250 mètres de profondeur. Il peut atteindre 2 mètres de long et 100 kg. On en connaît aujourd'hui deux espèces.</p>
      <p>Il appartient au même grand groupe que les ancêtres des premiers vertébrés à quatre pattes.</p>` },
  },

  "combat-baie": {
    type: "combat", zone: "baie", qui: "Blue", image: "blue", adversaire: ["carapuce", "Carapuce"], attaque: "Pistolet à O", coup: "eau", victoire: "gagne-baie",
    force: 12, ripostes: [["Écume", 14, "eau"], ["Tour Rapide", 0, "charge"], ["Morsure", 20, "charge"], ["Vibraqua", 18, "eau"], ["Coud'Krâne", 24, "charge"]], // après chaque bonne réponse : attaque, vie perdue par Évoli (0 = il esquive), effet
    debut: ["Blue veut se battre !", "Blue envoie Carapuce. À toi de jouer, Évoli !"],
    questions: [
      { q: "Selon Lamarck, comment les espèces évoluent-elles ?", r: ["Les individus transmettent à leurs petits les changements acquis au cours de leur vie", "Les individus les plus avantagés se reproduisent davantage", "Les espèces n'évoluent pas", "Les espèces évoluent au hasard"], bonne: 0, doc: "girafarig" },
      { q: "Quel mécanisme majeur de l'évolution Charles Darwin a-t-il proposé ?", r: ["La sélection naturelle", "La spéciation", "La métamorphose", "La dérive génétique"], bonne: 0, doc: "roucarnage" },
      { q: "D'où viennent les différences entre les individus d'une même espèce ?", r: ["Des mutations et du brassage génétique", "Des efforts de chaque individu", "De l'âge des individus", "De leur niveau, comme les Pokémon"], bonne: 0, doc: "roucarnage" },
      { q: "Quand il y a beaucoup de fruits à coque, pourquoi le gros bec devient-il de plus en plus fréquent ?", r: ["Les pinsons au gros bec ont plus de petits, qui héritent de leur bec", "Les pinsons font grossir leur bec en mangeant, puis le transmettent", "Les pinsons au bec fin se métamorphosent pour avoir un gros bec", "Les pinsons décident tous d'avoir un gros bec pour mieux manger"], bonne: 0, doc: "roucarnage" },
      { q: "L'étude des fossiles montre que la biodiversité actuelle est :", r: ["une petite fraction de la biodiversité passée", "une grande fraction de la biodiversité passée", "aussi importante que la biodiversité passée", "aussi importante que le nombre de Pokémon"], bonne: 0, doc: "amonita" },
      { q: "Pourquoi ne faut-il plus parler de « fossile vivant » ?", r: ["Ce terme laisse croire que ces espèces n'ont pas évolué", "Ces espèces ont toutes disparu", "On n'a jamais trouvé leurs fossiles", "Ces espèces évoluent plus vite que les autres"], bonne: 0, doc: "relicanth" },
    ],
  },
  "gagne-baie": {
    type: "dialogue", zone: "baie", qui: "Blue", image: "blue", suivant: "gagne-baie-2",
    texte: "Mouais, tu m'as battu, de peu en plus. J'étais pas à fond, t'façon. Bref, c'est bien, t'as compris que le mécanisme de la <r>sélection naturelle</r> jouait un rôle majeur dans l'évolution des espèces.",
  },
  "gagne-baie-2": {
    type: "dialogue", zone: "baie", qui: "Blue", image: "blue", precedent: "gagne-baie", suivant: "carte",
    texte: "Dépêche-toi de retourner voir le prof pour faire part de tes 2 découvertes. J'suis certain qu'il sera content de te revoir.",
    selon: { "2nde": "Avant de retourner voir le prof, passe donc par la <b>montagne</b>. <b>Green</b> s'y promène, elle cherche un Pokémon légendaire. Moi, j'ai pas l'temps." }, // à la place de « texte », pour ce niveau
  },

  /* ---------- zone 3 : la montagne (2nde seulement) ---------- */
  montagne: {
    type: "recherche", zone: "montagne", qui: "Green", image: "green",
    accueil: [
      "Hey, salut ! Moi c'est <r>Green</r>, j'ai enfin réussi à retrouver mon chemin dans cette montagne. Il paraît qu'un Pokémon légendaire se trouve dans le coin. Je voulais absolument le voir !",
      "C'est Blue qui t'envoie ? Je connais rien à la théorie de l'évolution, moi, désolée. Mais si tu m'aides à découvrir où se trouve le Pokémon légendaire, je pourrai peut-être faire un effort.",
      "Cela risque de ne pas être facile, il va falloir de la patience. Il doit apparaître aux alentours du <b>lac</b>, devant nous.",
    ],
    trouve: { mewtwo: "Dans le fort brouillard de la montagne, un être légendaire apparaît devant toi : <r>Mewtwo</r> !" },
    ouvrir: "Ouvrir le Pokédex",
    encore: "Il va falloir de la patience. Le Pokémon légendaire doit apparaître aux alentours du lac.",
    lire: "Le Pokémon légendaire, c'était lui ! Ouvre vite ton Pokédex.",
    pret: "Alors, tu sais tout sur Mewtwo ? Viens te battre, je veux voir ce que tu as appris !",
    combattre: "Combattre Green",
  },

  mewtwo: {
    type: "document", zone: "montagne", lu: "mewtwo", numero: 8, titre: "Mewtwo",
    figure: { genre: "derive", images: [["mewtwo", "Mewtwo, dans le jeu"], ["mew", "Mew, dans le jeu"]],
      titre: "Fréquence d'un allèle (simulation)", axe: "Générations", petite: "10 individus", grande: "1 000 individus", bouton: "Relancer le hasard",
      alt: "Courbes simulées sur 40 générations. Dans la population de 1 000 individus, la fréquence de l'allèle reste proche de 50 %. Dans celle de 10 individus, elle change beaucoup, au hasard." },
    texte: `<p>Un <b>allèle</b> est une version d'un gène. Les allèles sont le résultat de mutations, des modifications de l'<b>ADN</b>.</p>
      <p>Chaque parent ne transmet que la moitié de ses allèles, et certains individus n'ont pas de descendants. La fréquence des allèles change donc au hasard d'une génération à l'autre : c'est la <r>dérive génétique</r>.</p>
      <p>Plus la population est petite, plus la dérive est marquée. Imagine s'il ne restait que dix <b>Mew</b> !</p>
      <p>Elle ne dépend pas de l'avantage donné par un allèle, contrairement à la sélection naturelle.</p>`,
    plus: { titre: "Mew, Mewtwo et leurs allèles", texte: `<p><b>Dans le Pokédex :</b> autrefois, les Mew étaient nombreux, mais tous auraient disparu sauf un. L'ADN de Mewtwo est presque le même que celui de Mew.</p>
      <p><b>D'où vient le hasard ?</b> Par exemple, de la rencontre d'un spermatozoïde et d'un ovule, dans le cas d'une reproduction sexuée.</p>
      <p><b>Qui l'a étudiée ?</b> Entre autres, <b>Motoo Kimura</b>, qui a montré son importance en 1968.</p>` },
  },

  "combat-montagne": {
    type: "combat", zone: "montagne", qui: "Green", image: "green", adversaire: ["bulbizarre", "Bulbizarre"], attaque: "Tranch'Herbe", coup: "feuilles", victoire: "gagne-montagne",
    force: 18, ripostes: [["Charge", 18, "charge"], ["Fouet Lianes", 0, "feuilles"], ["Balle Graine", 26, "feuilles"], ["Damoclès", 32, "charge"]], // après chaque bonne réponse : attaque, vie perdue par Évoli (0 = il esquive), effet
    debut: ["Green veut se battre !", "Green envoie Bulbizarre. À toi de jouer, Évoli !"],
    questions: [
      { q: "Qu'est-ce qu'un allèle ?", r: ["Une version d'un gène", "Une version d'un chromosome", "Une portion d'un gène", "Une portion d'un chromosome"], bonne: 0, doc: "mewtwo" },
      { q: "Les allèles sont le résultat de mutations qui touchent :", r: ["l'ADN", "les organites", "les enzymes", "la membrane"], bonne: 0, doc: "mewtwo" },
      { q: "Quel mécanisme change au hasard la fréquence des allèles au fil des générations ?", r: ["La dérive génétique", "La sélection naturelle", "La spéciation", "La métamorphose"], bonne: 0, doc: "mewtwo" },
      { q: "Dans quelle population la dérive génétique est-elle la plus marquée ?", r: ["Une population de 10 individus", "Une population de 1 000 individus", "Une population de 100 000 individus", "Elle est la même dans toutes les populations"], bonne: 0, doc: "mewtwo" },
      { q: "Contrairement à la sélection naturelle, la dérive génétique :", r: ["ne dépend pas de l'avantage donné par un allèle", "ne change pas la fréquence des allèles", "choisit toujours les meilleurs allèles", "ne touche que les grandes populations"], bonne: 0, doc: "mewtwo" },
    ],
  },
  "gagne-montagne": {
    type: "dialogue", zone: "montagne", qui: "Green", image: "green", suivant: "gagne-montagne-2",
    texte: "Bon ok, j'abandonne ! La <r>dérive génétique</r>, c'est un mécanisme intéressant ! J'y connais pas grand-chose, mais il se pourrait que le professeur Chen puisse t'en dire un peu plus.",
  },
  "gagne-montagne-2": {
    type: "dialogue", zone: "montagne", qui: "Green", image: "green", precedent: "gagne-montagne", suivant: "carte",
    texte: "Il est toujours enfermé dans son <b>labo à Illumis</b>, tu devrais y aller pour lui faire part de ton voyage.",
  },

  /* ---------- centre Pokémon : après un K.O. ---------- */
  infirmiere: {
    type: "soin", qui: "Infirmière Joëlle", image: "infirmiere", secondes: 10,
    attente: "Bienvenue au centre Pokémon, merci de patienter le temps que je m'occupe de remettre votre Pokémon en état.",
    fini: "Votre Pokémon est enfin soigné ! Vous pouvez reprendre la route. Mais soyez plus attentif cette fois-ci !",
    relire: "Relire le Document", retour: "Retourner au combat",
  },
};

/* ---------- le combat ---------- */
const COMBAT = {
  attaques: ["Charge", "Vive-Attaque", "Morsure", "Bélier", "Ball'Ombre", "Météores"], // celles d'Évoli, une par bonne réponse ; la dernière sert toujours à finir le combat (six questions au plus)
  utilise: "%s utilise %a !", ko: "%s est K.O. !", fuite: "Fuite",
  riposte: "%s riposte : %a !", esquive: "Évoli esquive !", tient: "Évoli tient bon !", faible: "Évoli est à bout de forces... Tiens bon !",
  depart: 5, niveau: "Niv. %n", // Évoli gagne un niveau par question du combat gagné, et les garde
  experience: "Évoli gagne de l'expérience !", monte: "Évoli passe au <b>niveau %n</b> !",
};

const AVERTISSEMENT = `<p class="attention">Les personnages, le thème « Pokémon ® » et ses marques dérivées sont la propriété de © Nintendo, The Pokémon Company, Game Freak et Creatures. Cette activité n'est pas une production officielle de Pokémon. Elle est gratuite et son but est pédagogique, sans but lucratif.</p>`;
/* Page « Avant de commencer » : le texte ci-dessus, entouré de ces deux paragraphes. */
const AVANT = `<p>Cette activité a été conçue par <strong>Damien Campagnaud</strong>, collège Jean Jaurès de Cenon, pour des cours de SVT de 3ème et de 2nde.</p>`;
const APRES = `<p>Les Pokémon sont imaginaires. Les documents, eux, présentent de vrais êtres vivants et de vrais scientifiques.</p>
  <p>Tu peux couper le son et les animations avec les boutons en bas de la page.</p>`;
const DROITS = `<p>Activité, textes, programme et décors 3D : © 2026 Damien Campagnaud. Tous droits réservés.</p>`;
const COMMONS = (f, auteur, licence) => `${auteur}, ${licence}, <a href="https://commons.wikimedia.org/wiki/File:${encodeURIComponent(f.replace(/ /g, "_"))}" target="_blank" rel="noopener">Wikimedia Commons</a>`;
const INATURALIST = (n, auteur, licence) => `${auteur}, ${licence}, <a href="https://www.inaturalist.org/observations/${n}" target="_blank" rel="noopener">iNaturalist</a>`;
const CREDITS = [
  { quoi: "Pokémon (images des jeux et cris)", source: "© Nintendo, The Pokémon Company, Game Freak, Creatures, via PokeAPI et Pokémon Showdown" },
  { quoi: "Pokémon en 3D (modèles, mouvements ajoutés pour l'activité)", source: "modèle 3D © Nintendo, The Pokémon Company, Game Freak, Creatures, via <a href='https://github.com/Pokemon-3D-api/assets' target='_blank' rel='noopener'>Pokemon 3D API</a>" },
  { quoi: "Chenipan, Papilusion et Roucarnage du bonus (images de Pokémon Émeraude ; le Chenipan brun est recoloré pour l'activité)", source: "© Nintendo, The Pokémon Company, Game Freak, Creatures, via PokeAPI" },
  { quoi: "Bonus « À table, Roucarnage ! » : modèle simplifié (deux couleurs, un seul parent, des mutations bien plus fréquentes que dans la nature)", source: "Vue « Qui a été mangé ? » inspirée d'<a href='https://evoluscope.fr/inselect/' target='_blank' rel='noopener'>InSelect</a> (Evoluscope)" },
  { quoi: "Affichage de la 3D", source: "<a href='https://threejs.org/' target='_blank' rel='noopener'>three.js</a>, bibliothèque libre (licence MIT)" },
  { quoi: "Carte de Kalos (agrandie)", source: "© Nintendo, The Pokémon Company, Game Freak, Creatures (Pokémon X et Y), via Poképédia" },
  { quoi: "Red, Blue, Green et le professeur Chen (images animées pour l'activité)", source: "© Nintendo, The Pokémon Company, Game Freak, Creatures (Pokémon Let's Go), via Poképédia" },
  { quoi: "L'infirmière Joëlle", source: "© Nintendo, The Pokémon Company, Game Freak, Creatures (dessin animé Pokémon)" },
  { quoi: "Chenille de Papilio troilus", source: COMMONS("Spicebush Swallowtail caterpillar (Papilio troilus).jpg", "Abigail Staffelbach", "CC0") },
  { quoi: "Chrysalide de Papilio troilus (recadrée)", source: INATURALIST(386169200, "kristinpiston", "CC0") },
  { quoi: "Papilio troilus adulte (recadré)", source: INATURALIST(363432021, "David Dodd", "CC BY") },
  { quoi: "Salamandre tachetée", source: COMMONS("Feuersalamander-salamandra-salamandra.jpg", "Holger Krisp", "CC BY 3.0") },
  { quoi: "Rafflesia arnoldii", source: COMMONS("Rafflesia arnoldi - panoramio.jpg", "Lentera Merah", "CC BY-SA 3.0") },
  { quoi: "Portrait de Réaumur (recadré)", source: COMMONS("Réaumur.jpg", "Johann Martin Bernigeroth", "domaine public") },
  { quoi: "Portrait de Carl von Linné", source: COMMONS("Carl von Linné.jpg", "Alexander Roslin", "domaine public") },
  { quoi: "Page de titre de Systema naturae", source: COMMONS("Systema naturae.jpg", "Carl von Linné", "domaine public") },
  { quoi: "Girafe", source: COMMONS("Giraffe feeding - Uganda Wildlife Educational Centre.jpg", "Elisha Muwanguzi", "CC BY-SA 4.0") },
  { quoi: "Portrait de Lamarck", source: COMMONS("Jean-Baptiste Lamarck.jpg", "Ambroise Tardieu, 1824", "domaine public") },
  { quoi: "Page de titre de Philosophie zoologique", source: COMMONS('Title Page of Lamarck, "Philosophie Zoologique...," Wellcome L0033032.jpg', "Wellcome Collection", "CC BY 4.0") },
  { quoi: "Portrait de Charles Darwin", source: COMMONS("Charles-Darwin-31.jpg", "George Richmond", "domaine public") },
  { quoi: "Le Beagle en Terre de Feu", source: COMMONS("HMS Beagle by Conrad Martens.jpg", "Conrad Martens", "domaine public") },
  { quoi: "Page de titre de L'Origine des espèces", source: COMMONS("Origin of Species 1859 title page.jpg", "John Murray, éditeur", "domaine public") },
  { quoi: "Alfred Russel Wallace", source: COMMONS("Alfred Russel Wallace Maull&Fox BNF Gallica.jpg", "Maull & Fox", "domaine public") },
  { quoi: "Sardine (Sardina pilchardus, recadrée)", source: INATURALIST(36113843, "Duarte Frade", "CC BY") },
  { quoi: "Chat (recadré)", source: `Alvesgaspar, CC BY-SA 3.0, <a href="https://commons.wikimedia.org/wiki/File:Cat_November_2010-1a.jpg" target="_blank" rel="noopener">Wikimedia Commons</a>` },
  { quoi: "Pigeon (Columba livia, recadré)", source: INATURALIST(422667682, "Louis Aureglia", "CC BY") },
  { quoi: "Chimpanzé (Pan troglodytes)", source: INATURALIST(127958395, "Wairambar Rainforest", "CC BY") },
  { quoi: "Ver de terre (Lumbricus terrestris, recadré)", source: INATURALIST(343538099, "Jonas V.", "CC BY") },
  { quoi: "Becs de pinsons des Galápagos, publiés dans le Journal de voyage de Darwin", source: COMMONS("Darwin's finches by Gould.jpg", "John Gould", "domaine public") },
  { quoi: "Pinson au gros bec (Geospiza fortis, recadré)", source: INATURALIST(37146436, "zygy", "CC0") },
  { quoi: "Pinson au bec plus fin (Geospiza fortis, recadré)", source: INATURALIST(331039146, "Chris Kirby-Lambert", "CC BY") },
  { quoi: "Ammonite fossile (Dactylioceras)", source: COMMONS("Dactylioceras 01.jpg", "Kevmin", "CC BY-SA 3.0") },
  { quoi: "Nautile", source: COMMONS("Nautilus-JB-01.jpg", "J. Baecker", "domaine public") },
  { quoi: "Cœlacanthe actuel, reconstitution (Latimeria chalumnae)", source: COMMONS("Latimeria chalumnae zoological reconstruction - oblique front view by Sebastian Brandt (Reco-Brandt).jpg", "Sebastian Brandt", "CC BY 4.0") },
  { quoi: "Vidéos « Qu'est-ce que la théorie de Lamarck ? » et « Qu'est-ce que la théorie de Darwin ? »", source: "© France Télévisions, C'est pas sorcier, lues depuis la chaîne officielle sur YouTube : <a href='https://www.youtube.com/watch?v=ylT0AJdE3Qw' target='_blank' rel='noopener'>Lamarck</a>, <a href='https://www.youtube.com/watch?v=6-7qvnnlhhM' target='_blank' rel='noopener'>Darwin</a>" },
  { quoi: "Cœlacanthe fossile (Undina penicillata)", source: COMMONS("Undina penicillata 37834.jpg", "Ghedoghedo", "CC BY-SA 4.0") },
];
