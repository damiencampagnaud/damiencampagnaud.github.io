/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le centimètre (modèle sculpté en décimètres). 72 cm, la taille du plus grand spécimen. Au clic : la tête plonge et fouille le sable, les pattes s'activent */
export const pose = { large: 150, y: 14, regle: [20, "20 cm"], echelle: ["main", 18, "18 cm"], eau: true, cap: .3 };
export const bete = { taille: 10, vue: [.75, .42, .95], bouge(m, t, a) {
  const g = geste(a, 4.8), v = t * 1.5;
  m("corps0", Z, .008 * sin(t * .6) - .15 * g + .03 * g * sin(a * 3)); m("corps0", Y, .05 * g * sin(a * 1.7)); m("corps1", Z, .15 * g); for (let i = 2; i < 5; i++) m("corps" + i, Z, .02 * g * sin(a * 3 - i * .8));
  for (let i = 0; i < 26; i++) for (const [c, p] of [["_G", 0], ["_D", .5]]) m("patte" + String(i).padStart(2, "0") + c, Z, (.1 + .26 * g) * sin(v - i * .55 + p + 3 * g * a));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("antenne1" + c, Y, s * (.12 * sin(t * .7 + s) + .25 * g * (.4 + sin(a * 2.4)))); m("antenne2" + c, Y, s * (.15 * sin(t * .7 - .8 + s) + .3 * g * (.3 + sin(a * 2.4 - .8)))); m("antenne1" + c, Z, .08 * sin(t * .6 + s) + .5 * g); m("antenne2" + c, Z, -.25 * g); } } };
