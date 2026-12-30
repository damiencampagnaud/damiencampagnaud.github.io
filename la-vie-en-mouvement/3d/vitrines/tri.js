/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Trias supérieur, les premiers dinosaures. Unité : le mètre.
   À droite, Trossingen (Allemagne) : une plaine de boue, semi-aride, aux pluies saisonnières ; aucune plante n'est documentée dans la carrière, le sol reste nu.
   À gauche, Ischigualasto (Argentine) : Eoraptor au bord de l'eau, parmi les Dicroidium, les fougères et les prêles. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as plateosaurus } from "../especes3d/plateosaurus.js";

const MARE = [-4.3, 3.3, 3.2, 1.15];

export const milieu = {
  large: 18, prof: 11.8, eau: false, regle: [2, "2 m"], brume: [0xb09a90, .014], sol: [0xffffff, 0xcbbab4],
  cam: { r: 17.6, az: .02, el: .12, y: 1.9 }, mare: MARE, echelle: ["humain", 1.75, "1,75 m", [6.4, -1.4]],
  decor: ["trossingen/fond", "trossingen/sol", "tri/dicroidium", "tri/araucaria", "cr1/prele", "fronde", "ecorce"], fond: "trossingen/fond", terre: "trossingen/sol", trame: [6, 4],
  lumiere: { ciel: 0xd2d6de, terre: 0x6a4a46, force: 1, contre: 0xffc890, contreForce: 1.5, spot: 0xffeccf },
  animaux: { plateosaurus: { p: [.4, 0, -1.5], cap: .16 }, proganochelys: { p: [3.4, 0, 3.1], cap: PI + .45 }, eoraptor: { p: [-3.5, 0, 1.2], cap: -.3, plat: 1.1 } },
};

/* Petit bruit par paliers : la tête reste immobile, puis change de direction d'un coup, comme chez un oiseau */
const hasard = n => { const s = sin(n * 91.7) * 4373.3; return (s - Math.floor(s)) * 2 - 1; };
const regard = (t, d, n) => { const k = Math.floor(t / d), u = Math.min(1, (t / d - k) * 7), e = u * u * (3 - 2 * u); return hasard(k - 1 + n) * (1 - e) + hasard(k + n) * e; };

export const betes = {
  plateosaurus,
  eoraptor: { taille: 1, appui: "arriere", vue: [.62, .1, .92], bouge(m, t, a) {      // clic : il se penche et happe des proies au sol. Modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 5.2), p = 1 - g, k = sin(a * 4.5), v = g * Math.max(0, k), o = g * Math.max(0, .25 - .75 * k), r = .012 * sin(t * 1.9);      // g : tout le geste, v : coups de tête, o : gueule ouverte
    m("bassin", Z, -.16 * g); m("torse", Z, r - .12 * g - .05 * v);
    m("machoire", Z, .306 - .27 * o);
    m("cou1", Z, -.34 * g - .16 * v - r); m("cou2", Z, -.16 * g - .12 * v); m("tete", Z, .2 * g + .14 * v + .08 * regard(t, 2.3, 40) * p);
    m("cou1", Y, .16 * regard(t, 1.7, 3) * p + .1 * g * sin(a * 1.9)); m("tete", Y, .4 * regard(t, 1.7, 3) * p); m("tete", X, .14 * regard(t, 2.9, 17) * p);
    for (let i = 1; i < 6; i++) { m("queue" + i, Y, .05 * sin(t * .9 - i * .7) + .06 * g * sin(a * 3 - i * .5)); m("queue" + i, Z, .03 * g); }
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, Z, .06 * sin(t * 1.3 + s) - .25 * g); m("avantbras" + c, Z, .06 * sin(t * 1.3 + s + 1) + .25 * g); m("main" + c, Z, .08 * sin(t * 1.3 + s + 2)); } } },
  proganochelys: { taille: 1, appui: true, vue: [.75, .24, .95], bouge(m, t, a) {      // au clic : elle tend le cou, ouvre le bec et balance sa massue ; modèle sculpté bec ouvert de 0,3
    const g = geste(a, 4.2), r = .012 * sin(t * 1.1);
    m("tronc", Z, r * .5 + .035 * g); m("tronc", X, .02 * g * sin(a * 4.2)); m("cou", Z, .04 * sin(t * .5) + .16 * g); m("cou", Y, .14 * sin(t * .37) * (1 - g) + .2 * g * sin(a * 1.7)); m("tete", Y, .16 * sin(t * .37 - .6) * (1 - g) + .14 * g * sin(a * 1.7 - .5)); m("tete", Z, .04 * sin(t * .7) - .08 * g);
    m("machoire", Z, .3 - .26 * g * Math.max(0, .2 + .8 * sin(a * 2.4 - .6)));
    for (let i = 1; i < 4; i++) { m("queue" + i, Y, .05 * sin(t * .6 - i * .5) + (.14 + .07 * i) * g * sin(a * 4.2 - i * .55)); m("queue" + i, Z, -.02 * g); } } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, plante, bouquet, touffe, piece, troue, percer, alea, libre, bord, relief } = K, roc = piece("rocher"); roc.material.color.set(0xc9b2ac);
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

  /* Le coin d'Argentine */
  const R = alea, coin = (x, z) => x < -2.2 - .35 * z + 1.2 * relief(z * .7, 4) && !eau(x, z), pres = (d, a) => () => { const q = bord(1, a)(); return q && coin(...q) && Math.hypot(q[0] + 3.5, (q[1] - 1.2) * (q[1] > 1.2 ? .5 : 1)) > d && Math.hypot(q[0] - .4, q[1] + 1.5) > 2.6 ? q : null; };
  /* Dicroidium : fougère à graines, fronde fourchue */
  const di = bouquet(Array.from({ length: 38 }, () => { const a = R(0, 2 * PI), r = R(0, .2); return { o: V(cos(a) * r, R(0, .55), sin(a) * r), a, el: R(.3, 1.4), l: R(.4, .62), w: R(.24, .34), chute: R(.3, .9), tour: R(-.5, .5) }; }));
  place(26, () => { const q = pres(1.5, .1)(); return q && [q[0], q[1], R(.6, 1.25)]; }, di, plante(0xb2c690, .03, .8, im["tri/dicroidium"]));
  const fr = touffe(10, 1, .3, [.6, 1.15], 1.4), mf = plante(0xc9c795, .05, .7, im.fronde);
  place(70, () => { const q = pres(1)(); return q && [q[0], q[1], R(.18, .5)]; }, fr, mf);
  /* Prêles, serrées au bord de l'eau, du côté d'Eoraptor */
  const pr = bouquet(Array.from({ length: 7 }, () => { const x = R(-.35, .35), z = R(-.35, .35), l = R(.55, 1); return { o: V(x, 0, z), a: R(0, 6.3), el: R(1.42, 1.56), l, w: l * .3, chute: .05 }; }));
  place(60, () => { const a = R(2.1, 4.4), d = R(.95, 1.35), x = MARE[0] + cos(a) * MARE[2] * d, z = MARE[1] + sin(a) * MARE[3] * d; return x > -W * .47 && z < D * .46 && Math.hypot(x + 3.5, z - 1.2) > 1 ? [x, z, R(.4, .95)] : null; }, pr, plante(0xd8dcae, .03, .6, im["cr1/prele"]));
  /* Conifères : fût droit, étages de branches */
  const TR = [[-7.9, -2.1, 1.5], [-5.9, -3.2, 1.9], [-8.2, .3, 1.2], [-4.4, -4.4, 1.6]], tronc = new T.CylinderGeometry(.075, .13, 5, 24, 30, true); { const p = tronc.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i) + 2.5, z = p.getZ(i), k = 1 + .8 * Math.exp(-y * 7) * (.6 + .4 * sin(Math.atan2(z, x) * 5)) + .03 * sin(y * 9 + x * 40); p.setXYZ(i, x * k, y - .04, z * k); } tronc.computeVertexNormals(); }
  im.ecorce.wrapS = im.ecorce.wrapT = T.RepeatWrapping; im.ecorce.repeat.set(1, 7); const me = troue(new T.MeshStandardMaterial({ map: im.ecorce, bumpMap: im.ecorce, bumpScale: 3, roughness: .95, color: 0xd8c8b8 }), percer, "roc");
  const mt = new T.InstancedMesh(tronc, me, TR.length), et = bouquet(Array.from({ length: 42 }, (_, i) => { const a = i % 6 * PI / 3, s = Math.floor(i / 6) / 6, d = .1 + .62 * s; return { o: V(cos(a) * d, .1 * s - .2 * s * s, sin(a) * d), a: a + (s === 1 ? 0 : (i % 12 < 6 === !!(Math.floor(i / 6) % 2) ? 1 : -1) * R(.4, .95)), el: R(-.1, .35), l: R(.26, .42) * (1.15 - .4 * s), w: R(.13, .19), chute: R(.2, .6), tour: R(-.5, .5) }; }));
  const N = 9, ram = new T.InstancedMesh(et, plante(0xc9d4a8, .02, .75, im["tri/araucaria"]), TR.length * N), o = new T.Object3D();
  TR.forEach(([x, z, e], i) => { o.position.set(x, haut(x, z), z); o.rotation.set(0, i, 0); o.scale.setScalar(e); o.updateMatrix(); mt.setMatrixAt(i, o.matrix);
    for (let j = 0; j < N; j++) { o.position.set(x, haut(x, z) + e * (1.6 + j * .4 + R(-.05, .05)), z); o.rotation.set(0, j * 1.3 + i, 0); o.scale.setScalar(e * (1.2 - j * .08)); o.updateMatrix(); ram.setMatrixAt(i * N + j, o.matrix); ram.setColorAt(i * N + j, new T.Color().setHSL(0, 0, R(.65, 1))); } });
  for (const k of [mt, ram]) { k.castShadow = k.receiveShadow = true; k.frustumCulled = false; scene.add(k); }
}
