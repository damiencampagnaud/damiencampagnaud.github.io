/* Big Bend (Texas), toute fin du Crétacé : une plaine de rivières et de petits lacs, loin de la mer, à la saison sèche. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as quetzalcoatlus } from "../especes3d/quetzalcoatlus.js";

export const milieu = {
  large: 56, prof: 38, eau: false, regle: [10, "10 m"], brume: [0xcdbfa4, .005], sol: [0xfff4e2, 0xd2c2a8],
  cam: { r: 52, az: .02, el: .12, y: 5.2 }, mare: [10.5, 12.6, 14, 4], echelle: ["humain", 1.75, "1,75 m", [-19.5, 12.6]],
  decor: ["bigbend/fond", "groenland_d/sol", "neo/branche", "neo/ecorce"], fond: "bigbend/fond", terre: "groenland_d/sol", trame: [12, 8.2],
  lumiere: { ciel: 0xdcdfe0, terre: 0x7a6248, force: 1, contre: 0xffe2b4, contreForce: 1.2, spot: 0xffeed2 },
  animaux: { quetzalcoatlus: { p: [-12.6, 0, 9.4], cap: -.2 }, alamosaurus: { p: [4.6, 0, -6], cap: .1 } },
};
const demi = { quetzalcoatlus: 3, alamosaurus: 11 };   // demi-longueurs, pour garder les corps dégagés

export const betes = {
  quetzalcoatlus,
  alamosaurus: { taille: 1, appui: true, vue: [.76, .06, .86], bouge(m, t, a) {      // clic : il lève son long cou, regarde de côté et appelle, gueule ouverte ; la queue balance. Modèle sculpté gueule ouverte de 0,22
    const g = geste(a, 5.4), r = .015 * sin(t * .35), c = g * sin(a * 1.15), o = g * Math.max(0, sin(a * 1.9 - 1.6));
    m("torse", Z, .006 * sin(t * .8) + .02 * g); m("cou1", Z, r - .03 + .07 * g); m("cou2", Z, r - .03 + .06 * g); m("cou3", Z, r + .03 * g); m("cou4", Z, r); m("tete", Z, .05 * sin(t * .5) - .10 * g + .10 * o); m("machoire", Z, .22 - .24 * o);
    m("cou1", Y, .05 * sin(t * .27) + .10 * c); m("cou2", Y, .06 * sin(t * .27 - .4) + .13 * c); m("cou3", Y, .06 * sin(t * .27 - .8) + .15 * c); m("cou4", Y, .06 * sin(t * .27 - 1.2) + .15 * c); m("tete", Y, .10 * sin(t * .4) + .12 * c);
    for (let i = 1; i < 5; i++) m("queue" + i, Y, .05 * sin(t * .55 - i * .6) + .09 * g * sin(a * 1.8 - i * .6)); } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, images: im, haut, place, plante, bouquet, troue, percer, roc, alea } = K, [mx, mz, rx, rz] = M.mare;
  const vide = (x, z, r) => Object.entries(M.animaux).every(([n, a]) => { const c = cos(a.cap), s = -sin(a.cap), u = Math.max(-demi[n], Math.min(demi[n], (x - a.p[0]) * c + (z - a.p[2]) * s)); return Math.hypot(x - a.p[0] - u * c, z - a.p[2] - u * s) > r; });
  const sec = (x, z) => Math.hypot((x - mx) / rx, (z - mz) / rz) > 1.2 && Math.hypot(x + 19.5, z - 12.6) > 2.4;
  const cherche = (r, ok = () => true) => { const x = alea(-W * .48, W * .48), z = alea(-D * .47, D * .47); return vide(x, z, r) && sec(x, z) && ok(x, z) ? [x, z] : null; };

  /* Javelinoxylon : grands arbres à feuilles larges, tronc de plus de 70 cm, et des lianes de bois (même méthode que les arbres de neo.js) */
  const P = [], U = [], I = [], feuilles = [];
  const tube = (pts, r0, r1) => { const n = 11, k = P.length / 3; pts.forEach((p, i) => { const s = i / (pts.length - 1), d = pts[Math.min(i + 1, pts.length - 1)].clone().sub(pts[Math.max(0, i - 1)]).normalize(), u = V(d.y, -d.x, .01).normalize(), v = d.clone().cross(u), r = r0 + (r1 - r0) * s;
      for (let j = 0; j <= n; j++) { const a = j / n * 2 * PI, q = r * (1 + .09 * sin(a * 3 + i)); P.push(p.x + (u.x * cos(a) + v.x * sin(a)) * q, p.y + (u.y * cos(a) + v.y * sin(a)) * q, p.z + (u.z * cos(a) + v.z * sin(a)) * q); U.push(j / n * 2, i * .5); } });
    for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < n; j++) { const b = k + i * (n + 1) + j; I.push(b, b + n + 1, b + 1, b + 1, b + n + 1, b + n + 2); } };
  const pousse = (o, d, l, r, niveau) => { const pts = [o.clone()], q = o.clone(), e = d.clone(), n = 6; for (let i = 0; i < n; i++) { q.addScaledVector(e, l / n); pts.push(q.clone()); e.add(V(alea(-.16, .16), alea(-.02, .1), alea(-.16, .16))).normalize(); } tube(pts, r, r * .5);
    if (niveau === 0) { for (const i of [2, 4, 5, 6]) feuilles.push([pts[i], alea(1.5, 2.4)]); return; }
    const m = niveau === 2 ? 5 : 4; for (let i = 0; i < m; i++) { const a = i / m * 2 * PI + alea(1), h = niveau === 2 ? alea(.35, 1.3) : alea(0, 1.1); pousse(pts[n - (i % 3 === 2 ? 1 : 0)], V(cos(a), h, sin(a)).normalize(), l * alea(.55, .8), r * .48, niveau - 1); } };
  for (const [x, z, h] of [[-25, -13.5, 6.4], [-18.6, -16.6, 6.9], [-11.6, -15.2, 5.8], [-24.6, -4.6, 5.6], [20.4, -15.6, 6.6], [25.6, -10.4, 6], [12.8, -17, 5.8], [1, -17.2, 6.2]]) {
    const y = haut(x, z), r = .085 * h; tube([V(x, y - .3, z), V(x + .04, y + .6, z), V(x + .1, y + h * .4, z)], r * 1.35, r * .92); pousse(V(x + .09, y + h * .36, z), V(alea(-.1, .1), 1, .04).normalize(), h * .62, r * .94, 2);
    for (let i = 0; i < 3; i++) { const a = alea(2 * PI), d = alea(1.1, 2.4), H = h * alea(1.05, 1.35), p = []; for (let k = 0; k <= 9; k++) { const s = k / 9; p.push(V(x + cos(a) * d * (1 - .75 * s * s) + .16 * sin(s * 9 + i), y - .1 + H * s, z + sin(a) * d * (1 - .75 * s * s) + .16 * cos(s * 7 + i))); } tube(p, .07, .045); } }
  im["neo/ecorce"].wrapS = im["neo/ecorce"].wrapT = T.RepeatWrapping;
  const bois = troue(new T.MeshStandardMaterial({ map: im["neo/ecorce"], bumpMap: im["neo/ecorce"], bumpScale: 4, roughness: .95, color: 0xcfc0ae }), percer, "roc");
  { const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new T.Float32BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); const m = new T.Mesh(g, bois); m.castShadow = m.receiveShadow = true; scene.add(m); }
  const touffu = bouquet(Array.from({ length: 11 }, (_, i) => ({ o: V(alea(-.22, .22), alea(-.12, .22), alea(-.22, .22)), a: i * 2.4, el: alea(-.7, 1.3), l: alea(.36, .6), w: alea(.36, .58), chute: alea(.2, .9), tour: alea(-1.1, 1.1) }))), vert = plante(0xbcc48c, .004, .85, im["neo/branche"]);
  place(feuilles.length, k => { const [p, s] = feuilles[k]; return [p.x, p.z, s, 1, haut(p.x, p.z) - p.y]; }, touffu, vert);
  /* Jeunes pousses du même arbre au pied du bois, et quelques-unes au bord du lac */
  place(26, () => { const q = cherche(4.4, (x, z) => z < -D * .24 || Math.abs(x) > W * .41); return q && [...q, alea(1.1, 1.9), 1, -.15]; }, touffu, vert);

  /* Troncs couchés, laissés par une crue */
  const c = troue(new T.MeshStandardMaterial({ color: 0x9a8468, roughness: .95 }), percer, "roc");
  for (const [x, z, l, r, cap] of [[-4.2, 15.4, 6.5, .38, .16], [-22.5, 1.2, 4.6, .36, 1.1]]) { const b = new T.Mesh(new T.CylinderGeometry(r * .8, r, l, 24), [bois, c, c]); b.position.set(x, haut(x, z) + r * .7, z); b.rotation.set(0, cap, PI / 2); b.castShadow = b.receiveShadow = true; scene.add(b); }
  place(24, k => { const q = cherche(3); return q && [...q, k < 4 ? alea(.4, .8) : alea(.1, .3), .6, .06]; }, roc.geometry, roc.material);

  /* Un petit lac peu profond */
  const e = K.mare(mx, mz, rx * 1.12, rz * 1.12, 0x5a5d4c); e.position.y += .5; e.material.bumpScale = .35;
}
