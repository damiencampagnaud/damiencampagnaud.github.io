/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 15, regle: [2, "2 m"], echelle: ["humain", 1.75, "1,75 m"], cap: -.3, y: 1.4 };
/* Sculpté ailes ouvertes. Aile repliée : axe et angle de chaque os (table écrite par outils-3d/quetzalcoatlus.py), et la peau passe à sa deuxième forme. */
const REPOS = { aile: [-.956, -.034, -.291, 1.445], avant: [-.068, -.992, -.106, .119], paume: [-.643, .482, .595, .261], doigt1: [-.018, .999, -.04, 2.551], doigt2: [-.495, .855, .154, .02], doigt3: [.64, -.748, -.175, .056] };
export const bete = { taille: 1, appui: "arriere", vue: [.72, .1, .70], haut: .06, bouge(m, t, a) {        // clic : il se redresse sur ses pattes arrière, déploie ses ailes et bat lentement
  const g = geste(a, 5.6), f = 1 - g, b = d => .24 * g * g * sin(a * 2.7 - d), r = .012 * sin(t * .9) * f;
  m("torse", Z, .30 * g + .05 * g * sin(a * 2.7 + 1.6)); m("cou1", Z, r - .10 * g); m("cou2", Z, r - .08 * g); m("cou3", Z, r - .06 * g); m("cou4", Z, r); m("tete", Z, .05 * sin(t * .6) - .06 * g - r * 3);
  m("cou1", Y, .05 * sin(t * .35)); m("cou2", Y, .07 * sin(t * .35 - .3)); m("cou3", Y, .08 * sin(t * .35 - .6)); m("cou4", Y, .08 * sin(t * .35 - .9)); m("tete", Y, .14 * sin(t * .35 - 1.2)); m("machoire", Z, -.16 * g * Math.max(0, sin(a * 2.2 - 1)));
  m.forme(f);
  for (const [c, s] of [["_G", 1], ["_D", -1]]) {
    m("aile" + c, X, -s * (.30 * g + b(0))); m("avant" + c, X, -s * (.4 * b(.5) - .12 * g)); m("doigt1" + c, X, -s * .5 * b(1)); m("doigt2" + c, X, -s * .4 * b(1.4));
    for (const [n, [x, y, z, v]] of Object.entries(REPOS)) m(n + c, { x: x * s, y: y * s, z }, v * f);
  }
} };
