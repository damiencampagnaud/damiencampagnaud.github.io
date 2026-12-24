/* Hadar (Éthiopie), il y a environ 3,2 millions d'années : la rive d'un lac, des herbes, des acacias dispersés. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as lucy } from "../especes3d/lucy.js";
import { cherche as chercher, arbres, ecorce, herbe } from "./hom_commun.js";

export const milieu = {
  large: 15, prof: 10.2, eau: false, regle: [2, "2 m"], brume: [0xb8b7a4, .016], sol: [0xffffff, 0xd3c3a0],
  cam: { r: 14.6, az: .02, el: .11, y: 1.75 }, mare: [3.7, 3.35, 3.1, 1.15], echelle: ["humain", 1.75, "1,75 m", [-4.7, 1.2]],
  decor: ["lucy/fond", "neo/sol", "lucy/acacia", "neo/ecorce", "neo/branche"], fond: "lucy/fond", terre: "neo/sol", trame: [5, 3.4],
  lumiere: { ciel: 0xd8dde0, terre: 0x7a6540, force: 1, contre: 0xffd49a, contreForce: 1.9, spot: 0xffecc8 },
  animaux: { lucy: { p: [-2.35, 0, 2.7], cap: -.4 }, deinotherium: { p: [1.7, 0, -1.5], cap: PI + .24 } },
};
const demi = { lucy: .1, deinotherium: 2.7 };

export const betes = {
  lucy,
  deinotherium: { taille: 1, vue: [.78, .07, 1.16], bouge(m, t, a) {      // clic : il lève la trompe, comme pour attraper des feuilles
    const g = geste(a, 4.6), r = 1 - g;
    m("torse", Z, .007 * sin(t * .9)); m("cou", Z, .02 * sin(t * .4) + .05 * g); m("cou", Y, .05 * sin(t * .3) * r); m("tete", Z, .025 * sin(t * .4 - .5) + .1 * g); m("tete", Y, .07 * sin(t * .3 - .5) * r + .1 * g * sin(a * 1.7));
    m("trompe1", Z, .04 * sin(t * .7) + .55 * g); m("trompe2", Z, .06 * sin(t * .7 - .6) + .6 * g); m("trompe3", Z, .08 * sin(t * .7 - 1.2) + g * (.5 + .1 * sin(a * 3))); m("trompe4", Z, .1 * sin(t * .7 - 1.8) + g * (.35 + .25 * sin(a * 3 - .6))); m("trompe1", X, .04 * sin(t * .5)); m("trompe3", X, .06 * sin(t * .5 - .9));
    for (const [c, s] of [["_G", 1], ["_D", -1]]) m("oreille" + c, Y, s * (.06 + .1 * Math.max(0, sin(t * .8)) + .12 * g * sin(a * 4)));
    m("queue1", X, .12 * sin(t * 1.1)); m("queue2", X, .18 * sin(t * 1.1 - .7)); } },
};

export function decor(K) {
  const { T, V, M, W, D, images: im, place, plante, bouquet, touffe, roc, troue, percer, alea } = K, [mx, mz, rx, rz] = M.mare, trouve = chercher(K, demi);
  const fond = (x, z) => z < -D * .26 || Math.abs(x) > W * .43, bois = ecorce(K, im["neo/ecorce"], 0xc8b49a);
  /* Acacias à cime plate, et buissons bas */
  arbres(K, [[-5.4, -3.2, 4.6, .17], [6.1, -3.5, 5, .19], [-1.6, -4.5, 4.2, .15]], bois, plante(0xc4cba4, .01, .85, im["lucy/acacia"]), { plat: true, touffe: .8 });
  const bu = bouquet(Array.from({ length: 24 }, () => { const a = alea(2 * PI), r = alea(.3); return { o: V(cos(a) * r, alea(.3), sin(a) * r), a, el: alea(.2, 1.35), l: alea(.5, .9), w: alea(.45, .8), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
  place(20, () => { const q = trouve(1.9, fond); return q && [...q, alea(.6, 1.3)]; }, bu, plante(0xb3b488, .03, .85, im["neo/branche"]));
  /* Massettes (Typha) et laîches au bord de l'eau */
  const rive = [], epi = new T.CylinderGeometry(1, 1, 1.62, 8, 27);
  { const p = epi.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i) + .81, r = y > 1.29 && y < 1.49 ? .027 : .006; p.setXYZ(i, p.getX(i) * r, y, p.getZ(i) * r); } epi.computeVertexNormals(); }      // tige et épi brun
  const bord = (n, arc, d0, d1, e0, e1, note) => [n, () => { const a = alea(...arc), d = alea(d0, d1), x = mx + cos(a) * rx * d, z = mz + sin(a) * rz * d; if (x > W * .48 || z > D * .47 || Math.hypot(x + 2.35, z - 2.7) < 1.2) return null; const q = [x, z, alea(e0, e1)]; note && rive.push(q); return q; }];
  place(...bord(70, [-.9, .7], .85, 1.2, .75, 1.1, true), touffe(13, 1.5, .035, [1.25, 1.53], .28), plante(0x8fa35e, .012, .7)); place(...bord(22, [2.5, 3.9], .9, 1.2, .5, .8, true), touffe(13, 1.5, .035, [1.25, 1.53], .28), plante(0x8fa35e, .012, .7));
  place(rive.length, k => [rive[k][0] + .06, rive[k][1], rive[k][2]], epi, troue(new T.MeshStandardMaterial({ color: 0x6b4526, roughness: 1 }), percer, "roc"));
  place(...bord(110, [0, 2 * PI], 1.05, 1.4, .25, .5), touffe(22, 1, .03, [.8, 1.5], .9), plante(0x9ba35c, .05, .8));
  /* Herbes */
  const ras = herbe(K), blond = plante(0xcdb274, .08, .9), vert = plante(0xa0a360, .08, .9);
  place(1000, () => { const q = trouve(.75, (x, z) => K.relief(x * .4 + 5, z * .4 + 3) > .42); return q && [...q, alea(.4, .85)]; }, ras, blond, false); place(420, () => { const q = trouve(.7); return q && [...q, alea(.3, .65)]; }, ras, vert, false);
  roc.material.color.set(0xb8a892); place(22, k => { const q = trouve(1.1); return q && [...q, k < 3 ? alea(.16, .3) : alea(.03, .1), .7, .02]; }, roc.geometry, roc.material);
  { const e = K.mare(mx, mz, rx * 1.2, rz * 1.2, 0x3b4a48); e.position.y += W * .006; e.material.bumpScale = .3; }
}
