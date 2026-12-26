/* Jurassique supérieur, archipel de Solnhofen (Bavière) : le bord d'une île basse et sa lagune. Unité : le centimètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as archaeopteryx } from "../especes3d/archaeopteryx.js";
import { bete as rhamphorhynchus } from "../especes3d/rhamphorhynchus.js";

const MARE = [48, 46, 100, 44], LIM = [50, 60, PI + .3];      // la lagune ; la limule : x, z, cap

export const milieu = {
  large: 330, prof: 215, eau: false, regle: [50, "50 cm"], brume: [0xc4d2d4, .0008], sol: [0xffffff, 0xd9d2c2],
  cam: { r: 318, az: .02, el: .15, y: 48 }, mare: MARE, echelle: ["main", 18, "18 cm", [-112, 72], .65],
  decor: ["solnhofen/fond", "solnhofen/sol", "jur/araucaria", "jur/cycas"], fond: "solnhofen/fond", terre: "solnhofen/sol", trame: [4, 2.6],
  lumiere: { ciel: 0xd6e6ee, terre: 0x8a7a60, force: 1.05, contre: 0xffe0b0, contreForce: 1.3, spot: 0xfff4e0 },
  animaux: { archaeopteryx: { p: [74, 0, -32], cap: PI + .45 }, rhamphorhynchus: { p: [2, 98, -20], tour: [56, 26, .24] }, compsognathus: { p: [-82, 0, 34], cap: .25 }, mesolimulus: { p: [LIM[0], 0, LIM[1]], cap: LIM[2] } },
};

/* La tête reste immobile, puis change de direction d'un coup */
const hasard = n => { const s = sin(n * 91.7) * 4373.3; return (s - Math.floor(s)) * 2 - 1; };
const regard = (t, d, n) => { const k = Math.floor(t / d), u = Math.min(1, (t / d - k) * 7), e = u * u * (3 - 2 * u); return hasard(k - 1 + n) * (1 - e) + hasard(k + n) * e; };

export const betes = {
  archaeopteryx, rhamphorhynchus,
  compsognathus: { taille: 1, vue: [.7, .12, .95], bouge(m, t, a) {      // au clic : il court, le corps tendu et la queue en balancier
    const c = geste(a, 4), p = 1 - c, f = a * 14, r = .015 * sin(t * 2);
    m("bassin", Z, -.05 * c + .04 * c * sin(f * 2)); m("torse", Z, r); m("cou1", Z, -r - .28 * c); m("cou2", Z, -.05 * c); m("tete", Z, .3 * c + .1 * regard(t, 2.3, 40) * p);
    m("cou1", Y, .16 * regard(t, 1.8, 3) * p); m("tete", Y, .45 * regard(t, 1.8, 3) * p); m("tete", X, .15 * regard(t, 2.9, 17) * p);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .05 * sin(t * .9 - i * .7) + .1 * c * sin(f - i * .5)); m("queue" + i, Z, .02 * sin(t * .7 - i * .5)); }
    for (const [k, s, cu, ja, pi, or] of [["_G", f, .22, -.1, -.12, 0], ["_D", f + PI, -.14, -.06, .02, .18]]) {      // au repos : un pied devant l'autre, à plat
      const h = Math.max(0, cos(s)); m("cuisse" + k, Z, cu * p + c * (.12 + .55 * sin(s))); m("jambe" + k, Z, ja * p - c * (.1 + .9 * h)); m("pied" + k, Z, pi * p + c * (.7 * h - .05)); m("orteils" + k, Z, or * p - c * .6 * h);
      m("bras" + k, Z, .06 * sin(t * 1.3) - .15 * c + .15 * c * sin(s + PI)); m("avantbras" + k, Z, .2 + .3 * c); m("main" + k, Z, .08 * sin(t * 1.3 + 1)); } } },
  mesolimulus: { taille: 1, vue: [.75, .42, .95], bouge(m, t, a) {      // presque immobile ; au clic : ses derniers pas, l'aiguillon qui se relève
    const g = geste(a, 4.4); m("abdomen", Z, .03 * sin(t * .5) + .16 * g * sin(a * 2.4)); m("dard1", Z, -.04 + .03 * sin(t * .5 - .6) - .28 * g * (.6 + .4 * sin(a * 2.4))); m("dard1", Y, .05 * sin(t * .4) + .2 * g * sin(a * 1.8)); m("tronc", Z, .03 * g * sin(a * 4.8));
    for (let i = 0; i < 5; i++) for (const [c, s] of [["_G", 1], ["_D", -1]]) m("patte" + i + c, Y, s * (.03 + .3 * g) * sin(t * .8 * (1 - g) + a * 5 * g - i * 1.2 + (s > 0 ? 0 : PI))); } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, plante, bouquet, touffe, piece, troue, percer, alea, libre, bord } = K, roc = piece("rocher"); roc.material.color.set(0xf2e8d2);
  const eau = (x, z, k = 1.25) => Math.hypot((x - MARE[0]) / MARE[2], (z - MARE[1]) / MARE[3]) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !eau(...q) ? q : null; };
  /* Dalles et éclats de calcaire */
  place(16, () => { const q = sec(42, .1)(); return q && [q[0], q[1], alea(12, 26), .28, 2]; }, roc.geometry, roc.material); place(70, () => { const q = sec(20)(); return q && [q[0], q[1], alea(1, 4.5), .45, .3]; }, roc.geometry, roc.material);
  /* Conifères bas à rameaux écailleux (type Brachyphyllum) */
  const co = bouquet(Array.from({ length: 34 }, () => { const a = alea(2 * PI), r = alea(.16); return { o: V(cos(a) * r, alea(0, .5), sin(a) * r), a, el: alea(.35, 1.45), l: alea(.38, .6), w: alea(.26, .38), chute: alea(.1, .7), tour: alea(-.6, .6) }; })), mc = plante(0xc2c49a, .0004, .8, im["jur/araucaria"]);
  place(13, k => { const q = sec(k < 9 ? 52 : 40, k < 9 ? -.12 : .46)(); return q && (k < 9 || Math.abs(q[0]) > W * .38) && Math.hypot(q[0] + 112, q[1] - 72) > 34 ? [q[0], q[1], k < 9 ? alea(34, 62) : alea(18, 30), 1, 2] : null; }, co, mc);
  /* Bennettitales : tronc court et couronne de feuilles raides */
  const X0 = [[-150, -84, 1], [-66, -78, 1.15], [30, -88, 1.2], [148, -72, 1.05], [146, 6, .7], [-152, 18, .75]], tr = new T.CylinderGeometry(6, 8, 17, 26, 16), p = tr.attributes.position; for (let i = 0; i < p.count; i++) { const a = Math.atan2(p.getZ(i), p.getX(i)), y = p.getY(i), k = 1 + .1 * sin(a * 9 + y * 1.6) * cos(y * 1.6) + .12 * cos(y * .18); p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); } tr.computeVertexNormals();
  const mt = troue(new T.MeshStandardMaterial({ color: 0x7a6650, roughness: .95 }), percer, "roc"), cy = touffe(17, 46, 11, [.35, 1.25], .8), mf = plante(0xb4bd8e, .0004, .6, im["jur/cycas"]);
  const P = X0.map(([x, z, e]) => { const b = new T.Mesh(tr, mt); b.scale.setScalar(e); b.position.set(x, haut(x, z) + 7 * e, z); b.castShadow = b.receiveShadow = true; scene.add(b); return [x, z, e, 1, -14 * e]; }); place(P.length, k => P[k], cy, mf);
  /* La piste de la limule, sur le fond de la lagune : deux rangs d'empreintes et le sillon de l'aiguillon */
  const mp = new T.MeshStandardMaterial({ color: 0x8d8063, roughness: 1, transparent: true, opacity: .75, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 }), rond = new T.CylinderGeometry(1, 1, .02, 10), trait = new T.PlaneGeometry(1.7, .35); trait.rotateX(-PI / 2);
  const chemin = s => { const a = LIM[2] - .009 * s; return [LIM[0] - 6 * cos(LIM[2]) - s * cos(a), LIM[1] + 6 * sin(LIM[2]) + s * sin(a), a]; }, n = 40, pas = new T.InstancedMesh(rond, mp, n * 2), sil = new T.InstancedMesh(trait, mp, n), o = new T.Object3D();
  for (let i = 0; i < n; i++) { const [x, z, a] = chemin(i * 1.6); for (const s of [1, -1]) { const u = x + s * (2.3 + .5 * (i % 3)) * sin(a), v = z + s * (2.3 + .5 * (i % 3)) * cos(a); o.position.set(u, haut(u, v) + .12, v); o.rotation.set(0, a + s * .5, 0); o.scale.set(.55, 1, .22); o.updateMatrix(); pas.setMatrixAt(i * 2 + (s > 0 ? 0 : 1), o.matrix); } o.position.set(x, haut(x, z) + .1, z); o.rotation.set(0, a, 0); o.scale.setScalar(1); o.updateMatrix(); sil.setMatrixAt(i, o.matrix); }
  for (const m of [pas, sil]) { m.receiveShadow = true; m.frustumCulled = false; scene.add(m); }
  /* L'eau de la lagune, claire et très peu profonde */
  const e = K.mare(MARE[0], MARE[1], MARE[2] * 1.12, MARE[3] * 1.15, 0x1c8f98); e.material.opacity = .4; e.material.depthWrite = false; e.position.y += 2.2;
}
