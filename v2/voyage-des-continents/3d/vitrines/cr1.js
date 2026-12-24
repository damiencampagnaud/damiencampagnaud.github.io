/* Crétacé inférieur, Bernissart (Belgique) : Iguanodon au bord d'un marais. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";

const MARE = [8.6, 6.4, 6.2, 2.9];

export const milieu = {
  large: 31, prof: 21, eau: false, regle: [5, "5 m"], brume: [0x9aa6a6, .012], sol: [0xffffff, 0xbdb9aa],
  cam: { r: 29, az: .02, el: .11, y: 2.95 }, mare: MARE, echelle: ["humain", 1.75, "1,75 m", [-8.6, 3.2]],
  decor: ["cr1/fond", "cr1/sol", "cr1/cycas", "cr1/prele", "tri/araucaria", "rameau", "fronde", "ecorce"], fond: "cr1/fond", terre: "cr1/sol",
  lumiere: { ciel: 0xcfdce4, terre: 0x4c5040, force: 1, contre: 0xfff0d0, contreForce: .8, spot: 0xfff0d8 },
  animaux: { iguanodon: { p: [-.4, -.07, -1.4], cap: -.3 } },
};

export const betes = {
  iguanodon: { taille: 1, vue: [.66, .08, .96], haut: .1, bouge(m, t, a) {
    const g = geste(a, 5.4), r = .012 * sin(t * 1.05), b = .62 * g, e = g * sin(a * 3.6);      // b : il se dresse, hanches et pieds immobiles ; e : coups d'éperon
    m("bassin", Z, b); m("torse", Z, r + .12 * g);
    m("cou1", Z, -r - .22 * g + .04 * sin(t * .45)); m("cou2", Z, -.18 * g + .05 * sin(t * .45 - .6)); m("tete", Z, -.24 * g - .06 + .05 * sin(t * .45 - 1));
    m("cou1", Y, .07 * sin(t * .31)); m("cou2", Y, .1 * sin(t * .31 - .4)); m("tete", Y, .13 * sin(t * .31 - .8)); m("machoire", Z, -.035 + .035 * sin(t * 3.1) * (sin(t * .5) > 0 ? 1 : 0));      // il mâche par moments
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .05 * sin(t * .7 - i * .6)); m("queue" + i, Z, -b * [.62, .28, .1, .04][i - 1]); }
    for (const [k, cu, ja, pi, or] of [["_G", -.12, -.037, -.093, .25], ["_D", .32, -.246, -.074, 0]]) { m("cuisse" + k, Z, cu - b); m("jambe" + k, Z, ja); m("pied" + k, Z, pi); m("orteils" + k, Z, or); }
    for (const [k, s, ep, av, ma] of [["_G", 1, .15, .13, -.28], ["_D", -1, -.25, .31, -.06]]) { const q = 1 - g, u = s * e; m("epaule" + k, Z, ep * q - r * q - g * .25 + .28 * u); m("avantbras" + k, Z, av * q + g * .75 + .22 * u); m("main" + k, Z, ma * q - g * .8 + .15 * u); } } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, plante, bouquet, touffe, piece, troue, percer, alea, libre, bord, br, toile, garde, spot } = K, R = (a, b) => alea(a, b);
  const mare = (x, z, k = 1.15) => Math.hypot((x - MARE[0]) / MARE[2], (z - MARE[1]) / MARE[3]) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !mare(...q) && Math.hypot(q[0] + 8.6, q[1] - 3.2) > 1.6 ? q : null; };
  const roc = piece("rocher"); place(16, k => { const q = sec(4)(); return q && [q[0], q[1], k < 4 ? R(.6, 1.1) : R(.12, .35), .7, .05]; }, roc.geometry, roc.material);

  /* Fougères, prêles au bord de l'eau */
  const fr = touffe(11, 1, .3, [.7, 1.15], 1.5), mf = plante(0xbccba4, .05, .7, im.fronde);
  place(105, () => { const q = sec(3.6)(); return q && [q[0], q[1], R(.5, 1.2)]; }, fr, mf); place(80, () => { const q = sec(4, 0)(); return q && [q[0], q[1], R(1, 2.1)]; }, fr, mf);
  const pr = bouquet(Array.from({ length: 9 }, () => { const x = R(-.5, .5), z = R(-.5, .5), l = R(.55, 1); return { o: V(x, 0, z), a: R(0, 6.3), el: R(1.42, 1.56), l, w: l * .3, chute: .05 }; }));
  place(75, () => { const a = R(0, 2 * PI), d = R(.85, 1.3), x = MARE[0] + cos(a) * MARE[2] * d, z = MARE[1] + sin(a) * MARE[3] * d; return sin(a) < .5 && libre(x, z, 4) && x < W * .47 && z < D * .46 ? [x, z, R(.8, 1.7)] : null; }, pr, plante(0xc4d2a8, .03, .6, im["cr1/prele"]));

  /* Cycadales : tronc court et couronne de feuilles raides */
  im.ecorce.wrapS = im.ecorce.wrapT = T.RepeatWrapping; im.ecorce.repeat.set(2, 9); const me = troue(new T.MeshStandardMaterial({ map: im.ecorce, bumpMap: im.ecorce, bumpScale: 6, roughness: .95, color: 0xc4c0b2 }), percer, "roc");
  const cy = bouquet(Array.from({ length: 22 }, (_, i) => ({ o: V(cos(i * 2.4) * .12, .85, sin(i * 2.4) * .12), a: i * 2.4 + R(-.15, .15), el: .1 + 1.2 * (i / 22), l: R(1.5, 1.95), w: R(.5, .62), chute: R(.5, .95), tour: R(-.25, .25) })));
  const souche = new T.CylinderGeometry(.2, .3, 1, 18, 6); souche.translate(0, .42, 0); const pc = [];
  place(13, k => { const x = (k % 2 ? 1 : -1) * R(W * .17, W * .46), z = R(-D * .4, D * .02); if (!libre(x, z, 4.4) || mare(x, z, 1.3) || pc.some(p => Math.hypot(p[0] - x, p[1] - z) < 1.9)) return null; const e = R(.8, 1.4); pc.push([x, z, e]); return [x, z, e]; }, cy, plante(0xb4c49c, .012, .85, im["cr1/cycas"])); place(pc.length, k => pc[k], souche, me);

  /* Conifères */
  const tronc = new T.CylinderGeometry(.3, .46, 22, 36, 60, true); { const p = tronc.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i) + 11, z = p.getZ(i), a = Math.atan2(z, x), k = 1 + .04 * sin(a * 9 + sin(y * .5)) + (.5 + .7 * Math.max(0, sin(a * 5 + 1))) * Math.exp(-y * 1.1) * 1.1 + .05 * br(a * 4 + 20, y * 1.4); p.setXYZ(i, x * k, y - .15, z * k); } tronc.computeVertexNormals(); }
  const pieds = []; place(17, k => { const x = (k % 2 ? 1 : -1) * R(W * .2, W * .47), z = R(-D * .47, -D * .14); if (pieds.some(p => Math.hypot(p[0] - x, p[1] - z) < 2.1) || pc.some(p => Math.hypot(p[0] - x, p[1] - z) < 1) || !libre(x, z, 4)) return null; const e = R(.7, 1.4); pieds.push([x, z, e]); return [x, z, e]; }, tronc, me);
  const etage = (el, l, w, pend) => bouquet(Array.from({ length: 30 }, (_, i) => { const a = i % 6 * PI / 3 + (i % 5) * .05, s = Math.floor(i / 6) / 4, d = .3 + 1.7 * s; return { o: V(cos(a) * d, -.35 * s * s, sin(a) * d), a: a + (s === 1 ? 0 : (Math.floor(i / 6) % 2 ? 1 : -1) * R(.35, .95)), el: R(...el), l: R(...l), w: R(...w), chute: R(.3, .8), tour: R(-.5, .5), pend }; }));
  const branches = (geo, mat, P, n) => { const m = new T.InstancedMesh(geo, mat, P.length * n), o = new T.Object3D(); for (let i = 0; i < P.length * n; i++) { const [x, z] = P[i % P.length], j = Math.floor(i / P.length); o.position.set(x, haut(x, z) + 5.4 + j * 1.35 + R(-.4, .4), z); o.rotation.set(0, R(0, 6.3), 0); o.scale.setScalar(R(.85, 1.25)); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, new T.Color().setHSL(0, 0, R(.55, 1))); } m.castShadow = m.receiveShadow = true; m.frustumCulled = false; scene.add(m); };
  branches(etage([-.35, .2], [.9, 1.35], [.45, .65]), plante(0xc6d2ae, .008, .75, im["tri/araucaria"]), pieds.filter((_, i) => i % 3), 8);
  branches(etage([-.9, -.1], [.9, 1.4], [.5, .75], true), plante(0xaebd8a, .01, .75, im.rameau), pieds.filter((_, i) => !(i % 3)), 8);
  { const c = troue(new T.MeshStandardMaterial({ color: 0x7a624a, roughness: .95 }), percer, "roc"), b = new T.Mesh(new T.CylinderGeometry(.36, .48, 7, 28), [me, c, c]); b.position.set(-10.4, haut(-10.4, 7.6) + .3, 7.6); b.rotation.set(0, -.14, PI / 2 + .01); b.castShadow = b.receiveShadow = true; scene.add(b); }      // tronc couché

  /* Marais */
  { const e = K.mare(MARE[0], MARE[1], MARE[2] * 1.3, MARE[3] * 1.3); e.position.y += W * .004; e.material.bumpScale = .35; }
  spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(6px)"; for (let i = 0; i < 170; i++) { x.fillStyle = `rgba(44,52,48,${R(.1, .32)})`; x.beginPath(); x.ellipse(R(0, w), R(0, w), R(8, 34), R(4, 15), R(0, 6), 0, 7); x.fill(); } }));      // lumière tachetée
}
