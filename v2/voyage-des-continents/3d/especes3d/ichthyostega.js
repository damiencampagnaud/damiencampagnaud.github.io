import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le mètre. Au clic, il pousse sur ses pattes avant, un peu comme un phoque : ses pattes arrière ne le portaient sans doute pas */
export const pose = { large: 5.4, y: .85, regle: [.5, "50 cm"], echelle: ["humain", 1.75, "1,75 m"], cap: .3 };
export const bete = { taille: 1, vue: [.8, .2, .98], bouge(m, t, a) {
  const g = geste(a, 4.2), b = .5 + .5 * sin(a * 3.2);
  m("tronc", Z, .008 * sin(t * 1.2) + .12 * g * b); m("tete", Z, .025 * sin(t * .7) + .16 * g * b); m("tete", Y, .1 * sin(t * .42)); m("machoire", Z, .035 - .015 * sin(t * 1.2) - .2 * g);
  for (const c of ["_G", "_D"]) { m("bras" + c, Z, .4 * g * b); m("avantbras" + c, Z, -.85 * g * b); m("main" + c, Z, .33 * g * b); }
  for (let i = 1; i < 4; i++) m("queue" + i, Y, (.06 + .02 * i) * sin(t * .9 - i * .7) + .08 * g * sin(a * 3.2 - i * .6)); } };
