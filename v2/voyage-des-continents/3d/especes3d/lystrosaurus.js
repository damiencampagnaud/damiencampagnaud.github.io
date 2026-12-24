// Lystrosaurus murrayi : il gratte le sol, fouille avec son bec et mâche. Unité : le mètre.
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 2.6, regle: [.5, "50 cm"], echelle: ["main", .18, "18 cm"], cap: .3 };
export const bete = { taille: 1, vue: [.68, .12, 1], bouge(m, t, a) {
  const g = geste(a, 4.4), k = sin(a * 5.5), r = .012 * sin(t * 1.5), h = Math.max(0, k);      // g : le geste, k : coups de patte
  m("torse", Z, r * (1 - g) - .015 * g); m("cou", Z, .03 * sin(t * .5) - .22 * g + .05 * g * k); m("tete", Z, .04 * sin(t * .5 - .5) - .1 * g + .08 * g * k);
  m("cou", Y, .07 * sin(t * .37) * (1 - g)); m("tete", Y, .12 * sin(t * .37 - .5) * (1 - g) + .1 * g * sin(a * 2.7));
  m("machoire", Z, .34 - .05 * Math.max(0, sin(t * 2.6)) * (sin(t * .45) > 0 ? 1 : 0) - .34 * g * (.55 + .45 * sin(a * 7)));
  m("queue1", Y, .12 * sin(t * .9)); m("queue2", Y, .16 * sin(t * .9 - .7));
  m("bras_G", Z, .3 * g * k); m("avantbras_G", Z, .3 * g * h); m("main_G", Z, -.45 * g * h);      // la patte gauche gratte
  } };
