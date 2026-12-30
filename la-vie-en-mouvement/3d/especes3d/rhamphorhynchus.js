/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Rhamphorhynchus muensteri, Solnhofen. Unités : centimètres. */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 370, regle: [50, "50 cm"], echelle: ["humain", 175, "1,75 m"], p: [0, 85, 0], cap: .3, y: 62, tour: [62, 30, .3] };
export const bete = { taille: 1, vue: [.85, .16, .66], vit: 1, bouge(m, t, a) {      // au clic : grands battements, puis la gueule s'ouvre comme pour saisir un poisson
  const g = geste(a, 3.8), o = geste(a - 1, 2.2), b = d => (.26 * sin(t * 3.4 - d)) * (1 - g) + g * .50 * sin(a * 7 - d);      // battement : l'épaule d'abord, la pointe en retard
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("aile" + c, X, s * (.12 + b(0))); m("avant" + c, X, s * .40 * b(.5)); m("doigt1" + c, X, s * .42 * b(1)); m("doigt2" + c, X, s * .30 * b(1.4)); m("doigt3" + c, X, s * .28 * b(1.8)); m("doigt1" + c, Y, s * .05); m("patte" + c, X, s * .06 * sin(t * 1.7)); }
  m("torse", Z, .03 * sin(t * 3.4 + 1.6)); m("cou", Z, .04 - .10 * o); m("cou2", Z, .03 - .06 * o); m("tete", Z, -.05 + .04 * sin(t * .8) + .14 * o); m("cou2", Y, .08 * sin(t * .6 + .4)); m("tete", Y, .12 * sin(t * .6)); m("machoire", Z, -.34 * o);
  for (let i = 1; i < 4; i++) m("queue" + i, Z, .03 * sin(t * 3.4 - i * .7)); m("voile", Y, .12 * sin(t * 1.3));
} };
