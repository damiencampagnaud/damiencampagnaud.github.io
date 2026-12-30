/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 27, regle: [5, "5 m"], echelle: ["humain", 1.75, "1,75 m"], eau: true, p: [0, 5, 0], tour: [5, 2.6, .1], y: 2.5 };
export const bete = { taille: 1, vit: 1, vue: [.75, .16, .98], bouge(m, t, a) {      // clic : il ouvre grand la gueule et la referme d'un coup, pendant que la queue pousse. Modèle sculpté gueule ouverte de 0,30
  const g = geste(a, 4.2), v = t * 1.5, o = g * Math.max(0, sin(a * 1.9 - .5));
  m("torse", Y, .02 * sin(v + .5)); m("cou", Y, .03 * sin(v + 1.2)); m("cou", Z, .07 * o); m("tete", Y, .04 * sin(v + 1.7) + .14 * g * sin(a * 1.9)); m("tete", Z, .14 * o); m("machoire", Z, .29 - .50 * o);
  for (let i = 1; i < 6; i++) m("queue" + i, Y, (.05 + .035 * i) * (1 + .5 * g) * sin(v - i * .7));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("avant" + c, X, s * (.06 + .13 * sin(t * .8))); m("avant" + c, Y, s * .10 * sin(t * .8 + 1)); m("avant2" + c, X, s * .10 * sin(t * .8 - .9)); m("arriere" + c, X, s * (.05 + .12 * sin(t * .8 - 1.2))); m("arriere2" + c, X, s * .08 * sin(t * .8 - 2)); }
} };
