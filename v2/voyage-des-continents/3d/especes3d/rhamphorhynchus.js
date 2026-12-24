/* Rhamphorhynchus muensteri, Solnhofen. Unités : centimètres. */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 370, regle: [50, "50 cm"], echelle: ["humain", 175, "1,75 m"], p: [0, 85, 0], cap: .3, y: 62, tour: [62, 30, .3] };
export const bete = { taille: 1, vue: [.85, .26, .86], vit: 1, bouge(m, t, a) {
  const g = geste(a, 3.8), b = d => (.3 * sin(t * 3.4 - d)) * (1 - g) + g * .55 * sin(a * 7 - d);      // battement : l'épaule d'abord, la pointe en retard
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("aile" + c, X, s * (.12 + b(0))); m("avant" + c, X, s * .45 * b(.5)); m("doigt1" + c, X, s * .5 * b(1)); m("doigt2" + c, X, s * .4 * b(1.5)); m("doigt1" + c, Y, s * .1); }
  m("torse", Z, .03 * sin(t * 3.4 + 1.6)); m("cou", Z, -.05 + .1 * g); m("tete", Z, -.06 + .05 * sin(t * .8) + .1 * g); m("tete", Y, .15 * sin(t * .6)); m("machoire", Z, .19 - .22 * g);
  for (let i = 1; i < 4; i++) m("queue" + i, Z, .03 * sin(t * 3.4 - i * .7)); m("voile", Y, .12 * sin(t * 1.3));
} };
