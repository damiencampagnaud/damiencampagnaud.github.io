/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
// Plateosaurus trossingensis : bipède, il lève son long cou pour arracher des feuilles. Unité : le mètre.
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 22, regle: [5, "5 m"], echelle: ["humain", 1.75, "1,75 m"], cap: .3 };
export const bete = { taille: 1, appui: "arriere", vue: [.7, .08, .96], haut: .08, bouge(m, t, a) {      // modèle sculpté gueule ouverte de 0,3
  const g = geste(a, 5.4), r = .012 * sin(t * 1.1), k = g * sin(a * 4), b = .15 * g;      // b : il se redresse, les pieds restent posés
  m("bassin", Z, b); m("torse", Z, r + .1 * g);
  m("cou1", Z, -r + .1 * g + .03 * sin(t * .5)); m("cou2", Z, .14 * g + .04 * sin(t * .5 - .6)); m("cou3", Z, -.1 * g + .04 * sin(t * .5 - 1.2)); m("tete", Z, -.16 * g + .05 * sin(t * .5 - 1.8) + .08 * k);
  m("cou1", Y, .08 * sin(t * .33)); m("cou2", Y, .1 * sin(t * .33 - .5)); m("cou3", Y, .1 * sin(t * .33 - 1)); m("tete", Y, .14 * sin(t * .33 - 1.4) + .1 * g * sin(a * 2));
  m("machoire", Z, .306 - .27 * g * Math.max(0, .35 + .65 * sin(a * 4 + 1)));
  for (let i = 1; i < 5; i++) { m("queue" + i, Y, .06 * sin(t * .75 - i * .6)); m("queue" + i, Z, -b * (i < 3 ? .5 : 0)); }
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, Z, .04 * sin(t * 1.1 + s) + .3 * g + .12 * s * k); m("avantbras" + c, Z, .3 * g + .15 * s * k); m("main" + c, Z, -.15 * g); } } };
