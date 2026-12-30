/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le centimètre. Au clic : les pattes s'activent en vague, la tête se lève, les antennes balaient l'eau */
export const pose = { large: 46, y: 7.5, regle: [10, "10 cm"], echelle: ["main", 18, "18 cm"], eau: true, cap: .3 };
export const bete = { taille: 1, vue: [.75, .42, .95], bouge(m, t, a) {
  const g = geste(a, 4.4), v = t * 2;
  m("corps0", Z, .01 * sin(t * .8) + .13 * g); for (let i = 1; i < 5; i++) m("corps" + i, Z, .035 * g + .07 * g * sin(a * 4 - i * .9)); 
  for (let i = 0; i < 20; i++) for (const [c, p] of [["_G", 0], ["_D", .5]]) { const w = v - i * .55 + p + 3 * g * a; m("patte" + String(i).padStart(2, "0") + c, Z, (.1 + .3 * g) * sin(w)); }
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("antenne1" + c, Y, s * (.12 * sin(t * .9 + s) + .25 * g * (.4 + sin(a * 3)))); m("antenne2" + c, Y, s * (.15 * sin(t * .9 - .8 + s) + .3 * g * (.3 + sin(a * 3 - .8)))); m("antenne1" + c, Z, .1 * sin(t * .7 + s) + .15 * g); } } };
