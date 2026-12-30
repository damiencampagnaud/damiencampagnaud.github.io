/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Smilodon (Rancho La Brea) : il ouvre une gueule immense, comme son crâne le permettait, et dégage ses canines */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 5.6, regle: [1, "1 m"], echelle: ["humain", 1.75, "1,75 m"], cap: .3, y: .8 };
export const bete = { taille: 1, vue: [.75, .08, 1], haut: .04, bouge(m, t, a) {
  const g = geste(a, 3.8), r = 1 - g;
  m("torse", Z, .008 * sin(t * 1.5) - .02 * g); m("cou", Z, .03 * sin(t * .5) - .02 + .1 * g); m("cou", Y, .08 * sin(t * .35) * r); m("tete", Y, .2 * sin(t * .35 - .5) * r + .1 * g * sin(a * 2.2)); m("tete", Z, .04 * sin(t * .6) + .34 * g + .012 * g * sin(a * 30));
  m("machoire", Z, .19 - .92 * g + .012 * sin(t * 1.5)); m("queue", Y, .3 * sin(t * 1.2)); m("queue", Z, -.2 * g);
  for (const c of ["_G", "_D"]) { const s = c === "_G" ? 1 : -1; m("oreille" + c, Y, s * (.1 * sin(t * .8 + s) + .5 * g)); m("epaule" + c, Z, .02 * g); } } };
