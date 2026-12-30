/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { Y, Z, geste, sin } from "../outils.js";
/* Unité : le centimètre. La coquille reste raide : seuls la tête et les bras bougent */
export const pose = { large: 56, y: 9, regle: [10, "10 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 9, 0], tour: [9, 1.5, .06] };
export const bete = { taille: 1, vue: [.75, .14, .95], vit: 1, bouge(m, t, a) {
  const o = geste(a, 1.7), f = geste(a - 1.15, 2.2);      // au clic : les bras s'ouvrent en corolle, puis se referment d'un coup
  m("tete", Y, .05 * sin(t * .7)); m("tete", Z, .04 * sin(t * .5));
  [75, 41, 7, -27, -62].forEach((d, i) => { const s = sin(d * Math.PI / 180), c = Math.cos(d * Math.PI / 180), q = .42 * o - .3 * f;
    for (const [k, w] of [["_G", 1], ["_D", -1]]) { const n = .07 * sin(t * 1.3 + i * 1.3 + w); m(`bras${i}a` + k, Z, s * q + n); m(`bras${i}a` + k, Y, w * c * q); m(`bras${i}b` + k, Z, s * (.5 * o - .42 * f) + 1.4 * n * sin(t * .9 + i)); m(`bras${i}b` + k, Y, w * (c * (.5 * o - .42 * f) + n)); } }); } };
