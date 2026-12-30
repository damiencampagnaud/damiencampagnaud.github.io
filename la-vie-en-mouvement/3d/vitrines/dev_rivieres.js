/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Dévonien, rivières du bord de l'Amérique du Nord : l'île d'Ellesmere (Tiktaalik, Laccognathus) et le Groenland (Acanthostega, Ichthyostega).
   La rivière est vue en coupe, la berge est à gauche et au fond. Unité : le mètre. Aucune plante de ces deux lieux dans les sources lues : la berge reste nue. */
import { X, Y, Z, geste, sin } from "../outils.js";
import { bete as tiktaalik } from "../especes3d/tiktaalik.js";
import { bete as ichthyostega } from "../especes3d/ichthyostega.js";
import { coupe } from "./mer_coupe.js";

const EAU = 1.12, BERGE = 1.3;      // hauteur de la surface et de la berge au-dessus du fond
/* 0 sur la berge, 1 au fond de la rivière */
const lit = (x, z) => { const t = Math.min(1, Math.max(0, Math.min(x + 1.65 - .3 * sin(z * 1.3), z + 2.1 - .28 * sin(x * .9 + 1)) / 1.15)); return t * t * (3 - 2 * t); };

export const milieu = {
  large: 9.6, prof: 6.4, regle: [1, "1 m"], brume: [0xa39a80, .02], sol: [0xffffff, 0xc4bca6], relief: .012,
  cam: { r: 9.2, az: .02, el: .13, y: 1.02 }, forme: (x, z) => BERGE * (1 - lit(x, z)), echelle: ["humain", 1.75, "1,75 m", [-.9, -2.6]],
  decor: ["groenland_d/fond", "ellesmere/sol"], fond: "groenland_d/fond", terre: "ellesmere/sol", trame: [5.2, 3.5], modeles: ["rocher"],
  lumiere: { ciel: 0xd9dccf, terre: 0x6a5a42, force: 1.1, contre: 0xffd2a0, contreForce: 1.6, spot: 0xfff0d6 },
  animaux: { tiktaalik: { p: [1.25, 0, 1.1], cap: -.2, plat: .6 }, laccognathus: { p: [2.75, 0, -.5], cap: 3.5, plat: .6 },
    acanthostega: { p: [-.05, 0, 2.25], cap: .25, plat: .3 }, ichthyostega: { p: [-2.65, 0, .95], cap: -.12, plat: .5 } },
};

export const betes = {
  tiktaalik, ichthyostega,
  laccognathus: { taille: 1, vue: [.86, .17, .95], bouge(m, t, a) {      // immobile au fond, à l'affût ; clic : la gueule s'ouvre d'un coup et avale
    const g = geste(a, 3.2), r = sin(t * 1.1);
    m("machoire", Z, -.01 - .012 * r - .42 * g); m("tete", Z, .006 * r + .14 * g); m("tronc", Z, .03 * g); m("tete", Y, .03 * sin(t * .4));
    for (const [c, s] of [["_G", -1], ["_D", 1]]) { m("bras" + c, X, s * (.05 * sin(t * .9) + .16 * g * sin(a * 5))); m("pelvis" + c, X, s * .05 * sin(t * .9 + 1)); }
    for (let i = 1; i < 5; i++) m("queue" + i, Y, (.02 + .012 * i) * sin(t * .9 - i * .7) + (.05 + .03 * i) * g * sin(a * 5 - i * .7));
  } },
  acanthostega: { taille: 1, vue: [.75, .34, 1], bouge(m, t, a) {      // clic : il nage sur place, la queue ondule, les pattes rament, puis il happe
    const g = geste(a, 4.2), v = a * 6, h = g * Math.max(0, sin(a * 2.6 - 1.2));
    m("tete", Y, .09 * sin(t * .5) * (1 - g) - .08 * g * sin(v)); m("tete", Z, .02 * sin(t * .8) + .16 * h); m("machoire", Z, -.008 - .008 * sin(t * 1.1) - .42 * h);
    for (const [c, s, d] of [["_G", -1, 0], ["_D", 1, 3.14]]) { m("bras" + c, Y, s * (.05 * sin(t * .8) + .4 * g * sin(v + d))); m("cuisse" + c, Y, s * (.05 * sin(t * .8 + 1) + .35 * g * sin(v + d + 1.6))); }
    for (let i = 1; i < 5; i++) m("queue" + i, Y, (.05 + .02 * i) * sin(t * 1.1 - i * .7) * (1 - g) + (.1 + .05 * i) * g * sin(v - i * .8));
  } },
};

export function decor(K) {
  const { T, W, D, scene, images: im, haut, place, roc, alea, bord } = K; roc.material.color.set(0xb5a28a);
  place(70, k => { const q = bord(.75)(); return q && [q[0], q[1], k < 7 ? alea(.1, .2) : alea(.015, .06), .7, .01]; }, roc.geometry, roc.material);      // galets
  /* La tranche du terrain, sur les côtés du socle */
  const terre = new T.MeshStandardMaterial({ map: im["ellesmere/sol"], color: 0x9c8468, roughness: 1, side: T.DoubleSide });
  for (const [n, f] of [[W, u => [u - W / 2, D / 2 + .006]], [D, u => [W / 2, u - D / 2]], [D, u => [-W / 2, u - D / 2]]]) { const N = 160, g = new T.PlaneGeometry(1, 1, N, 1), p = g.attributes.position, uv = g.attributes.uv; for (let i = 0; i < p.count; i++) { const u = (i % (N + 1)) / N * n, [x, z] = f(u), y = i > N ? -.02 : haut(x, z) + .004; p.setXYZ(i, x, y, z); uv.setXY(i, u * .5, y * .5); } g.computeVertexNormals(); const m = new T.Mesh(g, terre); m.receiveShadow = true; scene.add(m); }
  coupe(K, EAU, 0x4f7f74, 0x4f8a74, [-1.9, -2.35]);
  /* L'eau trouble : des voiles l'un derrière l'autre, et une paroi au bout du bras de rivière, visible seulement de l'intérieur */
  const voile = (l, x, z, r, opacity, side, color = 0x3f6f62) => { const v = new T.Mesh(new T.PlaneGeometry(l, EAU - .01), new T.MeshBasicMaterial({ color, transparent: opacity < 1, opacity, side, depthWrite: false, fog: false })); v.position.set(x, EAU / 2, z); v.rotation.y = r; scene.add(v); };
  for (const z of [-2, -1.4, -1]) voile(W / 2 + 1.9, W / 4 - .95, z, 0, .3, T.DoubleSide);
  voile(D / 2 + 2.35, W / 2 - .01, D / 4 - 1.175, -Math.PI / 2, 1, 0, 0x1c4038);
}
