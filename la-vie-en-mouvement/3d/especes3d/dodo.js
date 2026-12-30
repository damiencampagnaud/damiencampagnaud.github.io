/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Dodo (île Maurice) : un gros pigeon qui ne volait pas, il bat de ses petites ailes et ouvre le bec */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 2.5, regle: [.5, "50 cm"], echelle: ["main", .18, "18 cm"], cap: .3, y: .42 };
export const bete = { taille: 1, vue: [.75, .1, 1], bouge(m, t, a) {
  const g = geste(a, 3.6), r = 1 - g, b = sin(a * 17);
  m("torse", Z, .012 * sin(t * 1.6) + .07 * g); m("cou1", Z, .04 * sin(t * .6) + .06 * g); m("cou2", Z, .04 * sin(t * .6 - .6) + .05 * g); m("tete", Z, .06 * sin(t * .8) + .1 * g);
  m("cou1", Y, .1 * sin(t * .45) * r); m("tete", Y, .28 * sin(t * .45 - .5) * r + .1 * g * sin(a * 3)); m("tete", X, .1 * sin(t * .3)); m("machoire", Z, -.24 * g * (.55 + .45 * sin(a * 8)));
  m("queue", Y, .08 * sin(t * 1.1) + .3 * g * sin(a * 12));
  for (const c of ["_G", "_D"]) { const s = c === "_G" ? 1 : -1; m("aile" + c, X, s * (.03 * sin(t * 1.6) + g * (.55 + .4 * b))); m("aile" + c, Y, -s * .25 * g); } } };
