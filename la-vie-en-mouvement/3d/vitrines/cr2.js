/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Toute fin du Crétacé, Amérique du Nord : Hell Creek (Montana), avec Quetzalcoatlus et Alamosaurus, venus de Big Bend (Texas). Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as quetzalcoatlus } from "../especes3d/quetzalcoatlus.js";
import { corps } from "./bois_commun.js";

export const milieu = {
  large: 48, prof: 33, regle: [10, "10 m"], brume: [0x7f8a83, .0065], sol: [0xffffff, 0xb9b2a4], cam: { r: 41, az: .02, el: .12, y: 4.4 }, mare: [14.5, 11.6, 8.5, 3], echelle: ["humain", 1.75, "1,75 m", [-7.4, 12.4]],
  decor: ["fond-cretace", "sol", "ecorce", "fronde", "feuilles", "palme", "rameau"], fond: "fond-cretace", terre: "sol", trame: [10.5, 7.2],
  lumiere: { ciel: 0xd6e2e6, terre: 0x6b5f44, force: 1.9, contre: 0xffd29a, contreForce: 1.45, spot: 0xfff0d4 },
  animaux: { trex: { p: [-9.5, 0, 4.4], cap: -.3, plat: 4 }, triceratops: { p: [4.2, 0, 5.2], cap: 3.5, plat: 4 }, ankylosaurus: { p: [-.6, 0, 10.4], cap: .2, plat: 3 },
    quetzalcoatlus: { p: [14.2, 0, 4.4], cap: PI + .35, plat: 3 }, alamosaurus: { p: [2.5, 0, -6.4], cap: .1, plat: 6 } },
};
const demi = { trex: 5.5, triceratops: 3.5, ankylosaurus: 3, quetzalcoatlus: 2.5, alamosaurus: 11.5 };   // demi-longueurs, pour garder les corps dégagés

export const betes = {
  quetzalcoatlus,
  trex: { taille: 1, appui: "arriere", vue: [.72, .08, .98], haut: .05, bouge(m, t, a) {      // au clic : il ouvre grand la gueule ; modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 3.4), r = .012 * sin(t * 1.1), k = .016 * g * sin(a * 32);
    m("bassin", Z, .05 * g); m("torse", Z, r + .04 * g); m("cou1", Z, -r + .08 * g); m("cou2", Z, .02 * sin(t * .55) + .07 * g); m("cou1", Y, .07 * sin(t * .37) * (1 - g)); m("cou2", Y, .08 * sin(t * .37 - .3) * (1 - g));
    m("tete", Y, .15 * sin(t * .37 - .6) * (1 - g)); m("tete", Z, .04 * sin(t * .55) + .08 * g + k); m("machoire", Z, .305 - .52 * g + k);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .055 * sin(t * .75 - i * .6) + .08 * g * sin(a * 2.8 - i * .6)); m("queue" + i, Z, -.012 * g); }
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, Z, .05 * sin(t * 1.3 + s) + .12 * g); m("avantbras" + c, Z, .04 * sin(t * 1.3 - .5 + s) + .1 * g); } } },
  triceratops: { taille: 1, appui: true, vue: [.72, .12, 1.0], bouge(m, t, a) {      // au clic : il baisse la tête et donne deux coups de cornes ; modèle sculpté bec ouvert de 0,16
    const g = geste(a, 3.8), k = g * Math.max(0, sin(a * 2.9));
    m("torse", Z, .006 * sin(t * 1.1) - .03 * g); m("cou1", Z, .02 * sin(t * .5) - .16 * g + .10 * k); m("cou2", Z, .02 * sin(t * .5 - .4) - .14 * g + .14 * k); m("tete", Z, .03 * sin(t * .5 - .8) - .12 * g + .24 * k);
    m("cou1", Y, .04 * sin(t * .4)); m("cou2", Y, .05 * sin(t * .4 - .3)); m("tete", Y, .07 * sin(t * .4 - .6) + .12 * g * sin(a * 1.45)); m("machoire", Z, .16 - .06 * (1 - g) * Math.max(0, sin(t * 2.4)) * Math.max(0, sin(t * .21)));      // il mâche par moments
    for (let i = 1; i < 4; i++) m("queue" + i, Y, .07 * sin(t * .7 - i * .6) + .08 * g * sin(a * 3 - i * .5)); } },
  ankylosaurus: { taille: 1, appui: true, vue: [.82, .16, 1.0], bouge(m, t, a) {      // au clic : il balance sa massue ; le bout de la queue reste raide, comme un manche ; modèle sculpté bec ouvert de 0,16
    const g = geste(a, 3.8), k = sin(a * 3.6);
    m("torse", Z, .006 * sin(t * 1.1)); m("cou1", Z, .02 * sin(t * .5) - .03); m("cou2", Z, .02 * sin(t * .5 - .4)); m("tete", Z, .03 * sin(t * .5 - .8)); m("cou1", Y, .05 * sin(t * .4) * (1 - g)); m("cou2", Y, .06 * sin(t * .4 - .3) * (1 - g)); m("tete", Y, .08 * sin(t * .4 - .6) * (1 - g));
    m("machoire", Z, .18 - .07 * (1 - g) * Math.max(0, sin(t * 2.4)) * Math.max(0, sin(t * .21)));      // il mâche par moments
    m("queue1", Y, .07 * sin(t * .7) + .30 * g * k); m("queue2", Y, .08 * sin(t * .7 - .5) + .34 * g * sin(a * 3.6 - .4)); m("manche", Y, .04 * sin(t * .7 - .8) + .12 * g * sin(a * 3.6 - .7)); } },
  alamosaurus: { taille: 1, appui: true, vue: [.76, .06, .86], bouge(m, t, a) {      // clic : il lève son long cou, regarde de côté et appelle, gueule ouverte ; la queue balance. Modèle sculpté gueule ouverte de 0,22
    const g = geste(a, 5.4), r = .015 * sin(t * .35), c = g * sin(a * 1.15), o = g * Math.max(0, sin(a * 1.9 - 1.6));
    m("torse", Z, .006 * sin(t * .8) + .02 * g); m("cou1", Z, r - .03 + .07 * g); m("cou2", Z, r - .03 + .06 * g); m("cou3", Z, r + .03 * g); m("cou4", Z, r); m("tete", Z, .05 * sin(t * .5) - .10 * g + .10 * o); m("machoire", Z, .22 - .24 * o);
    m("cou1", Y, .05 * sin(t * .27) + .10 * c); m("cou2", Y, .06 * sin(t * .27 - .4) + .13 * c); m("cou3", Y, .06 * sin(t * .27 - .8) + .15 * c); m("cou4", Y, .06 * sin(t * .27 - 1.2) + .15 * c); m("tete", Y, .10 * sin(t * .4) + .12 * c);
    for (let i = 1; i < 5; i++) m("queue" + i, Y, .05 * sin(t * .55 - i * .6) + .09 * g * sin(a * 1.8 - i * .6)); } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, images: im, haut, place, plante, bouquet, touffe, roc, troue, percer, alea, br, toile, garde, spot } = K, vide = corps(M, demi);
  const libre = (x, z, r) => K.libre(x, z, r) && vide(x, z, r * .75), bord = (r, avant = .47) => () => { const x = alea(-W * .47, W * .47), z = alea(-D * .46, D * avant); return libre(x, z, r) && Math.hypot(x + 7.4, z - 12.4) > 2 ? [x, z] : null; };
  place(40, k => { const q = bord(3.6)(); return q && [q[0], q[1], k < 5 ? alea(.7, 1.3) : alea(.12, .4), .75, .05]; }, roc.geometry, roc.material);
  const eau = (x, z, k = 1.15) => Math.hypot((x - M.mare[0]) / M.mare[2], (z - M.mare[1]) / M.mare[3]) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !eau(...q) ? q : null; };
  const fr = touffe(11, 1, .3, [.7, 1.15], 1.5), fr2 = touffe(8, 1, .32, [.5, 1.2], 1.3), mf = plante(0xbac79a, .05, .7, im.fronde);
  place(210, () => { const q = sec(3)(); return q && [q[0], q[1], alea(.6, 1.35)]; }, fr, mf); place(170, () => { const q = sec(3.4, .3)(); return q && [q[0], q[1], alea(.9, 2)]; }, fr2, plante(0xa9bd8c, .05, .7, im.fronde));
  place(80, k => { const a = alea(2 * PI), d = alea(1.02, 1.3), x = M.mare[0] + cos(a) * M.mare[2] * d, z = M.mare[1] + sin(a) * M.mare[3] * d; return libre(x, z, 2.2) && z < D * .47 ? [x, z, alea(.3, .6)] : null; }, fr2, mf);
  const bu = bouquet(Array.from({ length: 26 }, () => { const a = alea(2 * PI), r = alea(.35); return { o: V(cos(a) * r, alea(.35), sin(a) * r), a, el: alea(.25, 1.35), l: alea(.65, 1.05), w: alea(.65, .95), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
  place(52, () => { const q = sec(3.8, .02)(); return q && [q[0], q[1], alea(1, 1.9)]; }, bu, plante(0x9ca688, .03, .5, im.feuilles)); place(16, () => { const q = sec(4.4, .46)(); return q && Math.abs(q[0]) > W * .3 ? [q[0], q[1], alea(.7, 1.1)] : null; }, bu, plante(0x9ca688, .03, .5, im.feuilles));
  const pa = bouquet(Array.from({ length: 13 }, (_, i) => ({ o: V(0, .15, 0), a: i * 2.4 + alea(-.2, .2), el: alea(.35, 1.35), l: alea(1.4, 1.9), w: alea(1.2, 1.6), chute: alea(.5, 1.1), tour: alea(-.3, .3) })));
  place(20, k => { const x = (k % 2 ? 1 : -1) * alea(W * .16, W * .46), z = alea(-D * .42, -D * .02); return libre(x, z, 4.2) && !eau(x, z) ? [x, z, alea(.8, 1.35)] : null; }, pa, plante(0x8d9a72, .02, .6, im.palme));
  /* Conifères : troncs à contreforts, vraie écorce, rameaux qui retombent */
  const tronc = new T.CylinderGeometry(.34, .5, 22, 40, 60, true), forme = (y, a) => 1 + .05 * sin(a * 11 + sin(y * .5)) + (.55 + .75 * Math.max(0, sin(a * 5 + 1))) * Math.exp(-y * .95) * 1.25 + .05 * br(a * 4 + 20, y * 1.4);
  { const p = tronc.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i) + 11, z = p.getZ(i), k = forme(y, Math.atan2(z, x)); p.setXYZ(i, x * k, y - .15, z * k); } tronc.computeVertexNormals(); }
  im.ecorce.wrapS = im.ecorce.wrapT = T.RepeatWrapping; im.ecorce.repeat.set(2, 9); const me = troue(new T.MeshStandardMaterial({ map: im.ecorce, bumpMap: im.ecorce, bumpScale: 6, roughness: .95 }), percer, "roc"), pieds = [];
  place(30, k => { const x = k % 3 ? alea(W * .19, W * .47) : -alea(W * .2, W * .47), z = Math.abs(x) > W * .4 ? alea(-D * .47, D * .06) : alea(-D * .48, -D * .4); if (pieds.some(p => Math.hypot(p[0] - x, p[1] - z) < 2.1) || !libre(x, z, 3.4)) return null; const e = alea(.75, 1.5); pieds.push([x, z, e]); return [x, z, e]; }, tronc, me);
  const br2 = bouquet(Array.from({ length: 9 }, (_, i) => { const s = (i + 1) / 9; return { o: V(s * 2.3, -.25 * s * s, 0), a: (i % 2 ? 1 : -1) * alea(.5, 1.3), el: alea(-.9, -.1), l: alea(1.1, 1.7), w: alea(.6, .9), chute: alea(.3, .8), tour: alea(-.6, .6), pend: true }; }));
  { const n = pieds.length * 13, m = new T.InstancedMesh(br2, plante(0xaebd8a, .012, .75, im.rameau), n), o = new T.Object3D(); for (let i = 0; i < n; i++) { const [x, z] = pieds[i % pieds.length], y = alea(5.2, 15), a = alea(2 * PI); o.position.set(x + cos(a) * .3, haut(x, z) + y, z + sin(a) * .3); o.rotation.set(0, -a, alea(-.15, .12)); o.scale.setScalar(alea(.9, 1.7)); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, new T.Color().setHSL(0, 0, alea(.55, 1))); } m.castShadow = m.receiveShadow = true; m.frustumCulled = false; scene.add(m); }
  { const g = tronc.clone(); g.scale(1.25, .4, 1.25); const b = new T.Mesh(g, me); b.position.set(-19, haut(-19, 9.5) + .42, 9.5); b.rotation.set(0, .16, 1.55); b.castShadow = b.receiveShadow = true; scene.add(b); }   // tronc couché
  { const e = K.mare(M.mare[0], M.mare[1], M.mare[2] * 1.12, M.mare[3] * 1.12); e.position.y += .45; e.material.bumpScale = .35; }
  /* Lumière tachetée, comme à travers le feuillage */
  spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(5px)"; for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(40,46,40,${alea(.12, .4)})`; x.beginPath(); x.ellipse(alea(w), alea(w), alea(8, 34), alea(4, 15), alea(6), 0, 7); x.fill(); } }));
}
