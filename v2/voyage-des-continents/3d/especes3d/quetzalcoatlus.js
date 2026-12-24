import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 15, regle: [2, "2 m"], echelle: ["humain", 1.75, "1,75 m"], cap: -.3, y: 1.4 };
/* Modèle sculpté ailes étalées. Au repos, les bras descendent jusqu'au sol et le grand doigt de l'aile se replie en arrière. */
export const bete = { taille: 1, vue: [.7, .1, .74], bouge(m, t, a) {        // clic : il se redresse sur ses pattes arrière et déploie ses ailes
  const g = geste(a, 5.4), f = 1 - g, b = .1 * g * sin(a * 3);
  m("torse", Z, .008 * sin(t) + .26 * g); m("cou1", Z, .03 * sin(t * .5) - .06 * g); m("cou1", Y, .1 * sin(t * .35)); m("cou2", Z, .03 * sin(t * .5 - .5) - .08 * g); m("cou2", Y, .1 * sin(t * .35 - .5)); m("tete", Y, .12 * sin(t * .35 - .9)); m("tete", Z, .05 * sin(t * .6));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("humerus" + c, X, s * (-1.52 * f + .12 * g + b)); m("avantbras" + c, X, s * (.04 * f + .05 * g + .6 * b)); m("metacarpe" + c, X, s * -.05 * f); m("doigtaile" + c, Y, s * 2.92 * f); m("doigtaile" + c, X, s * .5 * b); }
} };
