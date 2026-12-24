import { X, Z, geste, sin } from "../outils.js";
import { bete as arandaspis } from "../especes3d/arandaspis.js";
import { fige } from "./mer_commun.js";

/* Ordovicien, grès de Stairway (Australie). Unité : le centimètre. Du sable ridé par les vagues, tout près du rivage : ni algues, ni rochers, ni récif */
export const milieu = {
  large: 42, prof: 28, eau: true, relief: .014, regle: [10, "10 cm"], brume: [0x5fb0b4, .0065], sol: [0xdcd4c2, 0xb8ac90],
  cam: { r: 53, az: .02, el: .16, y: 5.9 }, echelle: ["main", 18, "18 cm", [-9.5, -10]],
  decor: ["alice/fond", "alice/sol"], fond: "alice/fond", terre: "alice/sol", trame: [1.6, 1.07], modeles: [],
  lumiere: { ciel: 0xe2f4f2, terre: 0x9a8258, force: 1.35, contre: 0xb8ecec, contreForce: 1.4, spot: 0xfff4dc },
  animaux: { arandaspis: { p: [1, 7, -1], tour: [6, 2, .13] }, cyrtodonta: { p: [5.5, -.35, 8], cap: .5 } },
};

export const betes = {
  arandaspis,
  cyrtodonta: { taille: 1, vue: [.7, .3, 1.15], haut: .1, bouge(m, t, a) {      // au clic : la coquille se balance et s'enfonce dans le sable, puis remonte
    const g = geste(a, 4.6), r = sin(a * 5), o = .05 + .03 * sin(t * .8) + g * .1 * Math.max(0, r);
    m("sol", Z, -.024 * g); m("corps", Z, -.32 + .2 * g * r); m("valve_G", X, o); m("valve_D", X, -o); } },
};

export function decor(K) {
  const { place } = K, [g, mat] = fige(K, "cyrtodonta");
  /* D'autres coquilles, presque toutes enfouies : seul le bord dépasse */
  const C = [[-11, 7.5, .9, 1.45], [-14.5, 4, .7, 1], [15, 4.5, .95, 1.6], [12, -4, .8, 1.3], [-4, -6, 1, 1.75], [-8.5, 10.5, .6, .8], [17, 9.5, .75, 1.15], [-17, -4, .85, 1.35], [2, -10, .8, 1.2]];
  place(C.length, k => [C[k][0], C[k][1], C[k][2], 1, C[k][3]], g, mat);
}
