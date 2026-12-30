/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Carbonifère : forêt marécageuse de Commentry et Montceau-les-Mines (Massif central), unité = mètre */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";

export const milieu = {
  large: 11, prof: 7.6, regle: [2, "2 m"], brume: [0x77836e, .036], sol: [0xffffff, 0xaeb0a0],
  cam: { r: 10.6, az: .02, el: .13, y: 1.02 }, mare: [2.7, 2.1, 1.9, 1.15], echelle: ["humain", 1.75, "1,75 m", [-4, .7]],
  decor: ["car/fond", "car/sol", "car/lepido", "car/sigill", "car/calamite", "car/rameau", "fronde"], fond: "car/fond", terre: "car/sol", trame: [4, 2.8],
  lumiere: { ciel: 0xc9d8c4, terre: 0x4a4a34, force: 1, contre: 0xffdf9a, contreForce: 2.4, spot: 0xfff0cf },
  animaux: { meganeura: { p: [1.7, 1.5, 2.6], tour: [1, .4, .24] }, arthropleura: { p: [-1.2, 0, 1.45], cap: -.3 }, actinodon: { p: [-1.2, 0, 1.45], cap: -.3 } }      // Actinodon : même départ qu'Arthropleura, pour ne pas aplanir la mare ; decor() le pose au bord
};

/* Trajet d'Arthropleura : une boucle ovale. Le corps suit sa tête, les pas sont réglés sur le chemin parcouru, donc les pattes ne glissent pas */
const BOUCLE = [1.75, 1.3], SEG = .263, marche = { d: 0, plis: Array(9).fill(0) };
function suivre({ lus, T, M, haut, percer, anime }) {
  const [cx, , cz] = M.animaux.arthropleura.p, [rx, rz] = BOUCLE, N = 600, L = [0], pt = i => [cx + rx * cos(i / N * 2 * PI), cz + rz * sin(i / N * 2 * PI)];
  for (let i = 1; i <= N; i++) L.push(L[i - 1] + Math.hypot(pt(i)[0] - pt(i - 1)[0], pt(i)[1] - pt(i - 1)[1]));
  const en = d => { d = (d % L[N] + L[N]) % L[N]; let a = 0, b = N; while (b - a > 1) { const c = a + b >> 1; L[c] > d ? b = c : a = c; } return pt(a + (d - L[a]) / (L[b] - L[a])); };
  let avant; marche.d = 3.6;
  anime(t => { const dt = Math.min(.05, t - (avant ?? t)), o = lus.arthropleura, g = o.parent; avant = t; marche.d += dt * .13 * (1 - percer.uP.value);      // il s'arrête quand on regarde un animal de près
    const P = Array.from({ length: 10 }, (_, i) => en(marche.d + i * SEG)), A = P.slice(1).map((p, i) => Math.atan2(P[i][1] - p[1], p[0] - P[i][0]));
    A.forEach((a, i) => { marche.plis[i] = i ? Math.atan2(sin(a - A[i - 1]), cos(a - A[i - 1])) : 0; });
    const mx = P.reduce((s, p) => s + p[0], 0) / 10, mz = P.reduce((s, p) => s + p[1], 0) / 10, cap = Math.atan2(P[0][1] - P[9][1], P[9][0] - P[0][0]), c = cos(cap), s = sin(cap);
    const x = P[0][0] + 1.277 * cos(A[0]) - mx, z = P[0][1] - 1.277 * sin(A[0]) - mz;
    g.position.set(mx, haut(P[5][0], P[5][1]), mz); g.rotation.y = cap; o.position.set(x * c - z * s, 0, x * s + z * c); o.rotation.y = A[0] - cap; });
}

const RIVE = [1.25, 2];      // Actinodon, au bord de l'eau
const cotes = [["_G", 1], ["_D", -1]];
export const betes = {
  /* Clic : il lève la tête, entrouvre la gueule, puis se tourne d'un côté à l'autre ; les pieds restent posés */
  actinodon: { taille: 1, vue: [.68, .3, .98], bouge(m, t, a) {
    const g = geste(a, 4), b = g * sin(a * 1.9);
    const p = .006 + .006 * sin(t * 1.5) + .09 * g;      // p : tronc redressé ; les rapports plus bas gardent les mains au sol (calculés par outils-3d/appui.py)
    m("tronc", Z, p); m("tete", Z, .015 * sin(t * .7) + .12 * g); m("tete", Y, .07 * sin(t * .4) + .24 * b); m("machoire", Z, -.008 - .008 * sin(t * 1.5) - .24 * g * Math.abs(sin(a * 2.2)));
    for (const [c, s] of cotes) { m("bras" + c, X, -1.21 * s * p); m("bras" + c, Z, -.48 * p); m("avantbras" + c, X, 2.15 * s * p); m("avantbras" + c, Z, -1.66 * p); m("main" + c, X, -.94 * s * p); m("main" + c, Z, 1.14 * p); }
    [.03, .05, .07, .09].forEach((q, i) => m("queue" + (i + 1), Y, q * sin(t * .6 - i * .8) - (.08 + .03 * i) * b)); } },
  meganeura: { taille: 1, vit: 1, vue: [.75, .3, 1.05], bouge(m, t, a) {      // clic : les pattes se referment en panier, comme pour saisir une proie en vol
    const g = geste(a, 3), v = t * 27;
    for (const [c, s] of cotes) {
      m("aile1" + c, X, s * (.12 + .5 * sin(v))); m("aile2" + c, X, s * (.1 + .5 * sin(v - 1.5)));
      for (let i = 0; i < 3; i++) { m("patte" + i + c, Z, .05 * sin(t * 1.3 + i) + g * (.75 - .12 * i)); m("patte" + i + c, X, -s * .3 * g * Math.abs(sin(a * 5))); }
    }
    m("corps0", Z, .05 * sin(t * .9) + .22 * g); m("tete", Y, .2 * sin(t * .7)); m("queue1", Z, .05 * sin(t * 1.1) + .12 * g); m("queue2", Z, .05 * sin(t * 1.1 - .6) + .14 * g);
  } },
  arthropleura: { taille: 1, vue: [.62, .34, .95], bouge(m, t, a) {          // clic : l'avant du corps se soulève, ses pattes battent en vague
    const g = geste(a, 3.8);
    for (let i = 1; i < 9; i++) m("corps" + i, Y, marche.plis[i] * (i > 5 ? 1 - .5 * g : 1));
    m("corps6", Z, .1 * g); m("corps7", Z, .17 * g); m("corps8", Z, .15 * g); m("tete", Z, -.12 * g + .05 * sin(t * .8)); m("tete", Y, .12 * sin(t * .5) + .2 * g * sin(a * 2.4));
    for (const [c, s] of cotes) { m("antenne" + c, Y, .2 * sin(t * 1.7 + s)); m("antenne" + c, Z, .18 * sin(t * 2.1 + s * 2));
      for (let i = 0; i < 28; i++) { const w = i < 9 ? g : 0, p = marche.d * 40.6 + 8 * w * Math.max(0, a) + i * .6 + (s > 0 ? 0 : PI), n = String(i).padStart(2, "0"); m("patte" + n + c, Y, -s * .28 * sin(p)); m("patte" + n + c, X, s * .24 * Math.max(0, cos(p))); } }
  } }
};

/* Une forme répétée à des endroits choisis : liste de [x, y, z, angle, taille, hauteur] */
export function pose({ T, scene, alea }, geo, mat, L) {
  const m = new T.InstancedMesh(geo, mat, L.length), o = new T.Object3D(), c = new T.Color();
  L.forEach(([x, y, z, a, e, h = 1, pench = 0], i) => { o.position.set(x, y, z); o.rotation.set(0, a, pench); o.scale.set(e, e * h, e); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, c.setHSL(0, 0, alea(.65, 1))); });
  m.castShadow = m.receiveShadow = true; m.frustumCulled = false; scene.add(m); return m;
}
export const ecorce = ({ T, images, troue, percer }, n, u, v) => { const t = images[n]; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(u, v); return troue(new T.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 4, roughness: .92 }), percer, "roc"); };
/* Prêles géantes : tige côtelée à nœuds, une couronne de rameaux à chaque nœud. S = [[x, z, hauteur], ...] */
export function calamites(K, S) {
  const { T, V, images, haut, plante, bouquet, troue, percer, alea, toile, garde } = K;
  const tige = garde(toile(128, 256, (x, w, h) => { x.fillStyle = "#5f6b3f"; x.fillRect(0, 0, w, h); for (let i = 0; i < 16; i++) { x.fillStyle = i % 2 ? "rgba(30,42,18,.45)" : "rgba(170,180,120,.18)"; x.fillRect(i * 8, 0, 4, h); } x.fillStyle = "#3a4224"; x.fillRect(0, 0, w, 8); x.fillStyle = "#7f7d50"; x.fillRect(0, 8, w, 5); }));
  tige.wrapS = tige.wrapT = T.RepeatWrapping; tige.repeat.set(2, 12);
  const g = new T.CylinderGeometry(.01, .034, 1, 14, 1, true); g.translate(0, .5, 0);
  pose(K, g, troue(new T.MeshStandardMaterial({ map: tige, roughness: .8 }), percer, "roc"), S.map(([x, z, h]) => [x, haut(x, z) - .05, z, alea(6), h * .6 + .1, h / (h * .6 + .1)]));
  const r = bouquet(Array.from({ length: 9 }, (_, i) => ({ o: V(0, 0, 0), a: i / 9 * 2 * PI + alea(-.12, .12), el: alea(.3, .6), l: alea(.85, 1.05), w: .36, chute: alea(.25, .6), tour: alea(-.5, .5) })));
  pose(K, r, plante(0xc3cf9a, .02, .7, images["car/calamite"]), S.flatMap(([x, z, h]) => Array.from({ length: 13 }, (_, i) => { const s = (i + 1.6) / 14.6; return [x, haut(x, z) - .05 + h * s, z, alea(6), h * .24 * (1.15 - s)]; })));
}
/* Lumière tachetée, à travers les feuillages */
export const tachete = ({ spot, garde, toile, alea }, n) => { spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(5px)"; for (let i = 0; i < n; i++) { x.fillStyle = `rgba(40,46,40,${alea(.12, .4)})`; x.beginPath(); x.ellipse(alea(w), alea(w), alea(8, 34), alea(4, 15), alea(6), 0, 7); x.fill(); } })); };

export function decor(K) {
  const { T, V, W, D, M, scene, images: im, lus, haut, place, plante, bouquet, touffe, alea, libre, bord } = K;
  /* Actinodon : posé sur la berge en pente, d'après la hauteur du sol sous ses quatre pieds (u vers l'avant, v vers sa droite) */
  { const { p, cap } = M.animaux.actinodon, o = lus.actinodon, c = cos(cap), s = sin(cap), h = (u, v) => haut(RIVE[0] + u * c + v * s, RIVE[1] - u * s + v * c), [a, b, e, f] = [h(.13, .14), h(.13, -.14), h(-.1, .14), h(-.1, -.14)], x = RIVE[0] - p[0], z = RIVE[1] - p[2];
    o.position.set(x * c - z * s, (10 * (a + b) + 13 * (e + f)) / 46 - haut(p[0], p[2]), x * s + z * c); o.rotation.set(Math.atan2(b + f - a - e, .56), 0, Math.atan2(a + b - e - f, .46)); }
  /* Les ailes sont des membranes : leur transparence est dans leur image, plus forte entre les nervures */
  lus.meganeura.traverse(o => { if (o.isMesh && o.material.name === "aile") { Object.assign(o.material, { transparent: true, depthWrite: false, side: T.DoubleSide }); o.renderOrder = 1; } });

  const mare = (x, z, k = 1.15) => Math.hypot((x - M.mare[0]) / M.mare[2], (z - M.mare[1]) / M.mare[3]) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !mare(...q) && Math.hypot((q[0] - M.animaux.arthropleura.p[0]) / (BOUCLE[0] + .5), (q[1] - M.animaux.arthropleura.p[2]) / (BOUCLE[1] + .5)) > 1 ? q : null; };
  /* Lycophytes géants : Lepidodendron (losanges) et Sigillaria (côtes), racines étalées */
  const tronc = (h, r, ev) => { const g = new T.CylinderGeometry(r * .8, r, h, 28, 24, true), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i) + h / 2, k = 1 + ev * Math.exp(-y * 3.2); p.setXYZ(i, p.getX(i) * k, y - .1, p.getZ(i) * k); } g.computeVertexNormals(); return g; };
  const lep = [[-3.9, -2.2, 1.15], [-2.3, -3, .95], [3.3, -2.3, 1.2], [4.8, -1.1, .9], [-5, -.4, .85], [1.3, -3.2, .8]], sig = [[-3.1, -1.5, .9], [4.1, -2.9, 1], [2.2, -2.5, .75], [-4.7, -3, 1.05]], sol = (x, z) => haut(x, z);
  const ml = ecorce(K, "car/lepido", 2, 9), ms = ecorce(K, "car/sigill", 2, 6);
  pose(K, tronc(11, .34, .7), ml, lep.map(([x, z, e]) => [x, sol(x, z), z, alea(6), e]));
  pose(K, tronc(3.9, .19, .6), ms, sig.map(([x, z, e]) => [x, sol(x, z), z, alea(6), e]));
  const racine = new T.CylinderGeometry(.035, .11, 1.35, 9, 12, true); { const p = racine.attributes.position; for (let i = 0; i < p.count; i++) { const s = p.getY(i) / 1.35 + .5; p.setXYZ(i, s * 1.35 + p.getX(i) * .6 * (1 - s), .34 * Math.max(0, 1 - s) ** 2.2 - .16 * s + p.getX(i) * (1 - .3 * s), p.getZ(i) + .07 * sin(s * 6)); } racine.computeVertexNormals(); }
  pose(K, racine, ml, lep.flatMap(([x, z, e]) => [0, 1, 2, 3, 4].map(i => [x, sol(x, z), z, i * 1.26 + alea(.5), e])));
  /* Sigillaria : un plumet de longues feuilles étroites au sommet */
  const plumet = bouquet(Array.from({ length: 150 }, () => { const a = alea(2 * PI), r = alea(.15); return { o: V(cos(a) * r, alea(-.45, .1), sin(a) * r), a, el: alea(-.1, 1.45), l: alea(.7, 1.05), w: .026, chute: alea(.6, 1.7), tour: alea(-.5, .5) }; }));
  pose(K, plumet, plante(0x7f9450, .015, .7), sig.map(([x, z, e]) => [x, sol(x, z) + 3.8 * e, z, alea(6), e]));
  /* Rameaux de Lepidodendron qui descendent des cimes */
  const ram = bouquet(Array.from({ length: 7 }, (_, i) => ({ o: V(0, 0, 0), a: i * .9 + alea(.3), el: alea(-.5, .4), l: alea(.9, 1.3), w: alea(.6, .8), chute: alea(.5, 1.1), tour: alea(-.8, .8) })));
  pose(K, ram, plante(0xb3c294, .01, .75, im["car/rameau"]), lep.flatMap(([x, z, e]) => Array.from({ length: 5 }, () => { const a = alea(6.3); return [x + cos(a) * .7, sol(x, z) + alea(3.6, 5.4), z + sin(a) * .5, a, e * alea(.8, 1.2)]; })));
  /* Fougères arborescentes (Psaronius) : tronc épaissi par un manteau de racines */
  const fa = [[-1.2, -2.6, 1], [2.9, -1.2, .85], [-4.4, .7, .8], [4.9, .5, 1], [.2, -3.3, 1.15]], mf = plante(0xb2c48e, .03, .7, im.fronde);
  pose(K, tronc(1.9, .15, 1.1), racines(K), fa.map(([x, z, e]) => [x, sol(x, z), z, alea(6), e]));
  pose(K, touffe(15, 1.75, .55, [.25, 1.25], 1.35), mf, fa.map(([x, z, e]) => [x, sol(x, z) + 1.68 * e, z, alea(6), e]));
  pose(K, touffe(13, 1.05, .4, [-.75, .1], .7), plante(0x9a7a4c, .02, .9, im.fronde), fa.map(([x, z, e]) => [x, sol(x, z) + 1.74 * e, z, alea(6), e]));      // frondes mortes, rabattues sous la couronne
  calamites(K, [[4.6, 1.3, 3.2], [4.3, .95, 4], [3.7, .7, 3], [1, -1.7, 4.2], [.6, -1.95, 3.4], [1.4, -2.1, 4.8], [-2.7, -1.1, 3.6], [-3.4, -.9, 2.8], [-1.9, -1.7, 4.4], [5, 2.4, 2.6], [-5, 1.5, 2.6]].filter(([x, z]) => libre(x, z, .5)));
  /* Sous-bois : fougères, jeunes prêles, bois mort */
  const fr = touffe(10, 1, .3, [.55, 1.2], 1.4), pr = bouquet(Array.from({ length: 5 }, () => ({ o: V(alea(-.15, .15), 0, alea(-.15, .15)), a: alea(6.3), el: alea(1.2, 1.5), l: alea(.6, 1), w: .3, chute: alea(.1, .3), tour: alea(-1, 1) })));
  place(80, () => { const q = sec(1.1, .1)(); return q && [q[0], q[1], alea(.35, .85)]; }, fr, mf); place(34, () => { const q = sec(1.25, .46)(); return q && [q[0], q[1], alea(.18, .4)]; }, fr, mf);
  place(34, k => { const a = alea(2 * PI), d = alea(.85, 1.15), x = M.mare[0] + cos(a) * M.mare[2] * d, z = M.mare[1] + sin(a) * M.mare[3] * d; return z < D * .46 && libre(x, z, .8) ? [x, z, alea(.25, .6)] : null; }, pr, plante(0xc3cf9a, .05, .7, im["car/calamite"]));
  { const b = new T.Mesh(tronc(3.4, .24, .15), ml); b.position.set(3.6, haut(3.6, -.1) + .16, -.2); b.rotation.set(.12, 0, 1.52); b.castShadow = b.receiveShadow = true; scene.add(b); }
  K.mare(M.mare[0], M.mare[1], M.mare[2] * 1.2, M.mare[3] * 1.2, 0x161c14).material.bumpScale = .35; tachete(K, 240); suivre(K);
}
/* Manteau de racines des fougères arborescentes : brun, fibreux */
function racines({ T, troue, percer, garde, toile, alea }) { const t = garde(toile(128, 256, (x, w, h) => { x.fillStyle = "#4a3826"; x.fillRect(0, 0, w, h); for (let i = 0; i < 500; i++) { x.strokeStyle = `rgba(${alea(20, 130) | 0},${alea(15, 95) | 0},${alea(10, 60) | 0},.6)`; const a = alea(w), b = alea(h); x.beginPath(); x.moveTo(a, b); x.lineTo(a + alea(-6, 6), b + alea(15, 60)); x.stroke(); } })); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(3, 3); return troue(new T.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 5, roughness: 1 }), percer, "roc"); }
