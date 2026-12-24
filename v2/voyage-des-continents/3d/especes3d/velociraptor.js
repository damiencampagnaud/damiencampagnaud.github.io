import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 7, regle: [1, "1 m"], echelle: ["humain", 1.75, "1,75 m"], cap: -.25 };
export const bete = { taille: 1, vue: [.72, .12, .98], bouge(m, t, a) {      // clic : il écarte les ailes, baisse la tête et fait claquer sa griffe en faucille
  const g = geste(a, 3.4), r = .015 * sin(t * 1.8), vif = (x, w) => Math.tanh(4 * sin(x * w)) * .5 + .5 * sin(x * w);
  m("torse", Z, r - .1 * g); m("cou1", Z, .08 * g); m("cou1", Y, .14 * vif(t, .7) * (1 - g)); m("cou2", Z, .06 * sin(t * .9) + .06 * g); m("tete", Y, .2 * vif(t - .15, .7) * (1 - g)); m("tete", Z, .04 * sin(t * 1.1) + .04 * g);
  for (let i = 1; i < 4; i++) { m("queue" + i, Y, .06 * sin(t * .8 - i * .5)); m("queue" + i, Z, .02 * sin(t * 1.8 - i * .4) - .06 * g); }
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("aile" + c, X, s * (.02 * sin(t * 1.8) + g * (.95 + .12 * sin(a * 9)))); m("griffe" + c, Z, .1 * sin(t * .6) - .55 * g * Math.max(0, sin(a * 7 + (s > 0 ? 0 : 1.6)))); }
} };
