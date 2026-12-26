import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";

/* Silurien, Guizhou. Unité : le centimètre. Une mer tropicale claire, vue au ras du fond */
export const milieu = {
  large: 50, prof: 33, eau: true, regle: [10, "10 cm"], brume: [0x2b7f9a, .008], sol: [0xffffff, 0xcdbfae],
  cam: { r: 54, az: .02, el: .17, y: 5.8 }, echelle: ["main", 18, "18 cm", [-12, -10]],
  decor: ["sil/fond", "sil/sol", "sil/corail", "sil/bras"], fond: "sil/fond", terre: "sil/sol", trame: [3.4, 2.3], modeles: ["rocher"],
  lumiere: { ciel: 0xd6f0f4, terre: 0x7a5a40, force: 1.3, contre: 0x8fdcf0, contreForce: 1.4, spot: 0xfff2dc },
  animaux: { fanjingshania: { p: [1, 11, 2.5], tour: [7.5, 2, .15] },
    qianodus: { p: [11, 14.5, -6], tour: [11, 2, -.13] }, ozarkodina: { p: [1, 5.5, 8], tour: [6, 2, .1] } },
};

export const betes = {
  fanjingshania: { taille: 1, vue: [.85, .12, .95], vit: 1, bouge(m, t, a) {
    const g = geste(a, 2.8), v = t * 4.2, k = Math.abs(cos(a * 3.1));
    m("tete", Y, .035 * sin(v + .8)); for (let i = 1; i < 6; i++) m("queue" + i, Y, (.03 + .035 * i) * (1 + .5 * g) * sin(v - i * .75));
    m("tete", Z, .16 * g * (1 - k)); m("machoire", Z, -.03 - .025 * sin(t * 1.6) - .42 * g * (1 - k));
    for (const [c, s] of [["_G", -1], ["_D", 1]]) { m("nageoire" + c, X, s * (.12 * sin(t * 1.5) - .25 * g)); m("nageoire" + c, Y, s * .08 * sin(t * 1.5 + 1)); } } },
  /* Connu par ses seules spirales de dents : 12 cm est une taille estimée. Au clic : il ouvre la gueule et montre ses dents */
  qianodus: { taille: 1, vue: [.75, .1, .95], vit: 1, bouge(m, t, a) {
    const g = geste(a, 3.2), v = t * 3.8;
    m("tete", Y, .035 * sin(v + .8)); for (let i = 1; i < 6; i++) m("queue" + i, Y, (.03 + .035 * i) * (1 + .5 * g) * sin(v - i * .75));
    m("tete", Z, .14 * g); m("machoire", Z, -.02 - .02 * sin(t * 1.6) - .42 * g);
    for (const [c, s] of [["_G", -1], ["_D", 1]]) m("nageoire" + c, X, s * (.1 * sin(t * 1.4) - .22 * g)); } },
  /* Conodonte : 4,5 cm est une taille estimée. Nage d'anguille ; au clic : une forte ondulation, la lèvre s'ouvre sur les pièces de la bouche */
  ozarkodina: { taille: 1, vue: [.75, .16, .95], vit: 1, bouge(m, t, a) {
    const g = geste(a, 3.4), v = t * 4.4;
    for (let i = 0; i < 7; i++) m("corps" + i, Y, (.05 + .035 * i) * (1 + .7 * g) * sin(v - i * .85));
    m("tete", Y, -.05 * sin(v)); m("tete", Z, .25 * g); m("levre", Z, -.7 * g * Math.abs(sin(a * 2.6))); } },
};

/* Plusieurs formes réunies en une seule */
function joint(T, G) { const g = new T.BufferGeometry(), I = []; let k = 0; for (const o of G) { for (const i of o.index.array) I.push(i + k); k += o.attributes.position.count; }
  for (const [n, d] of [["position", 3], ["normal", 3], ["uv", 2], ["color", 3]]) g.setAttribute(n, new T.Float32BufferAttribute(G.flatMap(o => Array.from(o.attributes[n].array)), d)); g.setIndex(I); return g; }
/* Crinoïde (lys de mer) : tige d'articles empilés, calice, couronne de bras. Hauteur 1 */
function crinoide({ T, V, bouquet, alea }, bras, ouvert) {
  const tige = new T.CylinderGeometry(.012, .015, .74, 7, 56, true), P = tige.attributes.position, n = P.count, C = [];
  for (let i = 0; i < n; i++) { const y = P.getY(i) + .32; P.setXYZ(i, P.getX(i) + .07 * y + .035 * sin(y * 7), y, P.getZ(i) + .03 * sin(y * 5)); tige.attributes.uv.setXY(i, .5, .07); const v = (i / 8 | 0) % 2 ? .95 : .5; C.push(v, v, v); } tige.setAttribute("color", new T.Float32BufferAttribute(C, 3));
  const cal = new T.SphereGeometry(.027, 12, 8); cal.scale(1, 1.25, 1); cal.translate(.05, .7, 0); const m = cal.attributes.position.count; for (let i = 0; i < m; i++) cal.attributes.uv.setXY(i, .5, .07); cal.setAttribute("color", new T.Float32BufferAttribute(new Float32Array(m * 3).fill(.8), 3));
  return joint(T, [tige, cal, bouquet(Array.from({ length: bras }, (_, i) => ({ o: V(.05, .71, 0), a: i / bras * 2 * PI, el: ouvert * alea(.9, 1.1), l: alea(.3, .37), w: .062, chute: alea(-.7, -.2) })))]);
}

export function decor(K) {
  const { T, W, D, images, place, plante, piece, troue, percer, alea, libre, bord, algue, relief } = K, roc = piece("rocher"), dur = o => troue(new T.MeshStandardMaterial({ roughness: .85, ...o }), percer, "roc" + (o.map ? "t" : "c"));
  const teinte = (g, f) => { const p = g.attributes.position, C = []; for (let i = 0; i < p.count; i++) { const v = f(i, p.getX(i), p.getY(i), p.getZ(i)); C.push(...v); } g.setAttribute("color", new T.Float32BufferAttribute(C, 3)); g.computeVertexNormals(); return g; };
  place(16, k => { const q = bord(6)(); return q && [q[0], q[1], k < 4 ? alea(1.6, 3) : alea(.3, 1), .6, .3]; }, roc.geometry, roc.material);
  /* Coraux tabulés en dôme : la photo d'alvéoles, déroulée depuis le sommet */
  const co = images["sil/corail"]; co.wrapS = co.wrapT = T.RepeatWrapping;
  const dome = new T.SphereGeometry(1, 48, 24, 0, 2 * PI, 0, 1.75), p = dome.attributes.position, uv = dome.attributes.uv; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), a = Math.atan2(z, x), t = Math.acos(Math.min(1, y)), r = .82 + .36 * relief(x * 1.6 + 5, z * 1.6 + y); uv.setXY(i, t * cos(a) * 1.3, t * sin(a) * 1.3); p.setXYZ(i, x * r, y * r * .72, z * r); } dome.computeVertexNormals();
  const X0 = [[-15, -8], [-11.5, -10.5], [13, -9], [17, -5.5], [8, -12.5], [-20, -3], [20, 3], [-7, -13], [-14, 10.5], [15.5, 10]];
  place(X0.length, k => [...X0[k], k < 6 ? alea(2, 3.6) : alea(1.1, 1.8), alea(.8, 1.15), .3], dome, dur({ map: co, bumpMap: co, bumpScale: 4, color: 0xe6d2b4 }));
  place(12, () => { const q = bord(5)(); return q && [q[0], q[1], alea(.5, 1.3), 1, .15]; }, dome, dur({ map: co, bumpMap: co, bumpScale: 4, color: 0xd99a86 }));
  /* Coraux solitaires en corne : cône courbé, côtes, calice creux aux cloisons rayonnantes */
  const corne = new T.CylinderGeometry(.36, .06, 1, 64, 12, true), fondC = new T.CylinderGeometry(.36, .02, .2, 64, 4, true); fondC.translate(0, .4, 0);
  const h = joint(T, [corne, fondC].map(g => teinte(g, (i, x, y, z) => { const c = .5 + .5 * cos(Math.atan2(z, x) * 32), v = g === corne ? .5 + .3 * c + .14 * sin(y * 40) : .25 + .75 * c * Math.hypot(x, z) / .36; return [v, v * .84, v * .68]; })));
  { const q = h.attributes.position; for (let i = 0; i < q.count; i++) { const y = q.getY(i) + .5; q.setXYZ(i, q.getX(i) + .32 * y * y, y, q.getZ(i)); } h.computeVertexNormals(); }
  place(24, () => { const q = bord(5)(); return q && [q[0], q[1], alea(.9, 2.3), 1, .12]; }, h, dur({ vertexColors: true, color: 0xd9b48c, side: T.DoubleSide }));
  /* Brachiopodes : coquilles côtelées posées sur le fond */
  const br = teinte(new T.SphereGeometry(.5, 40, 12), (i, x, y, z) => { const c = .5 + .5 * cos(Math.atan2(z, x + .5) * 34), v = .5 + .45 * c; return [v, v * .88, v * .74]; }); { const q = br.attributes.position; for (let i = 0; i < q.count; i++) { const x = q.getX(i), z = q.getZ(i); q.setXYZ(i, x, q.getY(i) * (.5 + .04 * cos(Math.atan2(z, x + .5) * 34)), z * (.85 + .5 * x)); } br.computeVertexNormals(); }
  place(75, () => { const q = bord(2)(); return q && [q[0], q[1], alea(.5, 1.3), 1, -.1]; }, br, dur({ vertexColors: true, color: 0xd8c4ac, roughness: .6 }));
  /* Prairies de crinoïdes */
  const im = images["sil/bras"], pres = (C, r) => () => { const c = C[alea(C.length) | 0], x = c[0] + alea(-r, r), z = c[1] + alea(-r, r) * .7; return Math.abs(x) < W * .47 && Math.abs(z) < D * .47 && libre(x, z, 4) ? [x, z, alea(5, 10.5)] : null; };
  place(26, pres([[-12, -6], [-18, -10], [16, -11], [4, -13.5]], 4), crinoide(K, 14, 1.15), plante(0xffe3cf, .05, .7, im)); place(20, pres([[19, -2], [-20, 1], [10, -9], [-4, -13]], 3.5), crinoide(K, 10, .8), plante(0xffc9a0, .05, .7, im));
  place(9, pres([[-15, 9], [19, 9]], 3), crinoide(K, 12, 1), plante(0xf2b8c2, .05, .7, im));
  place(46, () => { const q = bord(5)(); return q && [q[0], q[1], alea(1.5, 4)]; }, algue(), plante(0x55804a, .14));
}
