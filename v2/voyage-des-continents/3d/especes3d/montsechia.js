import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le centimètre. Un rameau de la forme à longues feuilles, sans racines : il flotte entre deux eaux. Au clic : un courant le fait onduler */
export const pose = { large: 46, y: 11.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 1.5, 0], cap: .2 };
export const bete = { taille: 1, vue: [.5, .12, 1.18], bouge(m, t, a) {
  const g = geste(a, 4.4);
  for (let i = 0; i < 6; i++) { m("tige" + i, Z, (.025 + .09 * g) * sin(t * .8 + a * g - i * .6)); m("tige" + i, X, (.02 + .05 * g) * sin(t * .6 - i * .5)); }
  for (const i of [2, 3, 6]) for (const c of [0, 1]) { m(`rameau${i}${c}`, Z, (.05 + .14 * g) * sin(t * .9 + i + c * 2)); m(`rameau${i}${c}`, X, (.04 + .1 * g) * sin(t * .7 + i * 2 + c)); } } };
