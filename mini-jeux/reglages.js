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
  gagne: "%j : le jeu est ouvert.",
};
/* l'état des jeux en lettres pixel, en majuscules : une ligne par élément */
const ETATS_PIXELS = { ferme: ["TERMINE", "L'ACTIVITÉ"], ouvert: ["OUVERT"], bientot: ["BIENTÔT"], record: ["RECORD %n"], normal: "MODE NORMAL", facile: "MODE FACILE" };
/* d'où part le petit scientifique */
const DEPART = { ordinateur: [176, 162], telephone: [70, 172] };
/* lettres : le nom écrit en pixels, une ligne par élément (d'autres lignes possibles sur téléphone) ; lien : « ?ile » fait apparaître « Retour à l'île » dans le jeu ; score : où le jeu range ses records
   vignette : centre de l'image ; point : rond sur le chemin ; de, par : le chemin part du point de ce jeu (ou de « depart ») et passe par ces virages */
const JEUX = [
  { id: "nouveaux-alleles", jeu: "Le mémory des mutations", lettres: ["LE MÉMORY", "DES MUTATIONS"], activite: "L'apparition de nouveaux allèles", lien: "/nouveaux-alleles/?ile#memory", vignette: "memory.webp", score: "", point: "heros",
    ordinateur: { vignette: [34, 80], point: [130, 74], de: "depart", par: [[148, 160], [140, 152], [140, 80], [134, 74]] }, telephone: { vignette: [98, 96], point: [48, 106], de: "depart", par: [[70, 162], [58, 150], [58, 112], [52, 106]] } },
  { id: "pokemon-evolution", jeu: "À table, Roucarnage !", lettres: ["À TABLE,", "ROUCARNAGE !"], activite: "Pokémon Évolution", lien: "/pokemon-evolution/?ile#bonus", vignette: "roucarnage.webp", score: "pokemon-evolution-bonus", point: "ball",
    ordinateur: { vignette: [34, 170], point: [128, 160], de: "depart", par: [[148, 160], [140, 152], [132, 160]] }, telephone: { vignette: [31, 183], point: [70, 186], de: "depart", par: [] } },
  { id: "monsieur-lapin", jeu: "Caryotypes, s'il vous plaît", lettres: ["CARYOTYPES,", "S'IL VOUS PLAÎT"], activite: "Qui a tué Monsieur Lapin ?", lien: "/monsieur-lapin/?ile#bonus", vignette: "caryotypes.webp", score: "monsieur-lapin-bonus", point: "lapin",
    ordinateur: { vignette: [190, 217], point: [228, 160], de: "depart", par: [] }, telephone: { lettres: ["CARYOTYPES,", "S'IL VOUS", "PLAÎT"], vignette: [98, 262], point: [58, 262], de: "pokemon-evolution", par: [[70, 200], [71, 224], [58, 236]] } },
  { id: "apocalypse", jeu: "Sauve ta peau", lettres: ["SAUVE TA PEAU"], activite: "Apocalypse", lien: "/apocalypse/?ile#course", vignette: "sauve-ta-peau.webp", score: "apocalypse-course", point: "danger",
    ordinateur: { vignette: [395, 158], point: [294, 169], de: "monsieur-lapin", par: [[252, 160], [288, 160]] }, telephone: { vignette: [31, 342], point: [70, 350], de: "monsieur-lapin", par: [[58, 312], [70, 324]] } },
  { id: "la-vie-en-mouvement", jeu: "La vie en mouvement", lettres: ["LA VIE EN", "MOUVEMENT"], bientot: true, point: "ammonite",
    ordinateur: { vignette: [394, 74], point: [283, 89] }, telephone: { vignette: [102, 410], point: [66, 404] } },
];
