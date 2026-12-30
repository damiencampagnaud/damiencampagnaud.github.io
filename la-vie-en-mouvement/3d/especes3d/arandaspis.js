/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le centimètre. Pas de nageoires sur les côtés : seule la queue le fait avancer, le corps roule un peu */
export const pose = { large: 54, y: 8.5, regle: [10, "10 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 7.5, 0], tour: [7, 2, .13] };
export const bete = { taille: 1, vue: [.8, .14, .95], vit: 1, bouge(m, t, a) {
  const g = geste(a, 3), v = t * 4.4;      // au clic : un coup de queue, comme un têtard qui file
  m("tete", Y, (.04 + .07 * g) * sin(v + .9)); m("tronc", X, .06 * sin(v * .5) + .16 * g * sin(a * 4.4)); m("tronc", Z, .22 * g);
  [.07, .13, .2, .28].forEach((q, i) => m("queue" + (i + 1), Y, q * (1 + 1.1 * g) * sin(v - i * .75))); } };
