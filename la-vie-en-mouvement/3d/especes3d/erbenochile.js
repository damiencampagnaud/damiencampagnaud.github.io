/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le centimètre. 4 cm sans les épines : taille estimée. Au clic : il se dresse et pivote, ses yeux en tour balaient l'horizon */
export const pose = { large: 46, y: 7.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, cap: .3 };
export const bete = { taille: 1, vue: [.75, .36, .95], bouge(m, t, a) {
  const g = geste(a, 4.6), v = t * 2;
  m("corps0", Y, .32 * g * sin(a * 1.7)); m("corps0", Z, .01 * sin(t * .8) + .14 * g); for (let i = 1; i < 5; i++) { m("corps" + i, Z, -.02 * g); m("corps" + i, Y, -.05 * g * sin(a * 1.7 - i * .3)); }
  for (let i = 0; i < 20; i++) for (const [c, p] of [["_G", 0], ["_D", .5]]) m("patte" + String(i).padStart(2, "0") + c, Z, (.1 + .25 * g) * sin(v - i * .55 + p + 3 * g * a));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("antenne1" + c, Y, s * (.12 * sin(t * .9 + s) + .35 * g * sin(a * 3))); m("antenne2" + c, Y, s * (.15 * sin(t * .9 - .8 + s) + .4 * g * sin(a * 3 - .8))); m("antenne1" + c, Z, .1 * sin(t * .7 + s) + .1 * g); } } };
