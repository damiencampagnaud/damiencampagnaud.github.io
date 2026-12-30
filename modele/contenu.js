/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
/* LE SEUL FICHIER À MODIFIER POUR LES TEXTES.
   Une question : q (la question), r (les réponses), ok (le numéro de la bonne, en comptant à partir de 0),
   oui (le retour si c'est juste), non (ce qu'il faut regarder si c'est faux). */
const TITRE = "Sous le volcan";
const INTRO = "Trois questions pour faire monter le magma jusqu'au cratère.";
const FIN = "Le magma est en surface : on l'appelle maintenant la lave.";

const QUESTIONS = [
  { q: "Où le magma est-il stocké avant une éruption ?",
    r: ["Au centre de la Terre", "Dans une chambre magmatique", "Dans le cratère"], ok: 1,
    oui: "Oui. Le réservoir se trouve à quelques kilomètres sous le volcan.",
    non: "Pas encore. Regarde le bas de la coupe." },
  { q: "Qu'est-ce qui fait monter le magma vers la surface ?",
    r: ["Le vent", "L'eau de mer", "Les gaz qu'il contient"], ok: 2,
    oui: "Oui. Les gaz forment des bulles qui poussent le magma, comme dans une bouteille d'eau gazeuse que l'on ouvre.",
    non: "Pas encore. Pense à une bouteille d'eau gazeuse que l'on ouvre." },
  { q: "Un magma très visqueux donne plutôt une éruption…",
    r: ["explosive", "effusive"], ok: 0,
    oui: "Oui. Les gaz restent coincés, la pression augmente, puis tout se libère d'un coup.",
    non: "Pas encore. Si les gaz s'échappent mal, que devient la pression ?" }
];
