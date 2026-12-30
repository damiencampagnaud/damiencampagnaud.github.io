/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le mètre. Au clic, il pousse sur ses pattes avant, un peu comme un phoque : ses pattes arrière ne le portaient sans doute pas */
export const pose = { large: 5.4, y: .85, regle: [.5, "50 cm"], echelle: ["humain", 1.75, "1,75 m"], cap: .3 };
export const bete = { taille: 1, vue: [.8, .2, .98], bouge(m, t, a) {
  const g = geste(a, 4.2), b = .5 + .5 * sin(a * 3.2), p = .008 * sin(t * 1.2) + .15 * g * b;      // p : tronc redressé ; les rapports plus bas gardent les mains au sol (calculés par outils-3d/appui.py)
  m("tronc", Z, p); m("tete", Z, .02 * sin(t * .7) + .10 * g * b); m("tete", Y, .1 * sin(t * .42)); m("machoire", Z, -.008 - .008 * sin(t * 1.2) - .30 * g * (.6 + .4 * b));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, X, -1.95 * s * p); m("bras" + c, Z, 1.86 * p); m("avantbras" + c, X, 4.51 * s * p); m("avantbras" + c, Z, -3.26 * p); m("main" + c, X, -2.56 * s * p); m("main" + c, Z, .40 * p); }
  for (let i = 1; i < 5; i++) m("queue" + i, Y, (.04 + .015 * i) * sin(t * .9 - i * .7) + .07 * g * sin(a * 3.2 - i * .6)); } };
