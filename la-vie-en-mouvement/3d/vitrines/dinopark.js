/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Parc des dinosaures (Alberta, Canada), fin du Crétacé : une plaine côtière humide, au bord d'une rivière. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as parasaurolophus } from "../especes3d/parasaurolophus.js";

export const milieu = {
  large: 36, prof: 24.5, eau: false, regle: [5, "5 m"], brume: [0x9ba6a5, .0095], sol: [0xffffff, 0xbdb9aa],
  cam: { r: 34, az: .02, el: .125, y: 3.2 }, mare: [11, 8.6, 6.4, 3], echelle: ["humain", 1.75, "1,75 m", [-10.8, 6]],
  decor: ["dinopark/fond", "cr1/sol", "cr1/prele", "neo/branche", "rameau", "fronde", "ecorce"], fond: "dinopark/fond", terre: "cr1/sol", trame: [8, 5.4],
  lumiere: { ciel: 0xcfdce4, terre: 0x4c5040, force: 1, contre: 0xfff0d0, contreForce: .9, spot: 0xfff0d8 },
  animaux: { parasaurolophus: { p: [-8.4, 0, -2.8], cap: -.14 }, gorgosaurus: { p: [8, 0, -1.6], cap: PI + .16 }, centrosaurus: { p: [.4, 0, 4.6], cap: .16 } },
};
const demi = { parasaurolophus: 4, gorgosaurus: 3.6, centrosaurus: 2.3 };   // demi-longueurs, pour garder les corps dégagés

export const betes = {
  parasaurolophus,
  gorgosaurus: { taille: 1, appui: "arriere", vue: [.72, .08, .98], haut: .05, bouge(m, t, a) {      // clic : il avance la tête et ouvre la gueule ; modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 3.2), r = .012 * sin(t * 1.2), k = .014 * g * sin(a * 34);
    m("bassin", Z, .04 * g); m("torse", Z, r + .04 * g); m("cou1", Z, -r + .07 * g); m("cou2", Z, .02 * sin(t * .6) + .06 * g); m("cou1", Y, .07 * sin(t * .4) * (1 - g)); m("cou2", Y, .09 * sin(t * .4 - .3) * (1 - g));
    m("tete", Y, .15 * sin(t * .4 - .6) * (1 - g)); m("tete", Z, .04 * sin(t * .6) + .07 * g + k); m("machoire", Z, .305 - .50 * g + k);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .06 * sin(t * .8 - i * .6) + .09 * g * sin(a * 3 - i * .6)); m("queue" + i, Z, -.010 * g); }
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, Z, .06 * sin(t * 1.4 + s) + .12 * g); m("avantbras" + c, Z, .04 * sin(t * 1.4 - .5 + s) + .1 * g); } } },
  centrosaurus: { taille: 1, appui: true, vue: [.8, .1, 1], bouge(m, t, a) {      // clic : il baisse la tête et donne deux coups de corne ; modèle sculpté bec ouvert de 0,16
    const g = geste(a, 3.6), r = .008 * sin(t * 1.1), c = Math.max(0, sin(a * 2.8));
    m("torse", Z, r - .02 * g); m("cou1", Z, .02 * sin(t * .5) - .10 * g + .08 * g * c); m("cou2", Z, .02 * sin(t * .5 - .4) - .10 * g + .10 * g * c); m("tete", Z, .03 * sin(t * .5 - .8) - .10 * g + .24 * g * c);
    m("cou1", Y, .05 * sin(t * .4)); m("cou2", Y, .05 * sin(t * .4 - .3) + .06 * g * sin(a * 2.8)); m("tete", Y, .07 * sin(t * .4 - .6) + .10 * g * sin(a * 2.8)); m("machoire", Z, .165 - .06 * (1 - g) * Math.max(0, sin(t * 2.3)) * Math.max(0, sin(t * .22)));
    for (let i = 1; i < 4; i++) m("queue" + i, Y, .07 * sin(t * .9 - i * .7) + .06 * g * sin(a * 3 - i * .6)); } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, images: im, haut, place, plante, bouquet, touffe, roc, troue, percer, alea, br, toile, garde, spot } = K, [mx, mz, rx, rz] = M.mare;
  const vide = (x, z, r) => Object.entries(M.animaux).every(([n, a]) => { const c = cos(a.cap), s = -sin(a.cap), u = Math.max(-demi[n], Math.min(demi[n], (x - a.p[0]) * c + (z - a.p[2]) * s)); return Math.hypot(x - a.p[0] - u * c, z - a.p[2] - u * s) > r; });
  const eau = (x, z) => Math.hypot((x - mx) / rx, (z - mz) / rz), cherche = (r, ok = () => true) => { const x = alea(-W * .48, W * .48), z = alea(-D * .47, D * .47); return vide(x, z, r) && eau(x, z) > 1.15 && Math.hypot(x + 10.8, z - 6) > 1.7 && ok(x, z) ? [x, z] : null; };

  /* Fougères : par taches, hautes au fond */
  const fr = touffe(11, 1, .3, [.7, 1.15], 1.5), mf = plante(0xbccba4, .05, .7, im.fronde);
  place(150, () => { const q = cherche(2); return q && [...q, alea(.5, 1.1)]; }, fr, mf); place(120, () => { const q = cherche(2.6, (x, z) => z < -D * .2 || Math.abs(x) > W * .4); return q && [...q, alea(1, 1.9)]; }, fr, mf);
  /* Prêles au bord de l'eau */
  const pr = bouquet(Array.from({ length: 9 }, () => { const l = alea(.55, 1); return { o: V(alea(-.5, .5), 0, alea(-.5, .5)), a: alea(6.3), el: alea(1.42, 1.56), l, w: l * .3, chute: .05 }; }));
  place(85, () => { const a = alea(2 * PI), d = alea(.9, 1.3), x = mx + cos(a) * rx * d, z = mz + sin(a) * rz * d; return sin(a) < .5 && vide(x, z, 2) && x < W * .47 && z < D * .46 ? [x, z, alea(.7, 1.5)] : null; }, pr, plante(0xc4d2a8, .03, .6, im["cr1/prele"]));
  /* Plantes à fleurs : arbustes à feuilles larges */
  const bu = bouquet(Array.from({ length: 24 }, () => { const a = alea(2 * PI), r = alea(.35); return { o: V(cos(a) * r, alea(.35), sin(a) * r), a, el: alea(.25, 1.35), l: alea(.65, 1.05), w: alea(.65, .95), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
  place(34, () => { const q = cherche(3, (x, z) => z < -D * .16 || Math.abs(x) > W * .4); return q && [...q, alea(1, 1.9)]; }, bu, plante(0x7f8f68, .03, .75, im["neo/branche"]));

  /* Conifères */
  im.ecorce.wrapS = im.ecorce.wrapT = T.RepeatWrapping; im.ecorce.repeat.set(2, 9); const me = troue(new T.MeshStandardMaterial({ map: im.ecorce, bumpMap: im.ecorce, bumpScale: 6, roughness: .95, color: 0xd0c8ba }), percer, "roc");
  const tronc = new T.CylinderGeometry(.3, .46, 22, 36, 60, true); { const p = tronc.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i) + 11, z = p.getZ(i), a = Math.atan2(z, x), k = 1 + .04 * sin(a * 9 + sin(y * .5)) + (.5 + .7 * Math.max(0, sin(a * 5 + 1))) * Math.exp(-y * 1.1) * 1.1 + .05 * br(a * 4 + 20, y * 1.4); p.setXYZ(i, x * k, y - .15, z * k); } tronc.computeVertexNormals(); }
  const pieds = []; place(20, k => { const x = (k % 2 ? 1 : -1) * alea(W * .14, W * .47), z = alea(-D * .47, -D * .2); if (pieds.some(p => Math.hypot(p[0] - x, p[1] - z) < 2.2) || !vide(x, z, 2.8)) return null; const e = alea(.7, 1.4); pieds.push([x, z, e]); return [x, z, e]; }, tronc, me);
  const rameaux = bouquet(Array.from({ length: 30 }, (_, i) => { const a = i % 6 * PI / 3 + (i % 5) * .05, k = Math.floor(i / 6), s = k / 4, d = .3 + 1.7 * s; return { o: V(cos(a) * d, -.35 * s * s, sin(a) * d), a: a + (s === 1 ? 0 : (k % 2 ? 1 : -1) * alea(.35, .95)), el: alea(-.9, -.1), l: alea(.9, 1.4), w: alea(.5, .75), chute: alea(.3, .8), tour: alea(-.5, .5), pend: true }; }));
  { const n = pieds.length * 9, m = new T.InstancedMesh(rameaux, plante(0xaebd8a, .01, .75, im.rameau), n), o = new T.Object3D(); for (let i = 0; i < n; i++) { const [x, z] = pieds[i % pieds.length], j = Math.floor(i / pieds.length); o.position.set(x, haut(x, z) + 5 + j * 1.3 + alea(-.4, .4), z); o.rotation.set(0, alea(6.3), 0); o.scale.setScalar(alea(.85, 1.3)); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, new T.Color().setHSL(0, 0, alea(.55, 1))); } m.castShadow = m.receiveShadow = true; m.frustumCulled = false; scene.add(m); }
  { const c = troue(new T.MeshStandardMaterial({ color: 0x7a624a, roughness: .95 }), percer, "roc"), b = new T.Mesh(new T.CylinderGeometry(.34, .46, 6.5, 28), [me, c, c]); b.position.set(-11, haut(-11, 10.4) + .3, 10.4); b.rotation.set(0, -.12, PI / 2 + .01); b.castShadow = b.receiveShadow = true; scene.add(b); }      // tronc couché
  place(20, k => { const q = cherche(2, (x, z) => z < 2 || Math.abs(x) > W * .3); return q && [...q, k < 4 ? alea(.5, .9) : alea(.12, .35), .7, .05]; }, roc.geometry, roc.material);

  /* Un bras de la rivière */
  { const e = K.mare(mx, mz, rx * 1.25, rz * 1.25); e.position.y += W * .008; e.material.bumpScale = .35; }
  spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(6px)"; for (let i = 0; i < 150; i++) { x.fillStyle = `rgba(44,52,48,${alea(.1, .3)})`; x.beginPath(); x.ellipse(alea(w), alea(w), alea(8, 34), alea(4, 15), alea(6), 0, 7); x.fill(); } }));      // lumière tachetée
}
