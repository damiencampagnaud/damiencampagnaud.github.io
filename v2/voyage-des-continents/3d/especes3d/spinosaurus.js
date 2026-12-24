// Spinosaurus aegyptiacus : posture bipède basse (débattue), il plonge le museau comme pour pêcher. Unité : le mètre.
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 31, regle: [5, "5 m"], echelle: ["humain", 1.75, "1,75 m"], p: [0, -.05, 0], cap: .3 };
export const bete = { taille: 1, vue: [.66, .1, 1.02], bouge(m, t, a) {
  const g = geste(a, 4.8), w = geste(a - 1.1, 1.1), r = .01 * sin(t), o = g * (1 - w) * .9, b = -.09 * g;      // g : il se penche, w : la gueule claque
  m("bassin", Z, b); m("torse", Z, r - .05 * g); m("cou1", Z, -r + .03 * sin(t * .5) - .24 * g - .12 * w); m("cou2", Z, .04 * sin(t * .5 - .6) - .16 * g - .08 * w); m("tete", Z, .04 * sin(t * .5 - 1) + .12 * g + .12 * w);
  m("cou1", Y, .08 * sin(t * .31) * (1 - g)); m("cou2", Y, .1 * sin(t * .31 - .5) * (1 - g)); m("tete", Y, .13 * sin(t * .31 - 1) * (1 - g) + .1 * w * sin(a * 16));
  m("machoire", Z, .34 - .36 * o - .02 * Math.max(0, sin(t * .6)));
  for (let i = 1; i < 5; i++) { m("queue" + i, Y, (.05 + .015 * i) * sin(t * .8 - i * .7) + .05 * g * sin(a * 2.4 - i * .7)); m("queue" + i, Z, i < 3 ? -b * .5 : 0); }
  for (const [c, cu, ja, pi, or] of [["_G", -.15, -.044, -.056, .25], ["_D", .3, 0, -.3, 0]]) { m("cuisse" + c, Z, cu - b); m("jambe" + c, Z, ja); m("pied" + c, Z, pi); m("orteils" + c, Z, or); }
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, Z, .05 * sin(t * .9 + s) + .3 * g); m("avantbras" + c, Z, .12 + .3 * g + .2 * w); m("main" + c, Z, .05 * sin(t * 1.3 + s) - .25 * w); } } };
