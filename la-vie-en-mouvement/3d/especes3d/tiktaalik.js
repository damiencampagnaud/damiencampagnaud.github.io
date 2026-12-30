/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le mètre. Posé au fond de l'eau, appuyé sur ses nageoires */
export const pose = { large: 6, y: .95, regle: [1, "1 m"], echelle: ["humain", 1.75, "1,75 m"], eau: true, cap: .3 };
export const bete = { taille: 1, vue: [.85, .16, .95], bouge(m, t, a) {
  const g = geste(a, 4.2);      // au clic : il se soulève sur ses nageoires avant et tourne la tête, grâce à son cou
  m("tronc", Z, .006 * sin(t * 1.1) + .17 * g); m("tete", Z, .03 * sin(t * .6) + .1 * g); m("tete", Y, .1 * sin(t * .45) * (1 - g) + .42 * g * sin(a * 1.7)); m("machoire", Z, -.02 - .02 * sin(t * 1.1) - .24 * g);
  for (const c of ["_G", "_D"]) { m("bras" + c, Z, .08 * g); m("pelvis" + c, Z, .02 * sin(t * .9)); }
  for (let i = 1; i < 5; i++) m("queue" + i, Y, (.05 + .02 * i) * sin(t * 1.1 - i * .7)); } };
