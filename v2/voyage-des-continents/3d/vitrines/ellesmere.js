/* Dévonien, formation de Fram (île d'Ellesmere) : le fond d'une rivière lente et chaude. Unité : le mètre.
   Aucune plante de ce gisement n'a été identifiée : le fond et les berges restent nus. */
import { X, Y, Z, geste, sin } from "../outils.js";
import { bete as tiktaalik } from "../especes3d/tiktaalik.js";

export const milieu = {
  large: 7.4, prof: 4.9, eau: true, relief: .014, regle: [1, "1 m"], brume: [0x5f6f4c, .045], sol: [0xffffff, 0xc4bca6],
  cam: { r: 7.3, az: .02, el: .15, y: .75 }, echelle: ["humain", 1.75, "1,75 m", [-2.9, -.9]],
  decor: ["ellesmere/fond", "ellesmere/sol"], fond: "ellesmere/fond", terre: "ellesmere/sol", trame: [4, 2.7], modeles: ["rocher"],
  lumiere: { ciel: 0xdfe6c4, terre: 0x5a5236, force: 1.2, contre: 0xe8d890, contreForce: 1.3, spot: 0xfff2d0 },
  animaux: { tiktaalik: { p: [-1, 0, -.35], cap: -.22 }, laccognathus: { p: [1.3, 0, .9], cap: 3.42 } }
};

export const betes = {
  tiktaalik,
  laccognathus: { taille: 1, vue: [.86, .17, .95], bouge(m, t, a) {      // immobile au fond, à l'affût ; clic : la gueule s'ouvre d'un coup et avale
    const g = geste(a, 3.2), r = sin(t * 1.1);
    m("machoire", Z, .035 - .012 * r - .34 * g); m("tete", Z, .006 * r + .14 * g); m("tronc", Z, .03 * g); m("tete", Y, .03 * sin(t * .4));
    for (const [c, s] of [["_G", -1], ["_D", 1]]) { m("bras" + c, X, s * (.05 * sin(t * .9) + .16 * g * sin(a * 5))); m("pelvis" + c, X, s * .05 * sin(t * .9 + 1)); }
    for (let i = 1; i < 5; i++) m("queue" + i, Y, (.02 + .012 * i) * sin(t * .9 - i * .7) + (.05 + .03 * i) * g * sin(a * 5 - i * .7));
  } }
};

export function decor(K) {
  const { place, piece, alea, bord } = K, roc = piece("rocher").geometry, pierre = piece("rocher").material;
  pierre.color.set(0xb5a98c);
  place(46, k => { const q = bord(.7)(); return q && [q[0], q[1], k < 6 ? alea(.09, .17) : alea(.015, .06), .7, .01]; }, roc, pierre);      // galets
}
