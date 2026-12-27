/* Sterkfontein, couche de Little Foot (Afrique du Sud) : aucune plante n'est attestée dans cette couche, donc un sol nu de dolomie, près de l'ouverture d'un puits. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as littlefoot } from "../especes3d/littlefoot.js";
import { cherche as chercher } from "./hom_commun.js";

const PUITS = [.02, .72, .72, .46], BLOC = [1.38, -.32], CAP = PI + .3, H = .4;      // puits [x, z, rayons] ; bloc où se tient le singe, sa direction, sa hauteur

export const milieu = {
  large: 6.6, prof: 4.5, eau: false, regle: [1, "1 m"], brume: [0xb9a99a, .03], sol: [0xe9e2dc, 0xc4b8b0],
  cam: { r: 6.5, az: .02, el: .17, y: .72 }, echelle: ["humain", 1.75, "1,75 m", [-2.55, .2]],
  decor: ["sterkfontein/fond", "sterkfontein/sol", "sterkfontein/dolomie"], fond: "sterkfontein/fond", terre: "sterkfontein/sol", trame: [5.6, 3.8],
  lumiere: { ciel: 0xd3dce4, terre: 0x7a5a44, force: 1.25, contre: 0xffd9a8, contreForce: 1.7, spot: 0xfff0d8 },
  animaux: { littlefoot: { p: [-1.35, 0, .5], cap: -.32 }, parapapio: { p: [BLOC[0], H, BLOC[1]], cap: CAP } },
};

export const betes = {
  littlefoot,
  parapapio: { taille: 1, vue: [.75, .17, .95], bouge(m, t, a) {      // clic : il se penche vers le puits, regarde de côté et d'autre, puis se redresse
    const g = geste(a, 4.2), r = 1 - g;
    m("torse", Z, .01 * sin(t * 1.4)); m("cou", Z, -.5 * g); m("cou", Y, .13 * sin(t * .4) * r); m("tete", Z, .05 * sin(t * .6) * r - .3 * g); m("tete", Y, .22 * sin(t * .4 - .4) * r + .3 * g * sin(a * 2.2)); m("tete", X, .05 * sin(t * .33) * r);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .07 * sin(t * .8 - i * .6) + .12 * g * sin(a * 2.6 - i * .6)); m("queue" + i, Z, .03 * sin(t * .6 - i * .5)); } } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, roc, alea, relief, troue, percer } = K, [px, pz, rx, rz] = PUITS, trouve = chercher(K, { littlefoot: .12, parapapio: .5 });
  const tour = (x, z) => Math.hypot((x - px) / rx, (z - pz) / rz), pierre = im["sterkfontein/dolomie"]; pierre.wrapS = pierre.wrapT = T.RepeatWrapping;
  { const f = im[milieu.fond]; f.wrapS = T.RepeatWrapping; f.needsUpdate = true; }      // l'image se raccorde à elle-même : le fond se répète sans effet de miroir
  const nue = () => new T.MeshStandardMaterial({ map: pierre, bumpMap: pierre, bumpScale: 3, roughness: .95, vertexColors: true, side: T.DoubleSide }), roche = troue(nue(), percer, "roc");
  const pose = (g, mat = roche) => { g.computeVertexNormals(); const m = new T.Mesh(g, mat); m.castShadow = m.receiveShadow = true; scene.add(m); };

  /* Le puits : le sol s'y enfonce dans le noir, un bord de dolomie en cache la découpe */
  const onde = (x, z) => { const a = Math.atan2((z - pz) / rz, (x - px) / rx); return .5 * (relief(cos(a) * 2 + 7, sin(a) * 2 + 3) - .5); };
  scene.traverse(o => { if (!o.isMesh || o.geometry.type !== "PlaneGeometry" || o.geometry.attributes.position.count < 9999) return; const p = o.geometry.attributes.position, c = o.geometry.attributes.color;
    for (let i = 0; i < p.count; i++) if (tour(p.getX(i), p.getZ(i)) < 1.22 + onde(p.getX(i), p.getZ(i))) { p.setY(i, -.54); c.setXYZ(i, .01, .01, .01); } o.geometry.computeVertexNormals(); });
  { const P = [], U = [], C = [], I = [], n = 72, L = [[1.68, -.04, 1, 0], [1.52, .02, 1, .12], [1.3, .05, 1, .24], [1.1, .03, .95, .35], [1.02, -.05, .6, .44], [.98, -.16, .3, .55], [1.01, -.3, .12, .7], [1.1, -.55, .02, .95]];
    for (let j = 0; j <= n; j++) { const a = j / n * 2 * PI, c = cos(a), s = sin(a); L.forEach(([k, y, l, v], i) => { const q = k + onde(px + c * rx, pz + s * rz) + (i > 3 ? .1 : .05) * (relief(a * 6, i * 3) - .5) * (j % n ? 1 : 0), x = px + c * q * rx, z = pz + s * q * rz; P.push(x, haut(x, z) + y + (i && i < 4 ? .07 * (relief(x * 4 + 2, z * 4) - .45) : 0), z); U.push(a / PI * 1.5, v); C.push(l, l, l); }); }
    for (let j = 0; j < n; j++) for (let i = 0; i < L.length - 1; i++) { const b = j * L.length + i, d = b + L.length; I.push(b, d, b + 1, b + 1, d, d + 1); }
    const g = new T.BufferGeometry(); for (const [k, A, e] of [["position", P, 3], ["uv", U, 2], ["color", C, 3]]) g.setAttribute(k, new T.Float32BufferAttribute(A, e)); g.setIndex(I); pose(g); }

  /* Un bloc de dolomie en bancs : dessus presque plat, côtés rongés en lits horizontaux */
  const bloc = (x, z, l, h, d, cap, mat) => { const g = new T.BoxGeometry(l, h, d, 36, 18, 26), p = g.attributes.position, u = g.attributes.uv, N = g.attributes.normal, C = [], y0 = haut(x, z), c = cos(cap), s = -sin(cap);
    for (let i = 0; i < p.count; i++) { const a = p.getX(i), y = p.getY(i), b = p.getZ(i), A = a / l * 2, B = b / d * 2, bord = Math.max(Math.abs(A), Math.abs(B)), e = x * 3 + z * 5;
      const n = Math.floor((y / h + .5) * 2.99 + .3 * relief(a * 2 + e, b * 2)), lit = relief(e + n * 3.7, n * 5.3), joint = Math.abs(((y / h + .5) * 2.99 + .3 * relief(a * 2 + e, b * 2)) % 1 - .02) < .12 ? .05 : 0;
      const ronge = 1 - .1 * Math.pow(Math.min(Math.abs(A), Math.abs(B)), 3) - .22 * (lit - .3) - joint - .34 * (relief(A * 2.6 + e + n, B * 2.6 + 4) - .4) + .06 * (.5 - y / h), a2 = a * ronge, b2 = b * ronge;
      const y2 = y - (y > 0 ? 1 : 0) * (y / h * 2) * h * .1 * Math.pow(bord, 9) + (y > h * .49 ? .06 * bord * (relief(a * 5 + e, b * 5) - .5) : 0), X0 = x + a2 * c - b2 * s, Z0 = z + a2 * s + b2 * c;
      p.setXYZ(i, X0, y0 + h / 2 + y2, Z0); const m = N.getY(i) > .5; u.setXY(i, (m || Math.abs(N.getZ(i)) > .5 ? a : b) * .8 + e, (m ? b : y) * .8 + e); const v = (.72 + .28 * (y / h + .5)) * (.8 + .4 * lit); C.push(v, v, v); }
    g.setAttribute("color", new T.Float32BufferAttribute(C, 3)); pose(g, mat); };
  bloc(BLOC[0], BLOC[1], 1.5, H, .95, CAP, nue());      // celui du singe ne s'efface jamais sous ses pieds
  for (const b of [[-3, .1, .75, .42, .5, 1.5], [3, -.2, .8, .4, .5, 1.45], [2.55, -.95, 1.2, .62, .9, .5], [1.75, -1.55, 1.7, .5, .8, -.15], [.35, -1.75, 1.5, .3, .7, .1], [-1.1, -1.65, 1.6, .42, .8, -.1], [-2.35, -1.3, 1.5, .72, 1, .25], [-2.85, -.6, .85, .36, .6, .9], [2.75, .75, .7, .26, .55, -.4], [-2.55, 1.55, .75, .2, .5, .3], [2.2, 1.55, .6, .15, .45, .7]]) bloc(...b);
  /* Pierres et cailloux tombés des blocs */
  roc.material.color.set(0xc9c6c2); const sec = (x, z) => tour(x, z) > 1.75;
  place(16, () => { const q = trouve(.45, sec); return q && [...q, alea(.06, .13), .7, .02]; }, roc.geometry, roc.material);
  place(90, () => { const q = trouve(.3, sec); return q && [...q, alea(.012, .045), .7, .006]; }, roc.geometry, roc.material);
}
