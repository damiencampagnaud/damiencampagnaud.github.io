/* QUATERNAIRE : la steppe à mammouths de Iakoutie, il y a 50 000 ans. Herbes sèches, laîches, saules nains, plaques de neige. Pas d'arbres. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";

export const milieu = {
  large: 16, prof: 11, eau: false, regle: [2, "2 m"], brume: [0xb9c2c8, .019], sol: [0xffffff, 0xc6bca6],
  cam: { r: 16.6, az: .02, el: .11, y: 1.7 }, echelle: ["humain", 1.75, "1,75 m", [-5.4, 3.7]],
  decor: ["qua/fond", "qua/sol", "qua/saule"], fond: "qua/fond", terre: "qua/sol", trame: [5, 3.4],
  lumiere: { ciel: 0xdde8f2, terre: 0x6d675c, force: 1.15, contre: 0xffe6c4, contreForce: 1.9, spot: 0xf4f3f0 },
  animaux: { mammouth: { p: [.2, 0, -.9], cap: -.3 } },
};

export const betes = {
  mammouth: { taille: 1, vue: [.8, .08, 1.1], haut: .02, bouge(m, t, a) {      // il lève la trompe et balance ses défenses
    const g = geste(a, 4.6), b = sin(a * 2.3), r = 1 - g;
    m("torse", Z, .008 * sin(t * .9)); m("cou", Z, .02 * sin(t * .4) + .05 * g); m("cou", Y, .05 * sin(t * .3) * r + .1 * g * b);
    m("tete", Z, .03 * sin(t * .4 - .5) + .12 * g); m("tete", Y, .07 * sin(t * .3 - .5) * r + .2 * g * b); m("tete", X, .05 * g * b);
    m("trompe1", Z, .04 * sin(t * .7) + .5 * g); m("trompe2", Z, .06 * sin(t * .7 - .6) + .62 * g); m("trompe3", Z, .08 * sin(t * .7 - 1.2) + g * (.6 + .1 * sin(a * 3))); m("trompe4", Z, .12 * sin(t * .7 - 1.8) - .1 + g * (.55 + .2 * sin(a * 3 - .6)));
    m("trompe1", X, .04 * sin(t * .5)); m("trompe3", X, .07 * sin(t * .5 - .9));
    m("queue1", X, .14 * sin(t * 1.1)); m("queue2", X, .2 * sin(t * 1.1 - .7)); } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, plante, bouquet, feuillage, piece, alea, libre, bord, relief, garde } = K;
  const roc = piece("rocher"); roc.material.color.set(0xb9b8b4);
  place(16, k => { const q = bord(2)(); return q && [q[0], q[1], k < 3 ? alea(.25, .4) : alea(.05, .16), .7, .04]; }, roc.geometry, roc.material);
  /* Plaques de neige : une seconde surface qui ne dépasse du sol que là où la neige s'est accumulée */
  { const g = new T.PlaneGeometry(W * .998, D * .998, 260, 180); g.rotateX(-PI / 2); const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), n = relief(x * .62 + 31, z * 1.05 + 12) + .05 * relief(x * 6, z * 6) + (z < -D * .2 ? .05 : 0); p.setY(i, haut(x, z) + Math.max(-.12, Math.min(.05, (n - .64) * .7))); }
    g.computeVertexNormals(); const m = new T.Mesh(g, new T.MeshStandardMaterial({ color: 0xd3dbe3, roughness: .8, bumpMap: im["qua/sol"], bumpScale: .6 })); m.receiveShadow = true; scene.add(m); }
  /* Herbes : des touffes de brins fins */
  const brins = (n, h, e) => feuillage(Array.from({ length: n }, () => { const a = alea(2 * PI), r = alea(.16), k = alea(e); return [V(cos(a) * r, -.03, sin(a) * r), V(cos(a) * k, 1, sin(a) * k).normalize(), h * alea(.55, 1.1), .016, alea(.7, 1.15)]; }));
  const paille = plante(0xc9ad74, .1, .9), laiche = plante(0x98935c, .1, .9);
  place(1500, () => { const q = bord(.6)(); return q && [q[0], q[1], alea(.22, .5)]; }, brins(38, 1, .9), paille, false); place(420, () => { const q = bord(.8)(); return q && [q[0], q[1], alea(.18, .36)]; }, brins(34, 1, 1.5), laiche, false);
  place(260, () => { const q = bord(1.4, .3)(); return q && [q[0], q[1], alea(.45, .75)]; }, brins(46, 1, .7), paille);
  /* Saules nains, au ras du sol */
  const saule = bouquet(Array.from({ length: 16 }, () => { const a = alea(2 * PI), r = alea(.25); return { o: V(cos(a) * r, -.04, sin(a) * r), a, el: alea(.35, 1.3), l: alea(.7, 1.05), w: alea(.55, .8), chute: alea(-.2, .4), tour: alea(-.5, .5) }; }));
  place(34, k => { const q = bord(1.9, k < 8 ? .46 : .1)(); return q && (k > 7 || Math.abs(q[0]) > W * .22) ? [q[0], q[1], alea(.4, .8), .85] : null; }, saule, plante(0xcdbf9a, .03, .7, im["qua/saule"]));
}
