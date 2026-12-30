/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 21, regle: [5, "5 m"], echelle: ["humain", 1.75, "1,75 m"], cap: -.25 };
export const bete = { taille: 1, appui: true, vue: [.72, .1, .98], bouge(m, t, a) {      // clic : il lève la tête et lance un appel, crête en arrière ; modèle sculpté bec ouvert de 0,15
  const g = geste(a, 3.8), r = .01 * sin(t * 1.1), k = .012 * g * sin(a * 22);
  m("torse", Z, r + .03 * g); m("machoire", Z, .175 - .06 * (1 - g) * Math.max(0, sin(t * 2.2)) * Math.max(0, sin(t * .23))); m("cou1", Z, .03 * sin(t * .5) + .2 * g); m("cou1", Y, .1 * sin(t * .33) * (1 - g)); m("cou2", Z, .04 * sin(t * .5 - .5) + .2 * g + k); m("cou2", Y, .12 * sin(t * .33 - .5) * (1 - g)); m("tete", Z, -.05 + .05 * sin(t * .6) + .08 * g + k); m("tete", Y, .1 * sin(t * .33 - .9) * (1 - g));
  for (let i = 1; i < 5; i++) m("queue" + i, Y, .06 * sin(t * .7 - i * .6) + .05 * g * sin(a * 2.4 - i * .6));
} };
