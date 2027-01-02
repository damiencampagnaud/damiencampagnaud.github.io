/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/mini-jeux/ */
/* RÉGLAGES DE L'ÎLE : textes, jeux et places sur les deux cartes. C'est le seul fichier à modifier pour ajouter un jeu (avec son code dans ile.js).
   Les places sont en pixels de la carte : 427 × 240 sur ordinateur, 130 × 484 sur téléphone. */
const TEXTES = {
  ferme: "Termine l'activité", ouvert: "Ouvert", bientot: "Bientôt", record: "Record %n", mode: ", mode %m",
  aide: "Le jeu s'ouvre quand tu as fini l'activité « %a ». Si tu l'as finie sur un autre ordinateur, écris ici le code donné à la fin.",
  faux: "Ce n'est pas le bon code. Il est écrit à la fin de l'activité.",
  vide: "Écris le code donné à la fin de l'activité.",
  sansMemoire: "Ce navigateur n'enregistre rien : le jeu ne peut pas s'ouvrir ici.",
  gagne: "Code juste : le jeu est ouvert !",
  arrive: "Ce mini-jeu arrive bientôt.",
};
/* d'où part le petit scientifique */
const DEPART = { ordinateur: [176, 162], telephone: [70, 172] };
/* vignette : 1280 × 720, elle porte le titre du jeu (outils/mini-jeux/vignettes.html) ; lettres : sans vignette, le nom en pixels dans la fenêtre, une ligne par élément ; lien : « ?ile » fait apparaître « Retour à l'île » dans le jeu ; score : où le jeu range ses records ; modes : le nom de chaque tableau de records, s'il y en a plusieurs
   point : rond sur le chemin ; de, par : le chemin part du point de ce jeu (ou de « depart ») et passe par ces virages. Deux chemins qui se séparent ont leur virage commun écrit dans les deux. */
const JEUX = [
  { id: "nouveaux-alleles", jeu: "Copie conforme", activite: "L'apparition de nouveaux allèles", lien: "/nouveaux-alleles/?ile#copie", vignette: "copie.webp", score: "nouveaux-alleles-copie",
    modes: { "classique-facile": "classique, facile", "classique-normal": "classique, normal", "classique-difficile": "classique, difficile", "rythme-facile": "en rythme, facile", "rythme-normal": "en rythme, normal", "rythme-difficile": "en rythme, difficile" },
    point: "heros",
    ordinateur: { point: [130, 74], de: "depart", par: [[148, 160], [140, 152], [140, 88], [140, 80], [134, 74]] }, telephone: { point: [48, 106], de: "depart", par: [[70, 162], [58, 150], [58, 112], [52, 106]] } },
  { id: "pokemon-evolution", jeu: "À table, Roucarnage !", activite: "Pokémon Évolution", lien: "/pokemon-evolution/?ile#bonus", vignette: "roucarnage.webp", score: "pokemon-evolution-bonus", modes: { normal: "normal", facile: "facile" }, point: "ball",
    ordinateur: { point: [128, 160], de: "depart", par: [[148, 160], [140, 152], [132, 160]] }, telephone: { point: [70, 186], de: "depart", par: [] } },
  { id: "monsieur-lapin", jeu: "Caryotypes, s'il vous plaît", activite: "Qui a tué Monsieur Lapin ?", lien: "/monsieur-lapin/?ile#bonus", vignette: "caryotypes.webp", score: "monsieur-lapin-bonus", point: "lapin",
    ordinateur: { point: [228, 160], de: "depart", par: [] }, telephone: { point: [58, 262], de: "pokemon-evolution", par: [[70, 200], [71, 224], [58, 236]] } },
  { id: "apocalypse", jeu: "Sauve ta peau", activite: "Apocalypse", lien: "/apocalypse/?ile#course", vignette: "sauve-ta-peau.webp", score: "apocalypse-course", point: "danger",
    ordinateur: { point: [294, 169], de: "monsieur-lapin", par: [[252, 160], [288, 160]] }, telephone: { point: [70, 350], de: "monsieur-lapin", par: [[58, 312], [70, 324]] } },
  { id: "la-vie-en-mouvement", jeu: "La vie en mouvement", lettres: ["LA VIE EN", "MOUVEMENT"], bientot: true, point: "ammonite",
    ordinateur: { point: [283, 89], de: "depart", par: [[148, 160], [140, 152], [140, 88], [206, 88], [264, 86]] }, telephone: { point: [66, 404], de: "apocalypse", par: [[71, 386], [62, 398]] } },
];
