/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* PALÉOGÈNE : le bord d'un lac du bassin de Bridger (Wyoming), forêt chaude de palmiers et de feuillus. Pas de prairie : l'herbe était rare. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as gastornis } from "../especes3d/gastornis.js";

export const milieu = {
  large: 16, prof: 11, eau: false, regle: [2, "2 m"], brume: [0x9a9a84, .018], sol: [0xffffff, 0xb4ab96],
  cam: { r: 15.4, az: .02, el: .14, y: 1.6 }, echelle: ["humain", 1.75, "1,75 m", [-4.6, 2.8]],
  decor: ["pal/fond", "pal/ecorce", "sol", "fronde", "feuilles", "palme"], fond: "pal/fond", terre: "sol", trame: [10, 7], mare: [5, 3.2, 2.7, 1.7],
  lumiere: { ciel: 0xd2dccb, terre: 0x5a5438, force: .95, contre: 0xffd08a, contreForce: 2.3, spot: 0xfff0d2 },
  animaux: { uintatherium: { p: [-2.9, 0, -.6], cap: -.22 }, orohippus: { p: [-2.6, 0, 3], cap: .2 },
    gastornis: { p: [1, 0, -1.1], cap: -.5, plat: 1.4 }, coryphodon: { p: [4.4, 0, -.5], cap: PI + .2, plat: 1.8 } },
};

export const betes = {
  gastornis,
  coryphodon: { taille: 1, vue: [.9, .1, 1.02], bouge(m, t, a) {      // clic : il relève la tête et ouvre la gueule, ce qui dégage ses courtes défenses (modèle sculpté gueule ouverte : + .16 la ferme)
    const g = geste(a, 3.8), r = 1 - g;
    m("torse", Z, .008 * sin(t * 1.1)); m("cou", Z, .03 * sin(t * .45) - .05 + .14 * g); m("cou", Y, .08 * sin(t * .33) * r); m("tete", Z, .035 * sin(t * .45 - .5) + .16 * g); m("tete", Y, .14 * sin(t * .33 - .5) * r + .12 * g * sin(a * 1.9));
    m("machoire", Z, .16 + .004 * sin(t * .9) - .42 * g + .03 * g * sin(a * 7)); m("queue1", X, .2 * sin(t * 1.3)); m("queue2", X, .25 * sin(t * 1.3 - .7)); } },
  uintatherium: { taille: 1, vue: [.78, .1, 1], haut: .04, bouge(m, t, a) {      // il relève la tête, la secoue, et montre ses canines
    const g = geste(a, 3.8), k = g * sin(a * 7);
    m("torse", Z, .008 * sin(t * 1.1)); for (const n of ["cou1", "cou2"]) { m(n, Z, .018 * sin(t * .5) + .09 * g); m(n, Y, .04 * sin(t * .33) * (1 - g) + .06 * k); }
    m("tete", Z, .05 * sin(t * .5 - .6) + .1 * g); m("tete", Y, .1 * sin(t * .33 - .5) * (1 - g) + .2 * g * sin(a * 7 - .5)); m("tete", X, .09 * k);
    m("machoire", Z, .13 - .008 * (1 + sin(t * 1.7)) - .26 * g); for (const [c, s] of [["_G", 1], ["_D", -1]]) m("oreille" + c, Y, s * (.30 * Math.max(0, sin(t * .8 + s) - .85) * 6 * sin(t * 9) - .35 * g));
    m("queue1", X, .16 * sin(t * 1.3)); m("queue2", X, .2 * sin(t * 1.3 - .7)); } },
  orohippus: { taille: 1, vue: [.8, .12, 1.02], bouge(m, t, a) {      // il trotte sur place : les pattes avancent par paires diagonales
    const g = geste(a, 4), w = a * 9.5;
    m("bassin", Z, .012 * g * sin(w * 2)); m("torse", Z, .01 * sin(t * 1.9)); for (const n of ["cou1", "cou2"]) { m(n, Z, .025 * sin(t * .6) + g * (.04 + .018 * sin(w * 2 + 1))); m(n, Y, .05 * sin(t * .37) * (1 - g)); } m("machoire", Z, -.035 * (1 - g) * Math.max(0, sin(t * .45)) * Math.abs(sin(t * 4.2))); m("tete", Y, .16 * sin(t * .37 - .5) * (1 - g)); m("tete", Z, .06 * sin(t * .8) - .06 * g);
    m("queue1", X, .2 * sin(t * 2.1)); m("queue2", X, .3 * sin(t * 2.1 - .8)); m("queue1", Z, -.4 * g);
    for (const c of ["_G", "_D"]) { const s = c === "_G" ? 0 : PI, av = sin(w + s), ar = sin(w + s + PI), pav = Math.max(0, cos(w + s)), par = Math.max(0, cos(w + s + PI));
      m("epaule" + c, Z, .34 * g * av); m("avantbras" + c, Z, .3 * g * pav); m("canonav" + c, Z, -1.05 * g * pav); m("main" + c, Z, -.6 * g * pav);
      m("cuisse" + c, Z, .3 * g * ar); m("jambe" + c, Z, -.5 * g * par); m("canon" + c, Z, .55 * g * par); m("pied" + c, Z, -.7 * g * par);
      const o = Math.max(0, sin(t * .9 + s * .4) - .86) * 7; m("oreille" + c, Y, (s ? -1 : 1) * (.5 * o * sin(t * 11) + g * .55 * sin(a * 13 + s))); m("oreille" + c, Z, .3 * g * sin(a * 6.5 + s)); } } },
};

export function decor(K) {
  const { T, V, W, D, M, scene, images: im, haut, place, plante, bouquet, touffe, piece, troue, percer, alea, libre, bord, br, toile, garde, spot } = K;
  const [mx, mz, rx, rz] = M.mare, eau = (x, z, k = 1.12) => Math.hypot((x - mx) / rx, (z - mz) / rz) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !eau(...q) ? q : null; };
  const roc = piece("rocher"), mf = plante(0xb4c698, .05, .7, im.fronde), feuille = plante(0x8b9872, .03, .6, im.feuilles);
  place(16, k => { const q = sec(1.5)(); return q && [q[0], q[1], k < 4 ? alea(.25, .42) : alea(.05, .15), .75, .03]; }, roc.geometry, roc.material);

  /* Sous-bois : fougères, jeunes feuillus, palmiers nains */
  const fr = touffe(11, 1, .3, [.6, 1.15], 1.5);
  place(130, () => { const q = sec(1.25)(); return q && [q[0], q[1], alea(.25, .55)]; }, fr, mf); place(105, () => { const q = sec(1.5, .05)(); return q && [q[0], q[1], alea(.5, .95)]; }, touffe(8, 1, .32, [.5, 1.2], 1.3), mf);
  place(34, () => { const a = alea(2 * PI), d = alea(1.1, 1.35), x = mx + cos(a) * rx * d, z = mz + sin(a) * rz * d; return libre(x, z, .9) && x < W * .47 && z < D * .46 && z < mz + .5 ? [x, z, alea(.22, .5)] : null; }, fr, mf);
  const bu = bouquet(Array.from({ length: 26 }, () => { const a = alea(2 * PI), r = alea(.35); return { o: V(cos(a) * r, alea(.35), sin(a) * r), a, el: alea(.25, 1.35), l: alea(.6, 1), w: alea(.55, .85), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
  place(38, () => { const q = sec(1.9, -.08)(); return q && [q[0], q[1], alea(.55, 1.05)]; }, bu, feuille);
  const palme = plante(0x9aa878, .02, .6, im.palme), tete = (n, l) => bouquet(Array.from({ length: n }, (_, i) => ({ o: V(0, 0, 0), a: i * 2.4 + alea(-.2, .2), el: alea(-.55, 1.35), l: l * alea(.85, 1.1), w: l * alea(.75, .95), chute: alea(.5, 1.2), tour: alea(-.3, .3) })));
  place(13, k => { const x = (k % 2 ? 1 : -1) * alea(W * .2, W * .46), z = alea(-D * .42, -D * .06); return libre(x, z, 1.9) && !eau(x, z) ? [x, z, alea(.6, .95)] : null; }, bouquet(Array.from({ length: 12 }, (_, i) => ({ o: V(0, .08, 0), a: i * 2.4, el: alea(.3, 1.35), l: alea(1, 1.35), w: alea(.9, 1.15), chute: alea(.5, 1.1), tour: alea(-.3, .3) }))), palme);

  /* Arbres : palmiers au stipe annelé, feuillus à l'écorce moussue */
  im["pal/ecorce"].wrapS = im["pal/ecorce"].wrapT = T.RepeatWrapping; im["pal/ecorce"].repeat.set(2, 9);
  const ecorce = troue(new T.MeshStandardMaterial({ map: im["pal/ecorce"], bumpMap: im["pal/ecorce"], bumpScale: 4, roughness: .95 }), percer, "roc");
  const anneaux = garde(toile(256, 1024, (x, w, h) => { x.fillStyle = "#83705a"; x.fillRect(0, 0, w, h); for (let y = 0; y < h; y += 22) { x.fillStyle = `rgba(50,38,26,${alea(.35, .6)})`; x.fillRect(0, y, w, alea(4, 8)); x.fillStyle = "rgba(190,170,138,.25)"; x.fillRect(0, y + 9, w, 4); } for (let i = 0; i < 2600; i++) { x.fillStyle = `rgba(${alea() < .5 ? "40,32,22" : "180,165,135"},${alea(.08, .3)})`; x.fillRect(alea(w), alea(h), alea(1, 3), alea(4, 22)); } })); anneaux.wrapS = anneaux.wrapT = T.RepeatWrapping; anneaux.repeat.set(1, 2);
  const tronc = new T.CylinderGeometry(.2, .3, 11, 32, 50, true), p = tronc.attributes.position;
  for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i) + 5.5, z = p.getZ(i), a = Math.atan2(z, x), k = 1 + .05 * br(a * 3 + 20, y * 1.2) + .9 * Math.max(0, sin(a * 4 + 1)) * Math.exp(-y * 1.7); p.setXYZ(i, x * k + .12 * sin(y * .55), y - .1, z * k + .1 * cos(y * .45)); } tronc.computeVertexNormals();
  const pieds = [], pied = (r, c, x, z) => { if (pieds.some(q => Math.hypot(q[0] - x, q[1] - z) < r) || !libre(x, z, c) || eau(x, z, 1.3)) return null; const e = alea(.85, 1.2); pieds.push([x, z, e]); return [x, z, e, 1]; };
  const droit = m => { const e = new T.Matrix4(), o = new T.Object3D(); for (let i = 0; i < m.count; i++) { m.getMatrixAt(i, e); o.position.setFromMatrixPosition(e); o.rotation.set(0, i * 1.7, 0); o.scale.setScalar(pieds[m.userData.d + i][2]); o.updateMatrix(); m.setMatrixAt(i, o.matrix); } };
  const stipe = new T.CylinderGeometry(.13, .19, 5, 20, 20, true); stipe.translate(0, 2.4, 0); { const q = stipe.attributes.position; for (let i = 0; i < q.count; i++) { const y = q.getY(i); q.setX(i, q.getX(i) + .02 * y * y); } stipe.computeVertexNormals(); }
  const palmiers = place(7, k => pied(1, 1.6, [-1, 1, -1, 1, 1, -1, 1][k] * alea(W * .13, W * .44), alea(-D * .46, -D * .2)), stipe, troue(new T.MeshStandardMaterial({ map: anneaux, bumpMap: anneaux, bumpScale: 3, roughness: .9 }), percer, "roc")); palmiers.userData.d = 0; droit(palmiers); const np = pieds.length;
  const arbres = place(12, k => pied(1.15, 1.7, (k % 2 ? 1 : -1) * alea(W * .2, W * .47), alea(-D * .46, -D * .12)), tronc, ecorce); arbres.userData.d = np; droit(arbres);
  const houppe = (geo, mat, liste, ombre) => { const m = new T.InstancedMesh(geo, mat, liste.length), o = new T.Object3D(); liste.forEach(([x, y, z, ry, rz, s], i) => { o.position.set(x, y, z); o.rotation.set(0, ry, rz); o.scale.setScalar(s); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, new T.Color().setHSL(0, 0, alea(.6, 1))); }); m.castShadow = ombre; m.receiveShadow = true; m.frustumCulled = false; scene.add(m); };
  houppe(tete(22, 1.25), palme, pieds.slice(0, np).map(([x, z, e], i) => { const a = i * 1.7, f = .02 * 4.9 * 4.9 * e; return [x + cos(a) * f, haut(x, z) + 4.85 * e, z - sin(a) * f, i, 0, 1.15 * e]; }), true);
  const branche = bouquet(Array.from({ length: 11 }, (_, i) => { const s = (i + 1) / 11; return { o: V(s * 1.5, .25 * s - .35 * s * s, 0), a: (i % 2 ? 1 : -1) * alea(.4, 1.3), el: alea(-.6, .5), l: alea(.6, 1), w: alea(.55, .85), chute: alea(.3, .9), tour: alea(-.6, .6) }; }));
  houppe(branche, plante(0xa8b684, .012, .55, im.feuilles), pieds.slice(np).flatMap(([x, z]) => Array.from({ length: 11 }, () => { const a = alea(2 * PI), y = alea(2.9, 6.8); return [x + cos(a) * .15, haut(x, z) + y, z - sin(a) * .15, a, alea(-.1, .3), alea(.8, 1.35)]; })), false);      // pas d'ombre portée : une seule feuille y dessinerait un tatouage sur l'animal

  /* Le lac : eau sombre et feuilles de nénuphars */
  let bas = 9; for (let i = 0; i < 48; i++) bas = Math.min(bas, haut(mx + alea(-1, 1), mz + alea(-.5, .5))); const niveau = bas + W * .016;
  const lac = K.mare(mx, mz, rx * 1.16, rz * 1.4); lac.position.y = niveau; lac.material.bumpScale = .12;      // rides adoucies : la vitrine est petite
  const nen = new T.CylinderGeometry(1, 1, .02, 20, 1, false, .2, 5.9); const nm = new T.InstancedMesh(nen, troue(new T.MeshStandardMaterial({ color: 0x3c5428, roughness: .5 }), percer, "roc"), 26), o = new T.Object3D();
  for (let i = 0; i < 26; i++) { const a = alea(2 * PI), d = Math.sqrt(alea(.2, .62)); o.position.set(mx + cos(a) * rx * d, niveau + .006, mz + sin(a) * rz * d); o.rotation.set(0, alea(6), 0); o.scale.setScalar(alea(.07, .15)); o.updateMatrix(); nm.setMatrixAt(i, o.matrix); nm.setColorAt(i, new T.Color().setHSL(0, 0, alea(.65, 1))); } nm.receiveShadow = true; nm.frustumCulled = false; scene.add(nm);

  spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(5px)"; for (let i = 0; i < 230; i++) { x.fillStyle = `rgba(40,46,36,${alea(.1, .34)})`; x.beginPath(); x.ellipse(alea(w), alea(w), alea(8, 32), alea(4, 15), alea(6), 0, 7); x.fill(); } }));      // lumière tachetée
}
