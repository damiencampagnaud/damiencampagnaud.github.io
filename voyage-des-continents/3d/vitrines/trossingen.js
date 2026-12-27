/* Trias supérieur, Trossingen (Allemagne) : une plaine de boue, semi-aride, avec des pluies saisonnières. Unité : le mètre.
   Aucune plante n'est documentée dans la carrière : le sol reste nu. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as plateosaurus } from "../especes3d/plateosaurus.js";

const MARE = [-4.3, 3.3, 3.2, 1.15];

export const milieu = {
  large: 18, prof: 11.8, eau: false, regle: [2, "2 m"], brume: [0xb09a90, .014], sol: [0xffffff, 0xcbbab4],
  cam: { r: 17.6, az: .02, el: .12, y: 1.9 }, mare: MARE, echelle: ["humain", 1.75, "1,75 m", [-6.2, -.6]],
  decor: ["trossingen/fond", "trossingen/sol"], fond: "trossingen/fond", terre: "trossingen/sol", trame: [6, 4],
  lumiere: { ciel: 0xd2d6de, terre: 0x6a4a46, force: 1, contre: 0xffc890, contreForce: 1.5, spot: 0xffeccf },
  animaux: { plateosaurus: { p: [.4, 0, -1.5], cap: .16 }, proganochelys: { p: [3.4, 0, 3.1], cap: PI + .45 } },
};

export const betes = {
  plateosaurus,
  proganochelys: { taille: 1, appui: true, vue: [.75, .24, .95], bouge(m, t, a) {      // au clic : elle tend le cou, ouvre le bec et balance sa massue ; modèle sculpté bec ouvert de 0,3
    const g = geste(a, 4.2), r = .012 * sin(t * 1.1);
    m("tronc", Z, r * .5 + .035 * g); m("tronc", X, .02 * g * sin(a * 4.2)); m("cou", Z, .04 * sin(t * .5) + .16 * g); m("cou", Y, .14 * sin(t * .37) * (1 - g) + .2 * g * sin(a * 1.7)); m("tete", Y, .16 * sin(t * .37 - .6) * (1 - g) + .14 * g * sin(a * 1.7 - .5)); m("tete", Z, .04 * sin(t * .7) - .08 * g);
    m("machoire", Z, .3 - .26 * g * Math.max(0, .2 + .8 * sin(a * 2.4 - .6)));
    for (let i = 1; i < 4; i++) { m("queue" + i, Y, .05 * sin(t * .6 - i * .5) + (.14 + .07 * i) * g * sin(a * 4.2 - i * .55)); m("queue" + i, Z, -.02 * g); } } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, piece, troue, percer, alea, libre, bord, relief } = K, roc = piece("rocher"); roc.material.color.set(0xc9b2ac);
  const eau = (x, z, k = 1.15) => Math.hypot((x - MARE[0]) / MARE[2], (z - MARE[1]) / MARE[3]) < k, sec = r => () => { const q = bord(r)(); return q && !eau(...q) ? q : null; };
  /* Nodules de calcaire et mottes de boue sèche */
  const pale = troue(roc.material.clone(), percer, "roc"); pale.color.set(0xf0e6da);
  place(150, () => { const q = sec(1)(); return q && [q[0], q[1], alea(.03, .1), .8, .01]; }, roc.geometry, pale);
  place(60, k => { const q = sec(1.6)(); return q && [q[0], q[1], k < 6 ? alea(.2, .34) : alea(.05, .16), .55, .03]; }, roc.geometry, roc.material);
  /* Berges rongées par les crues : gradins de couches violettes et brunes */
  const g = new T.SphereGeometry(1, 120, 40, 0, 2 * PI, 0, PI / 2), p = g.attributes.position, uv = g.attributes.uv, C = [], A = new T.Color(0x8a6a68), B = new T.Color(0xb08c78), c = new T.Color();
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), a = Math.atan2(z, x), n = 7, h = Math.min(.999, y), e = Math.floor(h * n) / n, f = h * n % 1, k = .82 + .3 * relief(cos(a) * 2 + 7, sin(a) * 2 + 3);
    p.setXYZ(i, x * k, (e + Math.pow(f, 5) / n) * .62, z * k); uv.setXY(i, x * 1.6, z * 1.1 + y * .6); c.copy(A).lerp(B, Math.floor(h * n) % 2 ? .85 : .15); C.push(c.r * 4.6, c.g * 4.6, c.b * 4.6); }
  g.setAttribute("color", new T.Float32BufferAttribute(C, 3)); g.computeVertexNormals();
  const mb = troue(new T.MeshStandardMaterial({ map: im["trossingen/sol"], bumpMap: im["trossingen/sol"], bumpScale: 3, vertexColors: true, roughness: .95 }), percer, "roc");
  for (const [x, z, sx, sy, sz, r] of [[-6.6, -4.6, 2.2, .85, 1, .2], [6.8, -4.5, 2, 1.1, 1.1, -.25], [3.6, -5.2, 2.1, .5, .6, .1]]) { const b = new T.Mesh(g, mb); b.position.set(x, haut(x, z) - .12, z); b.rotation.y = r; b.scale.set(sx, sy, sz); b.castShadow = b.receiveShadow = true; scene.add(b); }
  /* Flaques laissées par la crue */
  const e = K.mare(MARE[0], MARE[1], MARE[2] * 1.2, MARE[3] * 1.2, 0x4a3a36); e.position.y += .03; e.material.bumpScale = .15;
}
