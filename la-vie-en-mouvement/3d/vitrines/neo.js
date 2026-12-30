/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Néogène, Agate Fossil Beds (Nebraska) : une savane, un lit de rivière presque à sec, la dernière mare. Unités : mètres. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";

const COTES = ["_G", "_D"], MARE = [1.3, 3.7, 2.1, 1.15];
let rameau = null;      // la branche que le Moropus tire vers lui

export const milieu = {
  large: 20, prof: 13.5, eau: false, regle: [2, "2 m"], brume: [0xb99f7c, .012], sol: [0xffffff, 0xcdbb98],
  cam: { r: 18.2, az: 0, el: .17, y: 1.55 }, echelle: ["humain", 1.75, "1,75 m", [-8.2, -.6]],
  decor: ["neo/fond", "neo/sol", "neo/herbe", "neo/branche", "neo/ecorce"], fond: "neo/fond", terre: "neo/sol", trame: [6, 4],
  lumiere: { ciel: 0xd3d3d2, terre: 0x8a6b42, force: .95, contre: 0xffb469, contreForce: 2.2, spot: 0xffdfb0 },
  animaux: {
    moropus: { p: [-4.7, 0, -2], cap: -.06 },
    oxydactylus: { p: [4.9, 0, -3.1], cap: 3.4 },
    daeodon: { p: [1.5, 0, -.3], cap: 3.32 },
    menoceras: { p: [-5.2, 0, 3.7], cap: .28 },
    parahippus: { p: [5.5, 0, 2.6], cap: 2.75 },
  },
};

export const betes = {
  daeodon: { taille: 1, vue: [.75, .1, 1], bouge(m, t, a) {
    const g = geste(a, 3.6), r = .012 * sin(t * 1.1);
    m("torse", Z, r); m("cou", Y, .1 * sin(t * .35) * (1 - g)); m("cou", Z, .03 * sin(t * .5) + .12 * g); m("tete", Y, .12 * sin(t * .35 - .5) * (1 - g)); m("tete", Z, .04 * sin(t * .5 - .4) + .2 * g);
    m("machoire", Z, .22 + .005 * sin(t * .9) - .50 * g - .05 * g * sin(a * 9)); m("queue1", X, .25 * sin(t * 1.3)); m("queue2", X, .3 * sin(t * 1.3 - .6)); } },
  moropus: { taille: 1, vue: [.72, .06, 1.4], haut: .3, bouge(m, t, a) {
    const g = geste(a, 4.6), k = g * (.5 + .5 * sin(a * 2.4 - 1.4));     // il se dresse, puis tire
    m("bassin", Z, .008 * sin(t) + .5 * g); m("torse", Z, .06 * g); m("cou1", Z, .03 * sin(t * .45) - .12 * g); m("cou1", Y, .09 * sin(t * .33) * (1 - g)); m("cou2", Z, .04 * sin(t * .45 - .5) - .08 * g); m("tete", Z, .05 * sin(t * .6) - .16 * g); m("tete", Y, .12 * sin(t * .33 - .5) * (1 - g));
    for (const c of COTES) { const d = c === "_G" ? 1 : .72; m("cuisse" + c, Z, -.5 * g); m("epaule" + c, Z, g * (.75 * d - .22 * k)); m("avantbras" + c, Z, g * (.55 * d - .2 * k)); m("main" + c, Z, -g * (.35 + .3 * k)); m("griffes" + c, Z, -g * .35); }
    m("machoire", Z, .10 + .004 * sin(t * .9) - g * (.06 + .06 * sin(a * 9)));
    m("queue1", Y, .2 * sin(t * .9)); if (rameau) rameau.rotation.z = .012 * sin(t * .9) + .3 * k; } },
  menoceras: { taille: 1, vue: [.7, .12, 1.02], bouge(m, t, a) {
    const g = geste(a, 3.6), h = sin(a * 3.4);
    m("torse", Z, .01 * sin(t * 1.3)); m("cou", Z, .03 * sin(t * .5) - .34 * g); m("tete", Z, .04 * sin(t * .7) - .3 * g + .16 * g * Math.max(0, h)); m("cou", Y, .1 * sin(t * .4) * (1 - g)); m("tete", Y, .14 * sin(t * .4 - .5) * (1 - g) + .14 * g * h);
    m("machoire", Z, .10 + .004 * sin(t * .9)); m("queue1", X, .3 * sin(t * 1.7)); m("queue2", X, .3 * sin(t * 1.7 - .7)); } },
  parahippus: { taille: 1, vue: [.75, .1, 1.04], bouge(m, t, a) {
    const g = geste(a, 3.8), p = g * Math.max(0, sin(a * 5)), h = g * sin(a * 6.5);
    m("machoire", Z, .10 + .004 * sin(t * .9) - .10 * g * (.5 + .5 * sin(a * 9))); m("torse", Z, .008 * sin(t * 1.3)); m("cou1", Z, .05 * sin(t * .5) - .12 + .24 * g); m("cou1", Y, .1 * sin(t * .37)); m("cou2", Z, .04 * sin(t * .5 - .5) + .1 * h); m("tete", Z, .05 * sin(t * .8) - .1 * g + .22 * h); m("tete", Y, .12 * sin(t * .37 - .5));
    m("epaule_G", Z, .72 * p + .1 * g); m("avantbras_G", Z, .1 * p); m("main_G", Z, -1.3 * p - .15 * g); m("doigts_G", Z, -.4 * p);
    m("queue1", X, .22 * sin(t * 1.9)); m("queue2", X, .25 * sin(t * 1.9 - .8)); } },
  oxydactylus: { taille: 1, vue: [.75, .06, 1.2], haut: .16, bouge(m, t, a) {
    const g = geste(a, 4);
    m("machoire", Z, .10 + .004 * sin(t * .9)); m("torse", Z, .006 * sin(t * 1.1)); m("cou1", Z, .03 * sin(t * .42) - .2 + .42 * g); m("cou1", Y, .1 * sin(t * .3)); m("cou2", Z, .03 * sin(t * .42 - .5) - .06 + .12 * g); m("cou3", Z, .1 * g); m("cou3", Y, .1 * sin(t * .3 - .5)); m("tete", Z, .05 * sin(t * .55) + .2 - .3 * g); m("tete", Y, .16 * sin(t * .3 - .8) + .25 * g * sin(a * 1.8));
    m("queue1", X, .25 * sin(t * 1.5)); } },
};

export function decor(K) {
  const { T, V, W, D, scene, images, lus, haut, place, plante, bouquet, feuillage, piece, troue, percer, alea, libre, bord, toile, garde } = K;
  /* Yeux bruns de mammifères */
  for (const n in milieu.animaux) lus[n].traverse(o => { if (o.isMesh && o.material.roughness < .2 && o.material.color.r > .1) o.material.color.set(0x3a1c0a); });

  /* Lit de rivière à sec et mare : deux nappes posées sur le relief */
  const lit = [[-.6, -6.9], [.2, -4.6], [-.5, -2.2], [-.4, .6], [1.3, 3.7], [3, 5.4], [3.6, 7]], X2 = x => (x / W + .5) * 1024, Z2 = z => (z / D + .5) * 691;
  const nappe = (dessin, dy, options) => { const g = new T.PlaneGeometry(W * .998, D * .998, 150, 100); g.rotateX(-PI / 2); const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, haut(p.getX(i), p.getZ(i)) + dy); g.computeVertexNormals();
    const m = new T.Mesh(g, new T.MeshStandardMaterial({ map: garde(toile(1024, 691, dessin)), transparent: true, depthWrite: false, ...options })); m.receiveShadow = true; scene.add(m); return m; };
  const trace = (x, c, l) => { x.strokeStyle = c; x.lineWidth = l; x.lineCap = x.lineJoin = "round"; x.beginPath(); lit.forEach(([a, b], i) => { if (!i) return x.moveTo(X2(a), Z2(b)); const [e, f] = lit[i - 1]; x.quadraticCurveTo(X2(e), Z2((f + b) / 2), X2(a), Z2(b)); }); x.stroke(); };
  const rive = a => 1 + .1 * sin(a * 3 + 1) + .06 * sin(a * 5), flaque = (x, k, c) => { x.fillStyle = c; x.beginPath(); for (let i = 0; i <= 40; i++) { const a = i / 40 * 2 * PI, r = k * rive(a); x.lineTo(X2(MARE[0] + cos(a) * MARE[2] * r), Z2(MARE[1] + sin(a) * MARE[3] * r)); } x.fill(); };
  nappe((x, w, h) => { x.filter = "blur(14px)"; trace(x, "rgba(214,190,150,.75)", 92); x.filter = "blur(6px)"; trace(x, "rgba(226,205,168,.6)", 50); x.filter = "blur(7px)"; flaque(x, 1.32, "rgba(92,70,46,.85)"); x.filter = "none"; x.globalCompositeOperation = "source-atop"; for (let i = 0; i < 9000; i++) { const v = alea(90, 235) | 0; x.fillStyle = `rgba(${v},${v * .87 | 0},${v * .68 | 0},.3)`; x.fillRect(alea(w), alea(h), alea(.6, 2), alea(.6, 2)); } }, .012, { roughness: .95 });
  { const e = K.mare(...MARE, 0x2b2f26), g = new T.PlaneGeometry(1, 1, 56, 10), p = g.attributes.position, uv = g.attributes.uv; e.geometry.dispose(); e.geometry = g; e.position.set(0, 0, 0);      // la mare épouse le terrain, avec la même rive que la boue
    for (let i = 0; i < p.count; i++) { const a = uv.getX(i) * 2 * PI, r = uv.getY(i) * rive(a), x = MARE[0] + cos(a) * MARE[2] * r, z = MARE[1] + sin(a) * MARE[3] * r; p.setXYZ(i, x, haut(x, z) + .024, z); uv.setXY(i, .5 + cos(a) * r / 2, .5 + sin(a) * r / 2); } g.computeVertexNormals(); }

  const mouille = (x, z, k) => Math.hypot((x - MARE[0]) / MARE[2], (z - MARE[1]) / MARE[3]) < k;
  const chenal = (x, z, l) => lit.some(([a, b], i) => { if (!i) return false; const [e, f] = lit[i - 1], u = Math.max(0, Math.min(1, ((x - e) * (a - e) + (z - f) * (b - f)) / ((a - e) ** 2 + (b - f) ** 2))); return Math.hypot(x - e - u * (a - e), z - f - u * (b - f)) < l; });
  const pre = (r, avant, l = .85) => () => { const q = bord(r, avant)(); return q && !mouille(...q, 1.25) && !chenal(...q, l) ? q : null; };

  /* Herbes en touffes : les prairies gagnent du terrain */
  const fine = (c, amp, rough, map) => { const m = plante(c, amp, rough, map); m.alphaTest = .62; return m; };      // de loin, les feuilles restent découpées
  const im = images["neo/herbe"], or = fine(0xffe9bd, .06, .85, im), brins = (n, e, l) => bouquet(Array.from({ length: n }, () => { const a = alea(2 * PI), d = alea(e); return { o: V(cos(a) * d, -.03, sin(a) * d), a: alea(2 * PI), el: alea(1.2, 1.5), l: l * alea(.7, 1.1), w: l * alea(.55, .75), chute: alea(.15, .5), tour: alea(-.3, .3) }; })), herbe = brins(7, .3, .85), brin = c => plante(c, .12, .8),
    ras = feuillage(Array.from({ length: 46 }, () => { const a = alea(2 * PI), d = alea(.2), p = alea(.12, .75); return [V(cos(a) * d, -.02, sin(a) * d), V(cos(a) * p, 1, sin(a) * p).normalize(), alea(.22, .5), alea(.006, .011), alea(.75, 1.2)]; }));
  place(560, () => { const q = pre(1.5, .1)(); return q && [q[0], q[1], alea(.6, 1.15)]; }, herbe, or);
  place(760, () => { const q = pre(.95, .49)(); return q && [q[0], q[1], alea(.35, .95)]; }, ras, brin(0xd9b368));
  place(70, () => { const a = alea(2 * PI), d = alea(1.15, 1.45), x = MARE[0] + cos(a) * MARE[2] * d, z = MARE[1] + sin(a) * MARE[3] * d; return libre(x, z, .9) && z < D * .47 ? [x, z, alea(.4, .85)] : null; }, ras, brin(0x9aa35a));
  const roc = piece("rocher"); place(22, k => { const q = bord(1.6)(); return q && !mouille(...q, 1.1) && [q[0], q[1], k < 4 ? alea(.3, .55) : alea(.05, .16), .7, .03]; }, roc.geometry, roc.material);

  /* Arbres dispersés le long de la rivière : tronc et branches d'un seul maillage, rameaux feuillus au bout */
  const P = [], U = [], I = [], feuilles = [];
  const tube = (pts, r0, r1) => { const n = 9, k = P.length / 3; pts.forEach((p, i) => { const s = i / (pts.length - 1), d = pts[Math.min(i + 1, pts.length - 1)].clone().sub(pts[Math.max(0, i - 1)]).normalize(), u = V(d.y, -d.x, .01).normalize(), v = d.clone().cross(u), r = r0 + (r1 - r0) * s;
      for (let j = 0; j <= n; j++) { const a = j / n * 2 * PI, q = r * (1 + .09 * sin(a * 3 + i)); P.push(p.x + (u.x * cos(a) + v.x * sin(a)) * q, p.y + (u.y * cos(a) + v.y * sin(a)) * q, p.z + (u.z * cos(a) + v.z * sin(a)) * q); U.push(j / n * 2, i * .5); } });
    for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < n; j++) { const b = k + i * (n + 1) + j; I.push(b, b + n + 1, b + 1, b + 1, b + n + 1, b + n + 2); } };
  const pousse = (o, d, l, r, niveau) => { const pts = [o.clone()], q = o.clone(), e = d.clone(), n = 6; for (let i = 0; i < n; i++) { q.addScaledVector(e, l / n); pts.push(q.clone()); e.add(V(alea(-.16, .16), alea(-.02, .1), alea(-.16, .16))).normalize(); } tube(pts, r, r * .5);
    if (niveau === 0) { for (const i of [3, 4, 5, 6]) feuilles.push([pts[i], alea(.8, 1.3)]); return; }
    const m = niveau === 2 ? 5 : 3; for (let i = 0; i < m; i++) { const a = i / m * 2 * PI + alea(1), h = niveau === 2 ? alea(.4, 1.5) : alea(0, 1.2); pousse(pts[n - (i % 3 === 2 ? 1 : 0)], V(cos(a), h, sin(a)).normalize(), l * alea(.6, .85), r * .48, niveau - 1); } };
  for (const [x, z, h] of [[-1.7, -4.6, 2.9], [-8.6, -4.9, 2.6], [8.7, -4.9, 2.7], [6.6, -6, 2.1]]) { const y = haut(x, z); tube([V(x, y - .1, z), V(x + .02, y + .25, z), V(x + .05, y + .7, z)], .3 * h / 2.6, .17 * h / 2.6); pousse(V(x + .04, y + .5, z), V(alea(-.12, .12), 1, .04).normalize(), h * .8, .18 * h / 2.6, 2); }
  images["neo/ecorce"].wrapS = images["neo/ecorce"].wrapT = T.RepeatWrapping;
  const bois = troue(new T.MeshStandardMaterial({ map: images["neo/ecorce"], bumpMap: images["neo/ecorce"], bumpScale: 4, roughness: .95 }), percer, "roc");
  { const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new T.Float32BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); const m = new T.Mesh(g, bois); m.castShadow = m.receiveShadow = true; scene.add(m); }
  const touffu = bouquet(Array.from({ length: 11 }, (_, i) => ({ o: V(alea(-.22, .22), alea(-.12, .22), alea(-.22, .22)), a: i * 2.4, el: alea(-.7, 1.3), l: alea(.36, .6), w: alea(.36, .58), chute: alea(.2, .9), tour: alea(-1.1, 1.1) }))), rameaux = fine(0xd6d090, .03, .9, images["neo/branche"]);
  place(feuilles.length, k => { const [p, s] = feuilles[k]; return [p.x, p.z, s, 1, haut(p.x, p.z) - p.y]; }, touffu, rameaux);
  place(16, k => { const x = (k % 2 ? 1 : -1) * alea(W * .2, W * .48), z = alea(-D * .47, -D * .2); return libre(x, z, 2.4) && !chenal(x, z, 1.2) ? [x, z, alea(.6, 1.1)] : null; }, touffu, rameaux);

  /* La branche basse du Moropus : elle plie quand il tire */
  rameau = new T.Group(); rameau.position.set(-1.68, haut(-1.7, -4.6) + 2, -4.5);
  { const pts = [0, 1, 2, 3, 4].map(i => V(-i * .3, i * .22 - i * i * .012, i * .5)); P.length = U.length = I.length = 0; tube(pts, .06, .02); const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new T.Float32BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); const m = new T.Mesh(g, bois); m.castShadow = true; rameau.add(m);
    const f = new T.InstancedMesh(touffu, rameaux, 6), o = new T.Object3D(); for (let i = 0; i < 6; i++) { o.position.copy(pts[2 + (i % 3)]); o.rotation.set(0, i * 1.1, 0); o.scale.setScalar(.75); o.updateMatrix(); f.setMatrixAt(i, o.matrix); f.setColorAt(i, new T.Color(0xffffff)); } f.castShadow = true; f.frustumCulled = false; rameau.add(f); }
  scene.add(rameau);
}
