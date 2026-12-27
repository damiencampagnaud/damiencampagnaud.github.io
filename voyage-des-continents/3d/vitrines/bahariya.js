/* Bahariya (Égypte), milieu du Crétacé : une côte plate, des chenaux et des fourrés de fougères. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as spinosaurus } from "../especes3d/spinosaurus.js";

export const milieu = {
  large: 58, prof: 39, eau: false, regle: [10, "10 m"], brume: [0xc3bfae, .0052], sol: [0xf4eee2, 0xbdb6a6],
  cam: { r: 55, az: .02, el: .13, y: 4.6 }, mare: [-6, 14.4, 21, 4.6], echelle: ["humain", 1.75, "1,75 m", [20.5, 14.5]],
  decor: ["bahariya/fond", "bahariya/sol", "bahariya/weichselia", "bahariya/nelumbites", "neo/branche"], fond: "bahariya/fond", terre: "bahariya/sol", trame: [11, 7.4],
  lumiere: { ciel: 0xd4dfe4, terre: 0x6a5f4c, force: 1, contre: 0xffe0b0, contreForce: 1.1, spot: 0xfff0d8 },
  animaux: { spinosaurus: { p: [-13, -.05, 3.8], cap: .16 }, paralititan: { p: [1.5, 0, -9], cap: .1 }, carcharodontosaurus: { p: [13.2, 0, 3.8], cap: PI + .2 } },
};
const demi = { spinosaurus: 6, paralititan: 11, carcharodontosaurus: 5.4 };   // demi-longueurs, pour garder les corps dégagés

export const betes = {
  spinosaurus,
  paralititan: { taille: 1, appui: true, vue: [.76, .06, .98], haut: .05, bouge(m, t, a) {      // au clic : il baisse son long cou, puis le relève ; modèle sculpté gueule ouverte de 0,22
    const g = geste(a, 5.6), r = .02 * sin(t * .35);
    m("torse", Z, .004 * sin(t * .8)); for (const [i, k] of [[1, .36], [2, .38], [3, .30], [4, .08]]) { m("cou" + i, Z, r - k * g); m("cou" + i, Y, .04 * sin(t * .27 - i * .35)); }
    m("tete", Z, .05 * sin(t * .5) + .12 * g); m("tete", Y, .12 * sin(t * .4)); m("machoire", Z, .22 - .14 * g * Math.max(0, sin(a * 5)));
    for (let i = 1; i < 5; i++) m("queue" + i, Y, .055 * sin(t * .55 - i * .6) + .06 * g * sin(a * 1.8 - i * .6));
  } },
  carcharodontosaurus: { taille: 1, appui: "arriere", vue: [.72, .08, .98], haut: .05, bouge(m, t, a) {      // au clic : il ouvre grand la gueule ; modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 3.4), r = .012 * sin(t * 1.15), k = .016 * g * sin(a * 32);
    m("bassin", Z, .05 * g); m("torse", Z, r + .04 * g); m("cou1", Z, -r + .08 * g); m("cou2", Z, .02 * sin(t * .55) + .06 * g); m("cou1", Y, .07 * sin(t * .37) * (1 - g)); m("cou2", Y, .08 * sin(t * .37 - .3) * (1 - g));
    m("tete", Y, .15 * sin(t * .37 - .6) * (1 - g)); m("tete", Z, .04 * sin(t * .55) + .06 * g + k); m("machoire", Z, .305 - .58 * g + k);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .055 * sin(t * .75 - i * .6) + .08 * g * sin(a * 2.8 - i * .6)); m("queue" + i, Z, -.012 * g); }
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, Z, .05 * sin(t * 1.3 + s) + .14 * g); m("avantbras" + c, Z, .04 * sin(t * 1.3 - .5 + s) + .1 * g); m("main" + c, Z, .06 * sin(t * 1.3 - 1 + s) - .15 * g); }
  } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, images: im, place, plante, bouquet, touffe, roc, alea, br } = K, [mx, mz, rx, rz] = M.mare;
  const vide = (x, z, r) => Object.entries(M.animaux).every(([n, a]) => { const c = cos(a.cap), s = -sin(a.cap), u = Math.max(-demi[n], Math.min(demi[n], (x - a.p[0]) * c + (z - a.p[2]) * s)); return Math.hypot(x - a.p[0] - u * c, z - a.p[2] - u * s) > r; });
  const eau = (x, z) => Math.hypot((x - mx) / rx, (z - mz) / rz), humain = (x, z) => Math.hypot(x - 20.5, z - 14.5) > 2.4;
  const cherche = (r, ok = () => true) => { const x = alea(-W * .48, W * .48), z = alea(-D * .47, D * .47); return vide(x, z, r) && eau(x, z) > 1.12 && humain(x, z) && ok(x, z) ? [x, z] : null; };

  /* Weichselia : la fougère dominante, en fourrés sur les bancs de vase */
  const fourre = (x, z) => br(x * .13 + 12, z * .17 + 3) + (z < -D * .3 ? .25 : 0) + (Math.abs(x) > W * .4 ? .2 : 0) > .62, w = plante(0xc6cfae, .02, .75, im["bahariya/weichselia"]);
  const grande = touffe(13, 1.5, .62, [.55, 1.3], 1.15), petite = touffe(9, 1, .45, [.5, 1.25], 1.1);
  place(230, () => { const q = cherche(3.4, fourre); return q && [...q, q[1] > 6 ? alea(.6, .9) : alea(.9, 1.5)]; }, grande, w);
  place(200, () => { const q = cherche(2.6, fourre); return q && [...q, alea(.45, .95)]; }, petite, w);

  /* Plantes à fleurs : arbustes bas à feuilles larges (feuillage seul, sans fleur montrée) */
  const bu = bouquet(Array.from({ length: 22 }, () => { const a = alea(2 * PI), r = alea(.35); return { o: V(cos(a) * r, alea(.3), sin(a) * r), a, el: alea(.3, 1.35), l: alea(.65, 1.05), w: alea(.6, .9), chute: alea(.2, .7), tour: alea(-.7, .7) }; }));
  place(34, () => { const q = cherche(4, (x, z) => z < -D * .22 || Math.abs(x) > W * .37); return q && [...q, alea(1, 1.8)]; }, bu, plante(0x84936a, .02, .75, im["neo/branche"]));

  place(22, k => { const q = cherche(2.4); return q && [...q, k < 4 ? alea(.6, 1) : alea(.12, .4), .6, .06]; }, roc.geometry, roc.material);

  /* Le chenal, et des feuilles rondes flottantes de type nénuphar (Nelumbites) */
  const e = K.mare(mx, mz, rx * 1.12, rz * 1.12, 0x39443c); e.position.y += .5; e.material.bumpScale = .35;
  const f = new T.PlaneGeometry(1, 1); f.rotateX(-PI / 2); f.setAttribute("color", new T.Float32BufferAttribute(new Float32Array(f.attributes.position.count * 3).fill(1), 3));
  const feuilles = new T.InstancedMesh(f, plante(0xc2cda6, 0, .5, im["bahariya/nelumbites"]), 110), o = new T.Object3D(), pris = [];
  for (let i = 0, essais = 0; i < 110 && essais < 6000; essais++) { const g = [[-20, 15.2], [-9, 16.6], [3.5, 15.6], [-14.5, 12.8]][i % 4], x = g[0] + alea(-3, 3), z = g[1] + alea(-1.3, 1.3), r = alea(.5, 1.05); if (eau(x, z) > .84 || pris.some(p => Math.hypot(p[0] - x, p[1] - z) < (p[2] + r) * .47)) { if (essais % 40 === 39) i++; continue; }
    pris.push([x, z, r]); o.position.set(x, e.position.y + .025, z); o.rotation.y = alea(6.3); o.scale.setScalar(r); o.updateMatrix(); feuilles.setMatrixAt(pris.length - 1, o.matrix); feuilles.setColorAt(pris.length - 1, new T.Color().setHSL(0, 0, alea(.7, 1))); i++; }
  feuilles.count = pris.length; feuilles.receiveShadow = true; feuilles.frustumCulled = false; scene.add(feuilles);
}
