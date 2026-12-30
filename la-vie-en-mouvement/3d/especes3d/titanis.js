/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Titanis (Floride, Pliocène-Pléistocène) : oiseau terreur, il relève la tête, ouvre le bec, puis frappe vers le bas */
import { X, Y, Z, geste, sin } from "../outils.js";
const vers = (x, a, b) => { const k = Math.min(1, Math.max(0, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
export const pose = { large: 7, regle: [1, "1 m"], echelle: ["humain", 1.75, "1,75 m"], cap: .3, y: 1.15 };
export const bete = { taille: 1, vue: [.75, .08, 1], bouge(m, t, a) {
  const g = geste(a, 3.8), r = 1 - g, f = a > 0 ? vers(a, 1.5, 1.75) * (1 - vers(a, 2.1, 2.9)) : 0, h = g * (1 - f);      // h : tête haute, f : coup de bec
  m("torse", Z, .01 * sin(t * 1.4) + .06 * h - .16 * f); m("cou1", Z, .03 * sin(t * .5) + .16 * h - .62 * f); m("cou2", Z, .04 * sin(t * .5 - .6) + .14 * h - .45 * f); m("tete", Z, .05 * sin(t * .7) + .12 * h + .1 * f);
  m("cou1", Y, .1 * sin(t * .4) * r); m("tete", Y, .3 * sin(t * .4 - .5) * r); m("machoire", Z, -.42 * h - .1 * f);
  m("queue", Z, .04 * sin(t * .9) - .2 * h); m("queue", Y, .06 * sin(t * .8));
  for (const c of ["_G", "_D"]) m("aile" + c, X, (c === "_G" ? 1 : -1) * (.04 * sin(t * 1.4) + .45 * h)); } };
