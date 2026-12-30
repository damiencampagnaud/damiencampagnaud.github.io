/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
// Lystrosaurus murrayi : il baisse la tête, fouille le sol avec son bec et mâche. Unité : le mètre.
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 2.6, regle: [.5, "50 cm"], echelle: ["main", .18, "18 cm"], cap: .3 };
export const bete = { taille: 1, appui: true, vue: [.68, .12, 1], bouge(m, t, a) {      // modèle sculpté gueule ouverte de 0,3
  const g = geste(a, 4.6), k = sin(a * 5.5), r = .012 * sin(t * 1.5);      // g : le geste, k : coups de bec
  m("torse", Z, r * (1 - g) - .075 * g); m("cou", Z, .03 * sin(t * .5) * (1 - g) - .33 * g + .05 * g * k); m("tete", Z, .04 * sin(t * .5 - .5) * (1 - g) - .2 * g + .09 * g * k);
  m("cou", Y, .07 * sin(t * .37) * (1 - g) + .06 * g * sin(a * 1.9)); m("tete", Y, .12 * sin(t * .37 - .5) * (1 - g) + .1 * g * sin(a * 2.7));
  m("machoire", Z, .34 - .06 * Math.max(0, sin(t * 2.6)) * (sin(t * .45) > 0 ? 1 : 0) - .2 * g * (.5 + .5 * sin(a * 7)));
  m("queue1", Y, .12 * sin(t * .9)); m("queue2", Y, .16 * sin(t * .9 - .7));
  } };
