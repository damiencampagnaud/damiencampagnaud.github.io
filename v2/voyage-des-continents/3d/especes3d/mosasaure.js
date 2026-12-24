import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 27, regle: [5, "5 m"], echelle: ["humain", 1.75, "1,75 m"], eau: true, p: [0, 5, 0], tour: [5, 2.6, .1], y: 2.5 };
export const bete = { taille: 1, vit: 1, vue: [.75, .16, .98], bouge(m, t, a) {      // clic : la gueule s'ouvre puis se referme. Modèle sculpté gueule ouverte de 0,3
  const g = geste(a, 3), v = t * 1.7;
  m("cou", Y, .04 * sin(v + 1.2)); m("tete", Y, .05 * sin(v + 1.7) + .1 * g * sin(a * 4)); m("tete", Z, .12 * g); m("machoire", Z, .39 - .51 * g);
  m("torse", Y, .03 * sin(v + .5)); for (let i = 1; i < 5; i++) m("queue" + i, Y, (.08 + .05 * i) * (1 + .3 * g) * sin(v - i * .7));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("palette1" + c, X, s * (.1 + .16 * sin(t * .9))); m("palette1" + c, Y, s * .1 * sin(t * .9 + 1)); m("palette2" + c, X, s * (.08 + .14 * sin(t * .9 - 1.2))); }
} };
