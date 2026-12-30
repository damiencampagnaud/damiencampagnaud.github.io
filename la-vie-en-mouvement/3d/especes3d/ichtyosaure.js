/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Ichthyosaurus communis, Lyme Regis. Unités : mètres. */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 5.4, regle: [1, "1 m"], echelle: ["humain", 1.75, "1,75 m"], eau: true, p: [0, 1.05, 0], cap: .3, y: .8, tour: [1.2, .6, .22] };
/* Clic : trois coups de queue puissants, puis il happe une proie. Modèle sculpté gueule ouverte de 0,22 */
export const bete = { taille: 1, vue: [.6, .1, 1], vit: 1, bouge(m, t, a) {
  const g = geste(a, 3.6), v = 1 + .9 * g, o = i => sin(t * 2.6 - i * .75) * (1 - g) + g * sin(a * 6.5 - i * .75), h = Math.max(0, 1 - Math.abs(a - 2.1) / .55), k = g * h * h * (3 - 2 * h);      // la nage vient de la queue, qui bat de gauche à droite
  m("machoire", Z, .226 - .25 * k); m("tete", Z, .02 * sin(t * .8) + .07 * k);
  m("tete", Y, -.03 * v * o(-1) + .16 * g * sin(a * 2.4)); m("corps1", Y, .05 * v * o(0)); m("corps2", Y, .09 * v * o(1)); m("corps3", Y, .14 * v * o(2)); m("caudale", Y, .2 * v * o(3));
  for (const c of ["_G", "_D"]) { const s = c === "_G" ? 1 : -1; m("avant" + c, X, s * (.1 * sin(t * .9) + .22 * g)); m("avant" + c, Z, .08 * sin(t * .7) - .22 * g); m("arriere" + c, X, s * .08 * sin(t * .9 - 1)); }
} };
