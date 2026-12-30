/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Carbonifère, mer chaude d'Angleterre : Paladin (Great Shunner Fell) et Goniatites (Bowland). Unité : le centimètre. Un fond de calcaire où poussent des lys de mer. */
import { bete as paladin } from "../especes3d/paladin.js";
import { bete as goniatites } from "../especes3d/goniatites.js";
import { crinoide, brachiopode } from "./mer_commun.js";

export const milieu = {
  large: 40, prof: 26.5, eau: true, regle: [5, "5 cm"], brume: [0x3b7f86, .0085], sol: [0xf0e6cf, 0xb4ad98],
  cam: { r: 44, az: .02, el: .16, y: 7 }, echelle: ["main", 18, "18 cm", [11.6, -7.5]],
  decor: ["ord/fond", "solnhofen/sol", "sil/bras"], fond: "ord/fond", teinte: 0x9fc4e6, terre: "solnhofen/sol", trame: [3.4, 2.3], modeles: ["rocher"],
  lumiere: { ciel: 0xd2ecf0, terre: 0x6a6450, force: 1.25, contre: 0x9fe0ea, contreForce: 1.4, spot: 0xfff2dc },
  animaux: { goniatites: { p: [2.5, 9.4, 3], tour: [4, .8, .05], copies: [{ p: [-11, 3.4, -7], ph: 2.1, k: .8 }, { p: [-6.5, -3.4, -8], ph: 4, k: .62 }] },
    paladin: { p: [-6.5, 0, 7.6], cap: .45, plat: 2.6, copies: [{ p: [-4.2, 0, -3.6], cap: 2.4, k: .85, ph: .4 }, { p: [13.4, 0, 1.4], cap: 1.3, k: .9, ph: .8 }] } },
};
export const betes = { goniatites, paladin };

export function decor(K) {
  const { T, W, D, images: im, place, plante, troue, percer, alea, libre, bord, algue, roc } = K; roc.material.color.setRGB(1.7, 1.6, 1.35);
  place(24, k => { const q = bord(5)(); return q && [q[0], q[1], k < 6 ? alea(1.4, 3) : alea(.3, 1), .55, .3]; }, roc.geometry, roc.material);
  /* Lys de mer : ils forment une grande partie des calcaires du Yorkshire */
  const pres = (C, r) => () => { const c = C[alea(C.length) | 0], x = c[0] + alea(-r, r), z = c[1] + alea(-r, r) * .7; return Math.abs(x) < W * .47 && Math.abs(z) < D * .47 && libre(x, z, 3.4) ? [x, z, alea(7, 15)] : null; }, bras = im["sil/bras"];
  place(26, pres([[-14, -8], [-8, -10], [3, -10.5], [18, -8]], 3.6), crinoide(K, 18, 1.1), plante(0xffe6c4, .05, .7, bras));
  place(20, pres([[-17, 0], [18, 2.5], [-3, -10.5]], 3), crinoide(K, 14, .8), plante(0xf4c79a, .05, .7, bras));
  place(8, pres([[-16.5, 8.5], [16.5, 9]], 2), crinoide(K, 12, 1), plante(0xe9b0a4, .05, .7, bras));
  /* Leurs tiges brisées jonchent le fond, avec des brachiopodes */
  const dur = o => troue(new T.MeshStandardMaterial({ roughness: .75, ...o }), percer, "roc" + (o.vertexColors ? "c" : "")), tige = new T.CylinderGeometry(.11, .11, 1, 10, 24); tige.rotateZ(Math.PI / 2); { const p = tige.attributes.position; for (let i = 0; i < p.count; i++) { const k = 1 + .14 * (Math.round((p.getX(i) + .5) * 24) % 2); p.setY(i, p.getY(i) * k); p.setZ(i, p.getZ(i) * k); } tige.computeVertexNormals(); }
  place(150, () => { const q = bord(1.8)(); return q && [q[0], q[1], alea(.5, 1.7), 1, -.05]; }, tige, dur({ color: 0xe6d9bd }));
  place(70, () => { const q = bord(1.9)(); return q && [q[0], q[1], alea(.7, 2), 1, -.12]; }, brachiopode(K), dur({ vertexColors: true, color: 0xd6c6a6 }));
  place(30, () => { const q = bord(5)(); return q && [q[0], q[1], alea(1.4, 3.4)]; }, algue(), plante(0x5d7f4c, .14));
}
