/* Jurassique inférieur, Lyme Regis (Angleterre) : la mer vue en coupe, de l'air au fond vaseux. Unité : le mètre. La profondeur est réduite pour tenir dans la vitrine. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as ichtyosaure } from "../especes3d/ichtyosaure.js";
import { bete as asteroceras } from "../especes3d/asteroceras.js";

const MER = 3.1;      // hauteur de la surface

export const milieu = {
  large: 12, prof: 7.8, eau: true, regle: [2, "2 m"], brume: [0x3f8c9c, .014], sol: [0xffffff, 0xb9c4bc], relief: .035,
  cam: { r: 11.6, az: .02, el: .07, y: 2.35 }, echelle: ["humain", 1.75, "1,75 m", [-4.6, -1.6]],
  decor: ["lyme/fond", "dev/sol", "sil/bras", "ecorce"], fond: "lyme/fond", terre: "dev/sol", trame: [5, 3.2], modeles: ["rocher", "coquille"],
  lumiere: { ciel: 0xd8eef2, terre: 0x5a6a64, force: 1.35, contre: 0xbfe6ee, contreForce: 1.3, spot: 0xfff2dc },
  animaux: { ichtyosaure: { p: [-1.5, .95, 1.5], tour: [1.3, .7, .2] }, plesiosaurus: { p: [.9, 1.95, -.7], tour: [1.7, .8, -.1] }, dimorphodon: { p: [.6, 4.1, .1], tour: [2.5, 1.1, .24] },
    asteroceras: { p: [1.9, .75, 2.9], tour: [.3, .15, .06] } },
};

export const betes = {
  ichtyosaure,
  asteroceras: { ...asteroceras, taille: .01 },      // sculptée en centimètres
  plesiosaurus: { taille: 1, vue: [.7, .16, .98], vit: 1, bouge(m, t, a) {      // il « vole » sous l'eau avec ses quatre nageoires ; au clic : grands coups de nageoires, le cou qui balaie, puis il happe un poisson. Modèle sculpté gueule ouverte de 0,24
    const g = geste(a, 4.4), h = Math.max(0, 1 - Math.abs(a - 2.6) / .6), k = g * h * h * (3 - 2 * h), v = t * 1.5, b = (d, k) => k * (sin(v - d) * (1 - g) + 1.5 * g * sin(a * 3.6 - d));
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("avant" + c, X, s * (.12 + b(0, .3))); m("avant2" + c, X, s * b(.7, .16)); m("avant" + c, Y, s * b(1.5, .1)); m("arriere" + c, X, s * (.12 + b(2.2, .28))); m("arriere2" + c, X, s * b(2.9, .14)); }
    m("torse", Z, b(1.6, .015)); m("machoire", Z, .246 - .27 * k);
    for (let i = 1; i < 4; i++) { m("cou" + i, Y, .05 * sin(t * .45 - i * .5) * (1 - g) + .15 * g * sin(a * 1.9 - i * .35)); m("cou" + i, Z, .025 * sin(t * .6 - i * .6)); }
    m("tete", Y, .1 * sin(t * .45 - 2) + .15 * g * sin(a * 1.9 - 1.6)); for (let i = 1; i < 3; i++) m("queue" + i, Y, .06 * sin(t * .9 - i * .6)); } },
  dimorphodon: { taille: .01, vue: [.85, .2, .86], vit: 1, bouge(m, t, a) {      // sculpté en centimètres. Ailes courtes : battements rapides ; au clic : il bat plus fort et claque deux fois des mâchoires
    const g = geste(a, 3.8), o = g * Math.max(0, sin(a * 4.2 - 2.2)), b = d => .28 * sin(t * 5 - d) * (1 - g) + g * .5 * sin(a * 8 - d);
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("aile" + c, X, s * (.10 + b(0))); m("avant" + c, X, s * .40 * b(.5)); m("doigt1" + c, X, s * .42 * b(1)); m("doigt2" + c, X, s * .30 * b(1.4)); m("doigt3" + c, X, s * .26 * b(1.8)); m("patte" + c, X, s * .06 * sin(t * 1.7)); }
    m("torse", Z, .03 * sin(t * 5 + 1.6)); m("cou", Z, .05 - .06 * o); m("cou2", Z, .02 - .04 * o); m("tete", Z, -.05 + .04 * sin(t * .8) + .12 * o); m("cou2", Y, .08 * sin(t * .6 + .4)); m("tete", Y, .12 * sin(t * .6)); m("machoire", Z, -.36 * o);
    for (let i = 1; i < 4; i++) m("queue" + i, Z, .025 * sin(t * 5 - i * .7)); } },
};

/* Plusieurs formes réunies en une seule */
function joint(T, G) { const g = new T.BufferGeometry(), I = []; let k = 0; for (const o of G) { for (const i of o.index.array) I.push(i + k); k += o.attributes.position.count; }
  for (const [n, d] of [["position", 3], ["normal", 3], ["uv", 2], ["color", 3]]) g.setAttribute(n, new T.Float32BufferAttribute(G.flatMap(o => Array.from(o.attributes[n].array)), d)); g.setIndex(I); return g; }
/* Pentacrinites : lys de mer à longue tige, suspendu sous le bois flotté. Longueur 1, attaché en 0 (la forme pousse vers le haut, elle est retournée à la pose) */
function pentacrinites({ T, V, bouquet, alea }) {
  const tige = new T.CylinderGeometry(.009, .007, .76, 5, 60, true), P = tige.attributes.position, C = [];
  for (let i = 0; i < P.count; i++) { const y = P.getY(i) + .38; P.setXYZ(i, P.getX(i) + .05 * sin(y * 4), y, P.getZ(i) + .03 * sin(y * 6)); tige.attributes.uv.setXY(i, .5, .07); const v = (i / 6 | 0) % 2 ? .95 : .55; C.push(v, v, v); } tige.setAttribute("color", new T.Float32BufferAttribute(C, 3));
  return joint(T, [tige, bouquet(Array.from({ length: 22 }, (_, i) => ({ o: V(.005, .75, -.03), a: i * 2.4, el: alea(.5, 1.25), l: alea(.2, .29), w: .075, chute: alea(-.7, .1) })))]);
}
export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, plante, piece, troue, percer, alea, libre, bord, toile, garde } = K, roc = piece("rocher"); roc.material.color.set(0x8f9a98);
  place(12, () => { const q = bord(1)(); return q && [q[0], q[1], alea(.06, .3), .6, .04]; }, roc.geometry, roc.material);
  const dur = o => troue(new T.MeshStandardMaterial({ vertexColors: true, side: T.DoubleSide, roughness: .6, ...o }), percer, "roc");
  /* Coquilles d'ammonites vides, à demi enfoncées dans la vase, la spirale tournée vers le visiteur (à Lyme Regis, certaines dépassent 50 cm) */
  { const co = piece("coquille"), g = co.geometry, n = 13; g.computeBoundingSphere(); const { center: c, radius: r } = g.boundingSphere, mat = troue(co.material.clone(), percer, "roc"); mat.color.set(0xc9c6bb);
    const M = new T.InstancedMesh(g, mat, n), o = new T.Object3D(), vers = new T.Matrix4().makeTranslation(-c.x, -c.y, -c.z); let k = 0;
    for (let e = 0; e < 400 && k < n; e++) { const q = bord(.7)(); if (!q) continue; const R = alea(.09, .26), pli = alea(.45, 1.15); o.position.set(q[0], haut(q[0], q[1]) + R * (cos(pli) * .62 + .06), q[1]); o.rotation.set(-pli, alea(-.5, .5), 0, "YXZ"); o.rotateZ(alea(6.3)); o.scale.setScalar(R / r); o.updateMatrix(); M.setMatrixAt(k, o.matrix.multiply(vers)); M.setColorAt(k++, new T.Color().setHSL(0, 0, alea(.75, 1))); }
    M.count = k; M.castShadow = M.receiveShadow = true; M.frustumCulled = false; scene.add(M); }
  /* Huîtres Gryphaea posées sur la vase */
  const gr = new T.SphereGeometry(1, 28, 20), p = gr.attributes.position, C = []; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), f = Math.max(0, -x), v = .6 + .3 * sin(Math.hypot(x - 1, y) * 16); p.setXYZ(i, x * 1.1 + .25 * f * f, (y > 0 ? y * .12 : y * .75) + 1.1 * f * f * f, z * (.8 - .55 * f)); C.push(v, v * .96, v * .9); } gr.setAttribute("color", new T.Float32BufferAttribute(C, 3)); gr.computeVertexNormals();      // valve bombée au crochet enroulé
  const bancs = Array.from({ length: 9 }, () => bord(.8)() || [4, 2]);
  place(130, () => { const b = bancs[alea(9) | 0], x = b[0] + alea(-.8, .8), z = b[1] + alea(-.5, .5); return Math.abs(x) < W * .47 && Math.abs(z) < D * .47 ? [x, z, alea(.03, .055), 1, -.02] : null; }, gr, dur({ color: 0xb4b6b0 }));

  /* Bois flotté et ses Pentacrinites suspendus */
  im.ecorce.wrapS = im.ecorce.wrapT = T.RepeatWrapping; im.ecorce.repeat.set(1, 4); const bois = troue(new T.MeshStandardMaterial({ map: im.ecorce, bumpMap: im.ecorce, bumpScale: 4, roughness: .8, color: 0x9a8672 }), percer, "roc"), L = 3.4, ox = -3.1, oz = -2.2, cap = .18;
  const tr = new T.Group(), fut = (l, r0, r1) => { const g = new T.CylinderGeometry(r0, r1, l, 18, 24), q = g.attributes.position; for (let i = 0; i < q.count; i++) { const y = q.getY(i), a = Math.atan2(q.getZ(i), q.getX(i)), k = 1 + .1 * sin(a * 5 + y) + .06 * sin(y * 7 + a * 2); q.setX(i, q.getX(i) * k); q.setZ(i, q.getZ(i) * k); } g.computeVertexNormals(); const m = new T.Mesh(g, bois); m.castShadow = m.receiveShadow = true; return m; };
  const t0 = fut(L, .12, .17); t0.rotation.z = PI / 2; const t1 = fut(.8, .035, .06); t1.position.set(.7, .2, .1); t1.rotation.set(.5, 0, -.7); const t2 = fut(.6, .025, .05); t2.position.set(-.6, .1, -.25); t2.rotation.set(-1.1, 0, .6); tr.add(t0, t1, t2); tr.position.set(ox, MER + .02, oz); tr.rotation.y = cap; scene.add(tr);
  const n = 15, pm = new T.InstancedMesh(pentacrinites(K), plante(0xe8c8a8, .05, .7, im["sil/bras"]), n), o = new T.Object3D(); for (let i = 0; i < n; i++) { const d = (i / (n - 1) - .5) * L * .86, z = alea(-.08, .08); o.position.set(ox + d * cos(cap) + z * sin(cap), MER - .1, oz - d * sin(cap) + z * cos(cap)); o.rotation.set(PI + alea(-.1, .1), alea(6.3), alea(-.1, .1)); o.scale.setScalar(alea(.6, 1.45)); o.updateMatrix(); pm.setMatrixAt(i, o.matrix); pm.setColorAt(i, new T.Color().setHSL(0, 0, alea(.7, 1))); } pm.castShadow = true; pm.frustumCulled = false; scene.add(pm);

  /* La surface, puis l'eau vue par la tranche */
  const rides = garde(toile(256, 256, (c, w) => { c.fillStyle = "#808080"; c.fillRect(0, 0, w, w); c.lineWidth = 3; for (let i = 0; i < 620; i++) { c.strokeStyle = alea() > .5 ? "rgba(255,255,255,.28)" : "rgba(0,0,0,.28)"; c.beginPath(); c.ellipse(alea(w), alea(w), alea(8, 34), alea(1, 4), 0, 0, 7); c.stroke(); } })); rides.wrapS = rides.wrapT = T.RepeatWrapping; rides.repeat.set(5, 4); K.anime(t => rides.offset.set(t * .012, t * .009));
  const s = new T.Mesh(new T.PlaneGeometry(W, D), new T.MeshStandardMaterial({ color: 0x3f93a0, roughness: .12, transparent: true, opacity: .5, bumpMap: rides, bumpScale: 1.4, envMapIntensity: 1, side: T.DoubleSide, depthWrite: false })); s.rotation.x = -PI / 2; s.position.y = MER; scene.add(s);
  const vitre = (l, x, z, r) => { const v = new T.Mesh(new T.PlaneGeometry(l, MER), new T.MeshBasicMaterial({ color: 0x2f8fa0, transparent: true, opacity: .13, depthWrite: false, side: T.DoubleSide, fog: false })); v.position.set(x, MER / 2, z); v.rotation.y = r; scene.add(v);
    const b = new T.Mesh(new T.PlaneGeometry(l, .025), new T.MeshBasicMaterial({ color: 0xd6f6f4, transparent: true, opacity: .55, depthWrite: false, side: T.DoubleSide, fog: false })); b.position.set(x, MER, z); b.rotation.y = r; scene.add(b); };
  vitre(W, 0, D / 2, 0); vitre(D, -W / 2, 0, PI / 2); vitre(D, W / 2, 0, PI / 2);
  /* Les rayons de lumière du moteur ne doivent briller que sous la surface */
  let fait = false; K.anime(() => { if (fait) return; fait = true; scene.traverse(r => { if (r.name === "rayon") { r.scale.y = MER / (W * .8); r.position.y = MER / 2; } }); });
}
