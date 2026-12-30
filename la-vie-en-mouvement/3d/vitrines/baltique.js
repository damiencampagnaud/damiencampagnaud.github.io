/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { Z, X, geste, sin, PI } from "../outils.js";
import { bete as orthoceras } from "../especes3d/orthoceras.js";
import { marche, ecarte, fige } from "./mer_commun.js";

/* Ordovicien, calcaire à orthocères (Suède, Estonie). Unité : le centimètre. Une boue calcaire rouge, pleine de débris de coquilles : ni récif ni algues */
export const milieu = {
  large: 52, prof: 35, eau: true, relief: .03, regle: [10, "10 cm"], brume: [0x4f7478, .0078], sol: [0xffffff, 0xd2c2b4],
  cam: { r: 59, az: .02, el: .18, y: 5 }, echelle: ["main", 18, "18 cm", [-10, -12.5]],
  decor: ["baltique/fond", "sil/sol"], fond: "baltique/fond", terre: "sil/sol", trame: [3.4, 2.3], modeles: [],
  lumiere: { ciel: 0xd2e2e2, terre: 0x6a4a3a, force: 1.3, contre: 0xa6d0d4, contreForce: 1.4, spot: 0xfff2e0 },
  animaux: { orthoceras: { p: [1, 11, -1], tour: [8, 2.4, .06] }, asaphus: { p: [-6.5, 0, 9], cap: .35 }, echinosphaerites: { p: [9.5, 0, 8.5], cap: .5 } },
};

export const betes = {
  orthoceras,
  asaphus: { taille: 1, vue: [.75, .4, .95], bouge: marche(20) },
  echinosphaerites: { taille: 1, vue: [.6, .3, 1.05], bouge(m, t, a) {      // au clic : les petits bras se rabattent vers la bouche, l'un après l'autre
    const g = geste(a, 4); m("corps", Z, .015 * sin(t * .7)); m("corps", X, .012 * sin(t * .55 + 1) + .05 * g * sin(a * 3));
    [["00", 60, 0], ["01", 60, 1.1], ["10", 175, 2.2]].forEach(([n, d, p]) => { for (const [c, k] of [["_G", 1], ["_D", -1]]) ecarte(m, `bras${n}${c}`, k * d * PI / 180, .12 * sin(t * 1.1 + p + k) + g * (.3 - 1.0 * Math.max(0, sin(a * 3 + p + k * .5)))); }); } },
};

export function decor(K) {
  const { T, place, troue, percer, alea, bord, relief } = K;
  const E = [[12.4, 3.2, .75], [15.2, 1.6, 1.15], [16.8, 2.4, .6], [19, 3.6, .85], [-16, 1.5, 1], [-18.2, 3, .7], [-14.2, -.6, .55], [5, -9, 1.2], [7.4, -10.6, .8], [3, -11, .65], [20, -6, 1.1], [-20.5, -8, .9]];
  place(E.length, k => E[k], ...fige(K, "echinosphaerites"));
  const A = [[-1.5, -3.5, .85], [19, 1, .75], [-20.5, 10.5, .8]]; place(A.length, k => A[k], ...fige(K, "asaphus"));
  /* Coquilles droites vides, couchées sur le fond, souvent brisées */
  const teinte = (g, f) => { const p = g.attributes.position, C = []; for (let i = 0; i < p.count; i++) { const v = f(p.getX(i), p.getY(i), p.getZ(i)); C.push(v, v * .9, v * .78); } g.setAttribute("color", new T.Float32BufferAttribute(C, 3)); g.computeVertexNormals(); return g; };
  const dur = c => troue(new T.MeshStandardMaterial({ vertexColors: true, color: c, roughness: .7, side: T.DoubleSide }), percer, "rocc");
  const cone = (r0, r1, k) => { const c = new T.CylinderGeometry(r0, r1, 1, 32, 70, true), p = c.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), a = Math.atan2(p.getZ(i), p.getX(i)), b = Math.max(0, Math.abs(y) - .3) / .2; p.setY(i, y - Math.sign(y) * b * .16 * relief(a * 1.3 + k, y > 0 ? 3 : 8)); }      // bords cassés
    const g = teinte(c, (x, y, z) => (.3 + .75 * relief(x * 22 + k + 9, y * 9 + z * 22 + 9)) * (Math.abs((y * 17 + 50) % 1 - .5) > .46 ? .62 : 1)); g.rotateZ(PI / 2 - .02); g.translate(0, r0 * .7, 0); return g; };
  const couche = r => { const q = bord(r)(); return q && [q[0], q[1], alea(5, 13), 1, alea(.1, .45)]; }; place(7, () => couche(10), cone(.07, .006, 1), dur(0xe0c8b0)); place(8, () => { const q = couche(6); return q && [q[0], q[1], q[2] * .55, 1, q[4]]; }, cone(.12, .095, 5), dur(0xd0bcae));
  /* Éclats de coquilles */
  const eclat = teinte(new T.SphereGeometry(.5, 14, 6, 0, 2.4, .5, .9), (x, y, z) => .7 + .25 * sin(Math.hypot(x, z) * 40)); eclat.translate(0, -.22, 0);
  place(170, () => { const q = bord(1.5)(); return q && [q[0], q[1], alea(.4, 1.5), alea(.4, .8)]; }, eclat, dur(0xe6d8c6));
}
