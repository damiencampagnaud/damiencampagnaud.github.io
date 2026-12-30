/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Mégalodon : il nage en boucle et ouvre la gueule */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 24, regle: [5, "5 m"], echelle: ["humain", 1.75, "1,75 m"], eau: true, p: [0, 5.2, 0], tour: [4, 2.4, .13] };
export const bete = { taille: 1, vue: [.75, .06, 1], bouge(m, t, a) {
  const g = geste(a, 3.4), v = t * 1.5;
  m("tete", Y, .035 * sin(v + .8)); m("tete", Z, .16 * g); m("machoire", Z, .31 + .008 * sin(t * .8) - .6 * g);
  ["corps1", "corps2", "corps3", "caudale"].forEach((n, i) => m(n, Y, (.04 + .035 * i) * sin(v - i * .75)));
  for (const [c, k] of [["_G", 1], ["_D", -1]]) m("pectorale" + c, X, k * .06 * sin(t * .7)); } };
