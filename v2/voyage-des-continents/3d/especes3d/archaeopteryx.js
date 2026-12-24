/* Archaeopteryx lithographica, Solnhofen. Unités : centimètres. */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 100, regle: [10, "10 cm"], echelle: ["main", 18, "18 cm"], cap: .35, y: 13 };
export const bete = { taille: 1, vue: [.8, .3, .92], bouge(m, t, a) {
  const g = geste(a, 4), f = 1 - g, bat = g * sin(a * 9), r = .02 * sin(t * 1.5);
  m("torse", Z, r + .1 * g); m("cou", Z, -r - .06 * g); m("cou", Y, .22 * sin(t * .5) * f); m("tete", Y, .25 * sin(t * .5 - .4) * f); m("tete", Z, .06 * sin(t * .9));
  for (let i = 1; i < 4; i++) { m("queue" + i, Z, .02 * sin(t * .8 - i * .5) - .05 * g); m("queue" + i, Y, .03 * sin(t * .6 - i * .5)); }
  for (const [c, s] of [["_G", 1], ["_D", -1]]) {      // au repos l'aile est à demi repliée ; au clic elle s'ouvre en grand et bat
    m("aile" + c, Y, s * .3 * f); m("aile" + c, X, s * (-.42 * f + .25 * g + .4 * bat)); m("avant" + c, Y, -s * .3 * f); m("avant" + c, X, s * .12 * bat); m("main" + c, Y, s * .75 * f); m("main" + c, X, s * (-.3 * f + .15 * g * sin(a * 9 - .7))); }
} };
