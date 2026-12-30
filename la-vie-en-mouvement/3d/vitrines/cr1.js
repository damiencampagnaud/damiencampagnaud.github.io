/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Crétacé inférieur, lacs d'Europe : Iguanodon et le petit Bernissartia au bord d'un marais (Bernissart, Belgique) et Montsechia sous l'eau (Montsec, Espagne). Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as montsechia } from "../especes3d/montsechia.js";
import { fige, trouble } from "./mer_commun.js";

const MARE = [8.6, 6.4, 6.2, 2.9];

export const milieu = {
  large: 31, prof: 21, eau: false, regle: [5, "5 m"], brume: [0x9aa6a6, .012], sol: [0xffffff, 0xbdb9aa],
  cam: { r: 29, az: .02, el: .11, y: 2.95 }, mare: MARE, echelle: ["humain", 1.75, "1,75 m", [6.5, .6]],
  decor: ["cr1/fond", "cr1/sol", "cr1/cycas", "cr1/prele", "tri/araucaria", "rameau", "fronde", "ecorce"], fond: "cr1/fond", terre: "cr1/sol",
  lumiere: { ciel: 0xcfdce4, terre: 0x4c5040, force: 1, contre: 0xfff0d0, contreForce: .8, spot: 0xfff0d8 },
  animaux: { iguanodon: { p: [-.4, 0, -1.4], cap: -.3, copies: [{ p: [-7.4, 0, -3.6], cap: .55, k: .94, ph: 3.1 }, { p: [8.8, 0, -5.9], cap: 3.5, k: .97, ph: 6.4 }] }, montsechia: { p: [6.6, .01, 7.3], cap: .2, plat: .7 },
    bernissartia: { p: [.6, 0, 7.4], cap: .35, plat: 1.2, copies: [{ p: [-1.6, 0, -.9], cap: 2.5, k: .92, ph: 4.2 }] } },
};

export const betes = {
  montsechia: { ...montsechia, taille: .01 },
  bernissartia: { taille: .2, appui: true, vue: [.75, .16, .9], haut: .06, bouge(m, t, a) {      // sculpté 5 fois plus grand. Clic : il lève la tête et claque des mâchoires. Modèle sculpté gueule ouverte de 0,26
    const g = geste(a, 3.8), r = .012 * sin(t * 1.4), k = g * (.35 + .65 * Math.max(0, sin(a * 3.2 - .6)));
    m("torse", Z, r + .05 * g); m("cou1", Z, -r + .10 * g); m("cou2", Z, .02 * sin(t * .6) + .06 * g); m("tete", Z, .03 * sin(t * .6 - .5) + .06 * k); m("machoire", Z, .25 - .5 * k);
    m("cou1", Y, .08 * sin(t * .4) + .10 * g * sin(a * 2.2)); m("cou2", Y, .08 * sin(t * .4 - .4) + .10 * g * sin(a * 2.2 - .4)); m("tete", Y, .08 * sin(t * .4 - .8) + .08 * g * sin(a * 2.2 - .8));
    for (let i = 1; i < 6; i++) m("queue" + i, Y, .07 * sin(t * .7 - i * .6) + .12 * g * sin(a * 3 - i * .6)); } },
  iguanodon: { taille: 1, appui: "arriere", vue: [.66, .08, .96], haut: .1, bouge(m, t, a) {      // clic : il se dresse sur ses pattes arrière et donne des coups d'éperon. Modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 5.4), r = .004 * sin(t * 1.05), b = .55 * g, e = g * sin(a * 3.6);      // b : hauteur du corps dressé ; e : coups d'éperon
    m("bassin", Z, b); m("torse", Z, r + .10 * g);
    m("cou1", Z, .04 * sin(t * .45) - .16 * g); m("cou2", Z, .04 * sin(t * .45 - .6) - .16 * g); m("tete", Z, .04 * sin(t * .45 - 1) - .22 * g);
    m("cou1", Y, .07 * sin(t * .31)); m("cou2", Y, .1 * sin(t * .31 - .4)); m("tete", Y, .13 * sin(t * .31 - .8)); m("machoire", Z, .3 - .03 * Math.max(0, sin(t * 3.1)) * (sin(t * .5) > 0 ? 1 : 0) - .1 * g);      // il mâche par moments
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .05 * sin(t * .7 - i * .6)); m("queue" + i, Z, -b * [.62, .28, .1, .04][i - 1]); }
    for (const [k, s] of [["_G", 1], ["_D", -1]]) { const u = s * e; m("epaule" + k, Z, -r - .10 * g + .28 * u); m("avantbras" + k, Z, .55 * g + .22 * u); m("main" + k, Z, -.35 * g + .15 * u); } } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, haut, place, plante, bouquet, touffe, piece, troue, percer, alea, libre, bord, br, toile, garde, spot } = K, R = (a, b) => alea(a, b);
  const mare = (x, z, k = 1.15) => Math.hypot((x - MARE[0]) / MARE[2], (z - MARE[1]) / MARE[3]) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !mare(...q) && Math.hypot(q[0] - 6.5, q[1] - .6) > 1.6 ? q : null; };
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
  { const e = K.mare(MARE[0], MARE[1], MARE[2] * 1.3, MARE[3] * 1.3); e.position.y += .22; e.material.bumpScale = .35; e.material.opacity = .72; troue(e.material, percer, "mare");
    /* Sous la surface : une eau verte et trouble autour de Montsechia, et d'autres rameaux */
    const y = e.position.y, f = haut(6.6, 7.3), v = new T.Mesh(new T.CylinderGeometry(1.3, 1.3, y - f + .3, 40, 1, true), new T.MeshBasicMaterial({ color: 0x2c4636, side: T.BackSide, fog: false })); v.position.set(6.6, (y + f - .32) / 2, 7.3); scene.add(v);
    const P = []; place(14, () => { const a = R(0, 6.3), d = R(.3, 1.2), q = [6.6 + cos(a) * d, 7.3 + sin(a) * d]; if (q[1] > 7.35 && d < 1 || P.some(p => Math.hypot(p[0] - q[0], p[1] - q[1]) < .26)) return null; P.push(q); return [...q, R(.007, .0125)]; }, ...fige(K, "montsechia"));      // le modèle est en centimètres
    const w = new T.Mesh(new T.PlaneGeometry(2.6, 2.6), new T.MeshBasicMaterial({ color: 0x48664c, fog: false })); w.rotation.x = PI / 2; w.position.set(6.6, y - .012, 7.3); scene.add(w);      // la surface vue d'en dessous
    trouble(K, 6.6, 7.3, f - .1, y - .015, [.45, .7, .95], 0x3c5c44);
    const g = new T.PlaneGeometry(2.6, 2.6, 30, 30); g.rotateX(-PI / 2); { const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i) + 6.6, z = p.getZ(i) + 7.3; p.setXYZ(i, x, haut(x, z) + .012 * (br(x * 9, z * 9) + 1) - .1 * (Math.hypot(x - 6.6, z - 7.3) > 1.25), z); } g.computeVertexNormals(); }
    const b = new T.Mesh(g, new T.MeshStandardMaterial({ color: 0x4d5238, roughness: 1 })); b.receiveShadow = true; scene.add(b); }      // la vase
  spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(6px)"; for (let i = 0; i < 170; i++) { x.fillStyle = `rgba(44,52,48,${R(.1, .32)})`; x.beginPath(); x.ellipse(R(0, w), R(0, w), R(8, 34), R(4, 15), R(0, 6), 0, 7); x.fill(); } }));      // lumière tachetée
}
