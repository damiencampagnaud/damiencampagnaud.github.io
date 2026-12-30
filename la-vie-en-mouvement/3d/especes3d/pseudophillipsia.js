/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le centimètre ; 3 cm : taille estimée. Pattes et antennes supposées, comme sur trilobite.js. Au clic : la tête se lève, les pattes s'activent en vague */
export const pose = { large: 46, y: 7.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, cap: .3 };
export const bete = { taille: 1, vue: [.75, .42, .95], bouge(m, t, a) {
  const g = geste(a, 4.4), v = t * 2;
  m("corps0", Z, .01 * sin(t * .8) + .13 * g); for (let i = 1; i < 5; i++) m("corps" + i, Z, .03 * g + .05 * g * sin(a * 4 - i * .9));
  for (let i = 0; i < 19; i++) for (const [c, p] of [["_G", 0], ["_D", .5]]) m("patte" + String(i).padStart(2, "0") + c, Z, (.1 + .3 * g) * sin(v - i * .55 + p + 3 * g * a));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("antenne1" + c, Y, s * (.12 * sin(t * .9 + s) + .4 * g * sin(a * 3))); m("antenne2" + c, Y, s * (.15 * sin(t * .9 - .8 + s) + .45 * g * sin(a * 3 - .8))); m("antenne1" + c, Z, .1 * sin(t * .7 + s) + .15 * g); } } };
