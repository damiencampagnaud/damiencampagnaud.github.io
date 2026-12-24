/* Trias supérieur, Ischigualasto (Argentine) : Eoraptor au bord d'une plaine d'inondation. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";

const TRONCS = [[-2.15, -1.15, 1.15], [-1.35, -1.38, .8], [2.2, -1.2, 1], [1.62, -1.42, .7], [-2.42, -.35, .75]];      // x, z, grosseur
const MARE = [1.72, .95, .9, .4];

export const milieu = {
  large: 5.2, prof: 3.3, eau: false, regle: [1, "1 m"], brume: [0xa08c78, .06], sol: [0xffffff, 0xcdbfb2],
  cam: { r: 5.3, az: .03, el: .1, y: .6 }, mare: MARE, echelle: ["humain", 1.75, "1,75 m", [-1.55, -.05]],
  decor: ["tri/fond", "tri/sol", "tri/dicroidium", "tri/araucaria", "cr1/prele", "fronde", "ecorce"], fond: "tri/fond", terre: "tri/sol", trame: [4, 2.6],
  lumiere: { ciel: 0xc9d3dc, terre: 0x6b4a38, force: .95, contre: 0xffb870, contreForce: 1.5, spot: 0xffe6c4 },
  animaux: { eoraptor: { p: [.05, -.012, .3], cap: -.3 } },
};

/* Petit bruit par paliers : la tête reste immobile, puis change de direction d'un coup, comme chez un oiseau */
const hasard = n => { const s = sin(n * 91.7) * 4373.3; return (s - Math.floor(s)) * 2 - 1; };
const regard = (t, d, n) => { const k = Math.floor(t / d), u = Math.min(1, (t / d - k) * 7), e = u * u * (3 - 2 * u); return hasard(k - 1 + n) * (1 - e) + hasard(k + n) * e; };

export const betes = {
  eoraptor: { taille: 1, vue: [.62, .1, .92], bouge(m, t, a) {
    const g = geste(a, 5.2), c = geste(a - 1.7, 3.5), p = 1 - c, v = g * p * Math.max(0, sin(a * 7)), o = Math.min(1, g * p * (.55 + .45 * sin(a * 7)) + .3 * c), f = a * 13, r = .012 * sin(t * 1.9);      // g : tout le geste, v : coups de tête, c : course sur place, o : gueule ouverte
    m("bassin", Z, .05 * c * sin(f * 2) - .05 * c); m("torse", Z, r - .06 * v);
    m("machoire", Z, .42 - .44 * o - .02 * Math.max(0, sin(t * .7)));
    m("cou1", Z, -.32 * v - .2 * c - r); m("cou2", Z, -.2 * v + .1 * c); m("tete", Z, .4 * v + .14 * c + .1 * regard(t, 2.3, 40) * p);
    m("cou1", Y, .16 * regard(t, 1.7, 3) * p); m("tete", Y, .42 * regard(t, 1.7, 3) * p); m("tete", X, .16 * regard(t, 2.9, 17) * p);
    for (let i = 1; i < 6; i++) { m("queue" + i, Y, .05 * sin(t * .9 - i * .7) + .1 * c * sin(f - i * .5)); m("queue" + i, Z, -.02); }
    for (const [k, s, cu, ja, pi, or] of [["_G", f, -.15, 0, -.249, .4], ["_D", f + PI, .5, 0, -.378, -.12]]) {      // au repos : pose de marche, pieds à plat
      const h = Math.max(0, cos(s)); m("cuisse" + k, Z, cu * p + c * (.16 + .58 * sin(s))); m("jambe" + k, Z, ja * p - c * (.12 + .95 * h)); m("pied" + k, Z, pi * p + c * (.75 * h - .1)); m("orteils" + k, Z, or * p - c * .7 * h);
      m("bras" + k, Z, -.12 + .06 * sin(t * 1.3) - .3 * c + .2 * c * sin(s + PI)); m("avantbras" + k, Z, .45 + .35 * c); m("main" + k, Z, -.2 + .1 * sin(t * 1.3 + 1)); } } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, plante, bouquet, touffe, piece, troue, percer, alea, libre, bord } = K, R = (a, b) => alea(a, b);
  const mare = (x, z, k = 1.2) => Math.hypot((x - MARE[0]) / MARE[2], (z - MARE[1]) / MARE[3]) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !mare(...q) && Math.hypot(q[0] + 1.55, q[1] + .05) > .45 ? q : null; };
  const roc = piece("rocher"); place(34, k => { const q = sec(.55)(); return q && [q[0], q[1], k < 5 ? R(.09, .17) : R(.012, .045), .7, .008]; }, roc.geometry, roc.material);

  /* Dicroidium : fougère à graines, fronde fourchue */
  const di = bouquet(Array.from({ length: 38 }, () => { const a = R(0, 2 * PI), r = R(0, .2); return { o: V(cos(a) * r, R(0, .55), sin(a) * r), a, el: R(.3, 1.4), l: R(.4, .62), w: R(.24, .34), chute: R(.3, .9), tour: R(-.5, .5) }; }));
  place(24, k => { const q = sec(k < 18 ? 1 : .8, k < 18 ? .04 : .46)(); return q && (k < 18 || Math.abs(q[0]) > W * .36) ? [q[0], q[1], k < 18 ? R(.4, .78) : R(.24, .36)] : null; }, di, plante(0xb2c690, .03, .8, im["tri/dicroidium"]));
  /* Fougères basses */
  const fr = touffe(10, 1, .3, [.6, 1.15], 1.4), mf = plante(0xc9c795, .05, .7, im.fronde);
  place(46, () => { const q = sec(.62)(); return q && [q[0], q[1], R(.12, .27)]; }, fr, mf); place(26, () => { const q = sec(.7, -.08)(); return q && [q[0], q[1], R(.3, .48)]; }, fr, mf);
  /* Prêles, serrées au bord de l'eau */
  const pr = bouquet(Array.from({ length: 7 }, () => { const x = R(-.35, .35), z = R(-.35, .35), l = R(.55, 1); return { o: V(x, 0, z), a: R(0, 6.3), el: R(1.42, 1.56), l, w: l * .3, chute: .05 }; })), mp = plante(0xd8dcae, .03, .6, im["cr1/prele"]);
  place(48, () => { const a = R(0, 2 * PI), d = R(.95, 1.4), x = MARE[0] + cos(a) * MARE[2] * d, z = MARE[1] + sin(a) * MARE[3] * d; return sin(a) < .45 && libre(x, z, .6) && x < W * .47 && z < D * .46 ? [x, z, R(.22, .5)] : null; }, pr, mp);

  /* Conifères : fût droit, étages de branches */
  const tronc = new T.CylinderGeometry(.075, .13, 5, 24, 30, true); { const p = tronc.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i) + 2.5, z = p.getZ(i), k = 1 + .8 * Math.exp(-y * 7) * (.6 + .4 * sin(Math.atan2(z, x) * 5)) + .03 * sin(y * 9 + x * 40); p.setXYZ(i, x * k, y - .04, z * k); } tronc.computeVertexNormals(); }
  im.ecorce.wrapS = im.ecorce.wrapT = T.RepeatWrapping; im.ecorce.repeat.set(1, 7); const me = troue(new T.MeshStandardMaterial({ map: im.ecorce, bumpMap: im.ecorce, bumpScale: 3, roughness: .95, color: 0xd8c8b8 }), percer, "roc");
  const mt = new T.InstancedMesh(tronc, me, TRONCS.length), et = bouquet(Array.from({ length: 42 }, (_, i) => { const a = i % 6 * PI / 3, s = Math.floor(i / 6) / 6, d = .1 + .62 * s; return { o: V(cos(a) * d, .1 * s - .2 * s * s, sin(a) * d), a: a + (s === 1 ? 0 : (i % 12 < 6 === !!(Math.floor(i / 6) % 2) ? 1 : -1) * R(.4, .95)), el: R(-.1, .35), l: R(.26, .42) * (1.15 - .4 * s), w: R(.13, .19), chute: R(.2, .6), tour: R(-.5, .5) }; }));
  const N = 8, mb = new T.InstancedMesh(et, plante(0xc9d4a8, .02, .75, im["tri/araucaria"]), TRONCS.length * N), o = new T.Object3D();
  TRONCS.forEach(([x, z, e], i) => { o.position.set(x, haut(x, z), z); o.rotation.set(0, i, 0); o.scale.set(e, 1, e); o.updateMatrix(); mt.setMatrixAt(i, o.matrix);
    for (let j = 0; j < N; j++) { o.position.set(x, haut(x, z) + 1.55 + j * .36 + R(-.05, .05), z); o.rotation.set(0, j * 1.3 + i, 0); o.scale.setScalar(e * (1.05 - j * .07)); o.updateMatrix(); mb.setMatrixAt(i * N + j, o.matrix); mb.setColorAt(i * N + j, new T.Color().setHSL(0, 0, R(.65, 1))); } });
  for (const k of [mt, mb]) { k.castShadow = k.receiveShadow = true; k.frustumCulled = false; scene.add(k); }
  { const c = troue(new T.MeshStandardMaterial({ color: 0x8a6a4c, roughness: .95 }), percer, "roc"), b = new T.Mesh(new T.CylinderGeometry(.075, .1, 1.7, 20), [me, c, c]); b.position.set(-1.35, haut(-1.35, 1.2) + .07, 1.2); b.rotation.set(0, .16, PI / 2 + .02); b.castShadow = b.receiveShadow = true; scene.add(b); }      // tronc apporté par la crue

  /* Flaque laissée par la crue */
  { const e = K.mare(MARE[0], MARE[1], MARE[2] * 1.3, MARE[3] * 1.3, 0x33302a); e.position.y += W * .005; e.material.bumpScale = .35; }
}
