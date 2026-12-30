/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Little Foot : quelques pas sur place, puis il regarde autour de lui */
import { X, Y, Z, geste, sin, cos } from "../outils.js";
export const pose = { large: 5.4, regle: [.5, "50 cm"], echelle: ["humain", 1.75, "1,75 m"], cap: 3.5, y: .7 };
export const bete = { taille: 1, vue: [1.25, .06, 1.5], bouge(m, t, a) {
  const g = geste(a, 3), r = geste(a - 2.2, 2.4), p = a * 4.2, s = .012 * sin(t * 1.3);
  m("torse", Z, s); m("torse", Y, .05 * g * sin(p)); m("cou", Y, .1 * sin(t * .4) * (1 - r) + .22 * r * sin(a * 1.7 - 3)); m("tete", Y, .16 * sin(t * .4 - .4) * (1 - r) + .4 * r * sin(a * 1.7 - 3)); m("tete", Z, .04 * sin(t * .6));
  for (const [c, k] of [["_G", 1], ["_D", -1]]) { const l = g * Math.max(0, k * sin(p)); m("cuisse" + c, Z, .62 * l); m("jambe" + c, Z, -.95 * l); m("pied" + c, Z, .25 * l); m("bras" + c, Z, .02 * sin(t * .9) - .28 * g * k * sin(p)); m("bras" + c, X, -k * (.03 + .01 * sin(t * 1.3))); m("avantbras" + c, Z, .08 + .16 * g); }
  } };
