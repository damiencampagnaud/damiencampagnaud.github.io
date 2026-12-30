/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Gastornis (Bassin parisien, Paléocène-Éocène) : grand oiseau herbivore, il se penche et coupe une plante de son bec puissant */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 7.2, regle: [1, "1 m"], echelle: ["humain", 1.75, "1,75 m"], cap: .3, y: 1.15 };
export const bete = { taille: 1, vue: [1.02, .08, 1.03], bouge(m, t, a) {
  const g = geste(a, 4.4), r = 1 - g, k = g * Math.max(0, sin(a * 5.5));
  m("torse", Z, .01 * sin(t * 1.3) - .12 * g); m("cou1", Z, .03 * sin(t * .5) - .5 * g); m("cou2", Z, .04 * sin(t * .5 - .6) - .42 * g); m("tete", Z, .05 * sin(t * .7) + .3 * g);
  m("cou1", Y, .08 * sin(t * .33) * r); m("tete", Y, .16 * sin(t * .33 - .5) * r + .12 * g * sin(a * 1.8)); m("machoire", Z, -.30 * k);
  m("queue", Y, .06 * sin(t * .8)); m("queue", X, .05 * g * sin(a * 6));
  for (const c of ["_G", "_D"]) m("aile" + c, X, (c === "_G" ? 1 : -1) * (.04 * sin(t * 1.3) + .22 * g * Math.abs(sin(a * 4)))); } };
