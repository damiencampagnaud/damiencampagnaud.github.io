/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Jurassique : la plaine de Morrison, semi-aride, avec sa forêt-galerie le long d'une rivière. Unités : mètres. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";

export const milieu = {
  large: 70, prof: 45, regle: [10, "10 m"], brume: [0xb3a68f, .0042], sol: [0xd2d6ca, 0x9aa08e],
  cam: { r: 66, az: .02, el: .15, y: 5.6 }, echelle: ["humain", 1.75, "1,75 m", [-20, 16.5]],
  mare: [15, 16.8, 25, 4],
  decor: ["jur/fond", "jur/sol", "jur/araucaria", "jur/ginkgo", "jur/cycas", "fronde", "ecorce"],
  fond: "jur/fond", terre: "jur/sol", trame: [13, 8.4],
  lumiere: { ciel: 0xcfdbe2, terre: 0x7a5a3c, force: .95, contre: 0xffc88c, contreForce: 1.2, spot: 0xfff0d8 },
  animaux: {
    diplodocus: { p: [-13, 0, -7.5], cap: .06 },
    brachiosaurus: { p: [16.5, 0, -8], cap: PI + .22 },
    allosaurus: { p: [-12, 0, 8], cap: -.12 },
    stegosaurus: { p: [8, 0, 4.6], cap: PI + .2 },
  },
};

const demi = { diplodocus: 13, brachiosaurus: 10, stegosaurus: 4.5, allosaurus: 4 };   // demi-longueurs, pour garder les corps dégagés

export const betes = {
  diplodocus: { taille: 1, appui: true, vue: [.85, .12, .98], bouge(m, t, a) {      // au clic : une onde part des hanches et fait claquer le fouet de la queue ; modèle sculpté gueule ouverte de 0,2
    const g = geste(a, 4.2);
    m("torse", Z, .005 * sin(t * .9));
    for (let i = 1; i < 5; i++) { m("cou" + i, Y, .04 * sin(t * .3 - i * .5) + .16 * g * sin(a * 2 - i * .35)); m("cou" + i, Z, .018 * sin(t * .4 - i * .4)); }
    m("tete", Y, .1 * sin(t * .45)); m("tete", Z, .05 * sin(t * .6)); m("machoire", Z, .2 - .05 * (1 - g) * Math.max(0, sin(t * 1.9)) * Math.max(0, sin(t * .19)));
    for (let i = 1; i < 7; i++) m("queue" + i, Y, .035 * sin(t * .6 - i * .6) + g * (.05 + .07 * i) * sin(a * 4.6 - i * .85));      // l'onde grossit jusqu'au bout : le fouet
  } },
  brachiosaurus: { taille: 1, appui: true, vue: [.72, .06, 1.02], haut: .05, bouge(m, t, a) {      // au clic : il lève la tête vers la cime des arbres et mâche ; modèle sculpté gueule ouverte de 0,22
    const g = geste(a, 4.6), r = .022 * sin(t * .35);
    m("torse", Z, .004 * sin(t * .8)); for (const [i, k] of [[1, .05], [2, .07], [3, .08], [4, .08]]) { m("cou" + i, Z, r - .03 + k * g); m("cou" + i, Y, .035 * sin(t * .27 - i * .35)); }
    m("tete", Z, .05 * sin(t * .5) - .16 * g); m("tete", Y, .12 * sin(t * .4) + .2 * g * sin(a * 1.6)); m("machoire", Z, .22 - .16 * g * Math.max(0, sin(a * 5)));
    for (let i = 1; i < 5; i++) m("queue" + i, Y, .06 * sin(t * .6 - i * .7));
  } },
  stegosaurus: { taille: 1, appui: true, vue: [1.12, .16, .98], bouge(m, t, a) {      // au clic : il tourne la tête et fouette l'air de ses piquants ; modèle sculpté bec ouvert de 0,3
    const g = geste(a, 3.8), k = g * sin(a * 4);
    m("bassin", Y, .05 * k); m("torse", Y, -.05 * k); m("torse", Z, .006 * sin(t));
    m("cou1", Y, .07 * sin(t * .4) + .12 * g); m("cou2", Y, .08 * sin(t * .4 - .4) + .12 * g); m("cou1", Z, .04 * sin(t * .5) - .03); m("cou2", Z, .03 * sin(t * .5 - .5)); m("tete", Z, .05 * sin(t * .8)); m("tete", Y, .1 * sin(t * .4 - .8));
    m("machoire", Z, .3 - .05 * (1 - g) * Math.max(0, sin(t * 2.4)) * Math.max(0, sin(t * .21)));      // il mâche par moments
    for (let i = 1; i < 4; i++) m("queue" + i, Y, .05 * sin(t * .7 - i * .5) + .26 * g * sin(a * 4 - i * .45)); m("pics", Y, .05 * sin(t * .7 - 2) + .28 * g * sin(a * 4 - 1.8));
  } },
  allosaurus: { taille: 1, appui: "arriere", vue: [.72, .1, .98], haut: .06, bouge(m, t, a) {      // au clic : il ouvre la gueule et rugit ; modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 3.2), r = .014 * sin(t * 1.3), k = .02 * g * sin(a * 34);
    m("bassin", Z, .05 * g); m("torse", Z, r + .04 * g); m("cou1", Z, -r + .08 * g); m("cou2", Z, .02 * sin(t * .6) + .06 * g); m("cou1", Y, .08 * sin(t * .4) * (1 - g)); m("cou2", Y, .09 * sin(t * .4 - .3) * (1 - g));
    m("tete", Y, .16 * sin(t * .4 - .6) * (1 - g)); m("tete", Z, .04 * sin(t * .6) + .06 * g + k); m("machoire", Z, .305 - .62 * g + k);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .06 * sin(t * .8 - i * .6) + .09 * g * sin(a * 3 - i * .6)); m("queue" + i, Z, -.012 * g); }
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, Z, .05 * sin(t * 1.4 + s) + .14 * g); m("avantbras" + c, Z, .04 * sin(t * 1.4 - .5 + s) + .1 * g); m("main" + c, Z, .06 * sin(t * 1.4 - 1 + s) - .15 * g); }
  } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, images: im, haut, place, plante, bouquet, touffe, roc, troue, percer, alea, toile, garde, br } = K;
  /* Une place libre : à plus de r du corps, et pas trop haut devant un animal */
  const vide = (x, z, r) => Object.entries(M.animaux).every(([n, a]) => { const c = cos(a.cap), s = -sin(a.cap), u = Math.max(-demi[n], Math.min(demi[n], (x - a.p[0]) * c + (z - a.p[2]) * s)); return Math.hypot(x - a.p[0] - u * c, z - a.p[2] - u * s) > r; });
  const eau = (x, z) => Math.hypot((x - M.mare[0]) / M.mare[2], (z - M.mare[1]) / M.mare[3]);
  const cherche = (r, ok = () => true) => { const x = alea(-W * .48, W * .48), z = alea(-D * .47, D * .47); return vide(x, z, r) && eau(x, z) > 1.05 && ok(x, z) ? [x, z] : null; };

  /* Réunit des formes en une seule */
  const unir = L => { const g = new T.BufferGeometry(); for (const [n, k] of [["position", 3], ["normal", 3], ["uv", 2]]) g.setAttribute(n, new T.Float32BufferAttribute(L.flatMap(q => [...q.attributes[n].array]), k)); return g; };
  const branche = (a, b, r0, r1, n = 7) => { const d = b.clone().sub(a), g = new T.CylinderGeometry(r1, r0, d.length(), n, 1, true).toNonIndexed(); g.applyQuaternion(new T.Quaternion().setFromUnitVectors(V(0, 1, 0), d.clone().normalize())); const m = a.clone().add(b).multiplyScalar(.5); g.translate(m.x, m.y, m.z); return g; };
  const fut = (h, r) => { const g = new T.CylinderGeometry(r * .35, r, h, 18, 10, true), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i) + h / 2, a = Math.atan2(p.getZ(i), p.getX(i)), k = 1 + .9 * Math.exp(-y * 1.3) * (.6 + .4 * sin(a * 5)) + .05 * sin(a * 7 + y); p.setXYZ(i, p.getX(i) * k, y - .3, p.getZ(i) * k); } g.computeVertexNormals(); return g.toNonIndexed(); };
  im.ecorce.wrapS = im.ecorce.wrapT = T.RepeatWrapping; im.ecorce.repeat.set(2, 7);
  const bois = troue(new T.MeshStandardMaterial({ map: im.ecorce, bumpMap: im.ecorce, bumpScale: 5, roughness: .95, color: 0xcfc3b4 }), percer, "roc");
  /* Un tronc et sa couronne aux mêmes endroits */
  const arbres = (L, tronc, couronne, feuille) => { const o = new T.Object3D(), A = [[tronc, bois], [couronne, feuille]].map(([g, m]) => { const q = new T.InstancedMesh(g, m, L.length); q.castShadow = q.receiveShadow = true; q.frustumCulled = false; scene.add(q); return q; });
    L.forEach(([x, z, e], i) => { o.position.set(x, haut(x, z), z); o.rotation.set(alea(-.03, .03), alea(6.3), alea(-.03, .03)); o.scale.set(e, e * alea(.92, 1.1), e); o.updateMatrix(); const c = new T.Color().setHSL(0, 0, alea(.72, 1)); A.forEach(q => { q.setMatrixAt(i, o.matrix); q.setColorAt(i, c); }); }); };

  /* Conifères proches des araucarias : étages de branches, couronne en parasol chez les vieux arbres */
  const etages = (h, y0, n, l0, l1, el0, el1) => { const F = []; for (let i = 0; i < n; i++) { const s = i / (n - 1), y = y0 + (h - y0) * s, l = l0 + (l1 - l0) * s, k = 11; for (let j = 0; j < k; j++) { const a = (j + i * .5) / k * 2 * PI + alea(-.2, .2), e = el0 + (el1 - el0) * s + alea(-.12, .12), q = l * alea(.8, 1.1);
    F.push({ o: V(cos(a) * .1, y, sin(a) * .1), a, el: e, l: q, w: q * .5, chute: .5, tour: alea(-.35, .35) }, ...[.35, .6, .8].map(r => ({ o: V(cos(a) * q * r, y + q * r * sin(e) * .85, sin(a) * q * r), a: a + alea(-1.1, 1.1), el: e + alea(-.1, .7), l: q * .42, w: q * .34, chute: alea(.3, .8), tour: alea(-1.2, 1.2) }))); } } return bouquet(F); };
  const grands = [[-31, -18, 1.08], [-25, -20, .9], [-19.5, -17.5, 1.16], [-9, -20.5, .95], [4, -20.5, .86], [12.5, -19, 1.12], [21, -20.5, .95], [27.5, -17, 1.2], [32.5, -9, 1], [-33, -5, .95]], jeunes = [[-28.5, -13.5, 1], [-14.5, -19.5, .8], [-3.5, -19, .62], [8.5, -20.5, .8], [17, -17.5, .7], [31, -14, 1.05], [33, 3, .8], [-32.5, 4.5, .75]];
  const aig = plante(0x8fbf6c, 0, 1, im["jur/araucaria"]);
  arbres(grands, fut(24, .62), etages(24.3, 16.5, 8, 5.4, 2.2, -.05, .75), aig); arbres(jeunes, fut(14, .32), etages(14.2, 3, 13, 3.6, .9, -.15, .7), aig);

  /* Ginkgos : quelques grosses branches, un feuillage en éventails */
  { const bs = Array.from({ length: 9 }, (_, i) => { const a = i * 2.4, y = 3 + i * .75, l = 3.6 - i * .24; return [V(0, y, 0), V(cos(a) * l * .8, y + l * .75, sin(a) * l * .8)]; }), F = [];
    for (let i = 0; i < 230; i++) { const [p, q] = bs[i % 9], s = alea(.35, 1.1), a = alea(2 * PI); F.push({ o: p.clone().lerp(q, s).add(V(alea(-.5, .5), alea(-.4, .5), alea(-.5, .5))), a, el: alea(-.5, 1.1), l: alea(1, 1.6), w: alea(.8, 1.2), chute: alea(.3, .9), tour: alea(-.7, .7) }); }
    arbres([[-22.5, -14.8, 1], [1.5, -17.5, 1.05], [-30, -9, .9], [24.5, -16.5, .85], [30.5, 8.5, .85]], unir([fut(10.5, .3), ...bs.map(([p, q]) => branche(p, q, .13, .04))]), bouquet(F), plante(0x93ad5e, 0, 1, im["jur/ginkgo"])); }

  /* Fougères arborescentes et cycadales */
  const mf = plante(0xb7c496, .04, .7, im.fronde), couronne = (n, l, w, h) => { const g = touffe(n, l, w, [.15, 1.15], 1.5); g.translate(0, h, 0); return g; };
  arbres([[-26.5, -11.5, 1], [-6, -16.3, 1.1], [-1.5, -15.8, .85], [6.5, -17, 1], [28, -12, 1.15], [27, -3, .9], [31, -2, 1.1], [-29.5, 1, .95], [-31.5, 9.5, .8], [32, 12, .8]], fut(3.6, .2), couronne(17, 2.5, .8, 3.25), plante(0x9fb57c, .006, 1, im.fronde));
  const cyc = couronne(20, 1.7, .5, .75), mc = plante(0xcfe39a, .015, 1, im["jur/cycas"]), pc = [];
  for (let e = 0; e < 900 && pc.length < 24; e++) { const q = cherche(3.6, (x, z) => (z < 3 || Math.abs(x) > 24) && pc.every(p => Math.hypot(p[0] - x, p[1] - z) > 2.4)); if (q) pc.push([...q, alea(.65, 1.2)]); }
  arbres(pc, fut(1.1, .34), cyc, mc);

  /* Fougères : par taches, plus denses près de l'eau et des arbres ; sol nu ailleurs, sans herbe */
  const tache = (x, z) => br(x * .16 + 40, z * .2 + 9) + (z < -12 ? .22 : 0) + (eau(x, z) < 1.7 ? .25 : 0) + (Math.abs(x) > 28 ? .15 : 0) > .66, fr = touffe(11, 1, .3, [.6, 1.15], 1.5), fr2 = touffe(8, 1, .32, [.4, 1.1], 1.3);
  place(520, () => { const q = cherche(1.3, tache); return q && [...q, alea(.6, 1.25)]; }, fr, mf); place(260, () => { const q = cherche(1.6, (x, z) => z < -10 || tache(x, z)); return q && [...q, alea(.8, 1.7)]; }, fr2, plante(0xa5b183, .04, .7, im.fronde));

  /* Prêles au bord de l'eau : tiges droites, nœuds sombres, fins rameaux en étages */
  const pr = garde(toile(128, 512, (x, w, h) => { x.strokeStyle = "#6f8f4a"; x.lineCap = "round"; for (let i = 1; i < 13; i++) { const y = h - i * 38, l = 52 * (1 - i / 14); x.lineWidth = 3; for (const s of [-1, -.6, .6, 1]) { x.beginPath(); x.moveTo(w / 2, y); x.quadraticCurveTo(w / 2 + s * l * .7, y - 6, w / 2 + s * l, y - 30 * (1.4 - Math.abs(s) * .6)); x.stroke(); } }
    x.fillStyle = "#7d9a55"; x.beginPath(); x.moveTo(w / 2 - 6, h); x.lineTo(w / 2 - 2, 6); x.lineTo(w / 2 + 2, 6); x.lineTo(w / 2 + 6, h); x.fill(); x.fillStyle = "#2f3a22"; for (let i = 1; i < 13; i++) x.fillRect(w / 2 - 6, h - i * 38 - 3, 12, 6); }));
  const prele = bouquet(Array.from({ length: 16 }, () => ({ o: V(alea(-.45, .45), 0, alea(-.45, .45)), a: alea(6.3), el: alea(1.35, 1.6), l: alea(.7, 1.15), w: .28, chute: .06 })));
  place(95, () => { const a = alea(2 * PI), d = alea(.86, 1.14), x = M.mare[0] + cos(a) * M.mare[2] * d, z = M.mare[1] + sin(a) * M.mare[3] * d; return Math.abs(x) < W * .485 && z < D * .485 && vide(x, z, 2) ? [x, z, alea(.9, 1.7)] : null; }, prele, plante(0xffffff, .03, .7, pr));

  /* Rochers, tronc échoué */
  place(34, k => { const q = cherche(2.2); return q && [...q, k < 6 ? alea(.7, 1.3) : alea(.12, .4), .7, .06]; }, roc.geometry, roc.material);
  { const t = new T.Mesh(fut(9, .42), bois), x = -24, z = 12; t.position.set(x, haut(x, z) + .35, z); t.rotation.set(0, .35, -PI / 2 + .02); t.castShadow = t.receiveShadow = true; scene.add(t); }

  /* La rivière : elle passe dans l'angle avant droit */
  K.mare(13.2, 17.3, 21.5, 5, 0x3a4438).position.y += .42;
}
