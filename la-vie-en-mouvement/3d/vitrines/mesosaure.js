/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Permien, mer intérieure du Gondwana : une mer fermée et très salée, entre le Brésil (Irati) et l'Afrique du Sud (Whitehill). Unité : le mètre.
   Les grandes colonnes sont des stromatolites, construits par des microbes : au Brésil, ils dépassent 3 m de haut, 7 m de long et 1 m de large. */
import { X, Y, Z, geste, sin, cos } from "../outils.js";
import { trouble } from "./mer_commun.js";

const RECIFS = [[-2.15, -1.05, .75, .42, 2.9, .5], [-.75, -1.6, .8, .4, 3.25, .35], [1.1, -1.55, .95, .42, 3.05, .45], [2.45, -.85, .5, .36, 2.5, .6], [-2.6, .55, .3, .26, .75, .4], [2.6, .75, .26, .22, .55, .5]];      // x, z, demi-longueur, demi-largeur, hauteur, cap

export const milieu = {
  large: 6, prof: 4, eau: true, regle: [.5, "50 cm"], brume: [0x8f9c6a, .06], sol: [0xfff6d8, 0xc4bc9c], relief: .02,
  cam: { r: 5, az: .02, el: .1, y: .98 }, echelle: ["humain", 1.75, "1,75 m", [1.65, -.45]],
  decor: ["ellesmere/fond", "wheeler/sol", "sterkfontein/dolomie"], fond: "ellesmere/fond", terre: "wheeler/sol", trame: [3, 2], modeles: ["rocher"],
  lumiere: { ciel: 0xe6ecc8, terre: 0x5a5a40, force: 1.35, contre: 0xf0e49a, contreForce: 1.5, spot: 0xfff2d0 },
  animaux: { mesosaurus: { p: [-.25, .85, 1], tour: [.6, .22, .2], copies: [{ p: [.04, -.07, .17], ph: -.1, k: .136 }] },
    palaeoniscum: { p: [-.05, 1.6, -.2], tour: [.95, .25, -.14], copies: [[-.3, .12, .1, -.12], [-.05, -.13, .16, .22], [.12, .15, -.12, -.3], [-.22, -.05, -.16, .42], [.2, .02, .2, -.5], [.05, .24, .05, .1]].map(([x, y, z, ph]) => ({ p: [x, y, z], ph, k: .86 + .12 * sin(ph * 40) })) },
    notocaris: { p: [.62, .0016, 1.2], cap: .5, plat: .12, copies: [[-.055, -.03, 2.2], [.06, -.035, 4], [-.03, .045, 1.1], [.075, .03, 5.4], [-.1, .015, .2], [-1.3, -.2, 2.6], [-1.24, -.24, .7], [.9, -.6, 3.3]].map(([x, z, cap], i) => ({ p: [x, 0, z], cap, ph: .3 + i * .11, k: .8 + .05 * (i % 4) })) } },
};

export const betes = {
  mesosaurus: { taille: .25, vue: [.7, .2, .95], vit: 1, bouge(m, t, a) {      // il nage avec la queue et les pattes arrière ; clic : un virage de tête, puis il happe entre ses dents fines. Modèle sculpté gueule ouverte de 0,21
    const g = geste(a, 4.2), v = t * 2.6, k = g * Math.max(0, sin(a * 3.1 - 1.4));
    m("torse", Y, .04 * sin(v + .6)); for (let i = 1; i < 4; i++) { m("cou" + i, Y, .05 * sin(v * .4 - i * .5) * (1 - g) + .16 * g * sin(a * 2.1 - i * .35)); m("cou" + i, Z, .02 * sin(t * .8 - i * .6)); }
    m("tete", Y, .08 * sin(v * .4 - 2) + .14 * g * sin(a * 2.1 - 1.5)); m("tete", Z, .1 * k); m("machoire", Z, .2 - .3 * k);
    for (let i = 1; i < 6; i++) m("queue" + i, Y, (.06 + .045 * i) * (1 + .4 * g) * sin(v - i * .75));
    for (const [c, s, d] of [["_G", 1, 0], ["_D", -1, 3.14]]) { const b = q => sin(v * .8 - d - q); m("arriere" + c, Y, s * .24 * b(0)); m("arriere2" + c, Y, s * .16 * b(.7)); m("arriere3" + c, X, s * .2 * b(1.3)); m("avant" + c, X, s * (.06 + .07 * sin(t * 1.1))); m("avant" + c, Y, s * .07 * sin(t * 1.1 + 1)); }
  } },
  palaeoniscum: { taille: .01, vue: [.85, .12, .95], vit: 1, bouge(m, t, a) {      // sculpté en centimètres ; clic : une accélération, la gueule s'ouvre
    const g = geste(a, 2.8), v = t * 4.6, k = Math.abs(cos(a * 3.1));
    m("tete", Y, .03 * sin(v + .8)); for (let i = 1; i < 6; i++) m("queue" + i, Y, (.03 + .035 * i) * (1 + .5 * g) * sin(v - i * .75));
    m("tete", Z, .08 * g * (1 - k)); m("machoire", Z, -.03 - .025 * sin(t * 1.6) - .37 * g * (1 - k));
    for (const [c, s] of [["_G", -1], ["_D", 1]]) { m("nageoire" + c, X, s * (.12 * sin(t * 1.5) - .22 * g)); m("nageoire" + c, Y, s * .08 * sin(t * 1.5 + 1)); } } },
  notocaris: { taille: .01, vue: [.75, .4, 1], bouge(m, t, a) {      // sculpté en centimètres ; clic : il lève ses antennes, puis donne des coups de queue
    const g = geste(a, 3.4), q = g * Math.max(0, sin(a * 5 - 3.4));
    m("corps", Z, .02 * sin(t * 1.3) + .05 * g); m("abd1", Z, .02 * sin(t * 1.3 + 1) + .22 * q); m("abd2", Z, .03 * sin(t * 1.3 + .5) + .38 * q); m("queue", Z, .4 * q);
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("antenne" + c, Y, s * (.14 * sin(t * .9 + s) + .25 * g * sin(a * 3))); m("antenne2" + c, Y, s * .16 * sin(t * .9 - .8 + s)); m("antenne" + c, Z, .1 * sin(t * .7 + s) + .2 * g); m("antennule" + c, Y, s * .16 * sin(t * 1.4 + s)); m("pattes1" + c, Z, .1 * sin(t * 3 + s)); m("pattes2" + c, Z, .1 * sin(t * 3 - 1 + s)); } } },
};

export function decor(K) {
  const { T, W, D, scene, images: im, lus, haut, place, troue, percer, alea, bord, relief, roc } = K, dol = im["sterkfontein/dolomie"]; dol.wrapS = dol.wrapT = T.RepeatWrapping; roc.material.color.set(0x9a9a80);
  lus.mesosaurus.traverse(o => { if (o.isMesh) o.material.color.multiplyScalar(1.7); });      // il ressort mieux dans cette eau trouble
  /* Stromatolites : des murs et des colonnes feuilletés, plus larges à chaque reprise de la croissance */
  const mat = troue(new T.MeshStandardMaterial({ map: dol, bumpMap: dol, bumpScale: 5, color: new T.Color(.6, .68, .6), roughness: .95 }), percer, "roc");
  RECIFS.forEach(([x, z, a, b, h, cap], n) => { const N = 72, L = 90, g = new T.CylinderGeometry(1, 1, 1, N, L, true), p = g.attributes.position, uv = g.attributes.uv;
    for (let i = 0; i < p.count; i++) { const u = p.getY(i) + .5, q = Math.atan2(p.getZ(i), p.getX(i)), C = cos(q), S = sin(q), y = u * h, dome = Math.sqrt(Math.max(0, 1 - Math.pow(u, 7))), k = (.8 + .16 * u + .5 * (relief(n * 9 + 3, y * 1.9) - .5) + .035 * sin(y * 21 + n) + .55 * (relief(C * 1.7 + n * 7, S * 1.7 + y * .9) - .5)) * dome;
      p.setXYZ(i, C * a * k, y * (.97 + .06 * relief(C + n, S + 3)), S * b * k); uv.setXY(i, (q / 6.283 + .5) * Math.max(1, Math.round((a + b) * 2.4)), y * 1.15); }
    g.computeVertexNormals(); const m = new T.Mesh(g, mat); m.position.set(x, haut(x, z) - .04, z); m.rotation.y = cap; m.castShadow = m.receiveShadow = true; scene.add(m); });
  const hors = r => { const q = bord(r)(); return q && RECIFS.every(R => Math.hypot(q[0] - R[0], q[1] - R[1]) > R[2]) ? q : null; };
  /* Petits dômes de microbes, et débris */
  const dome = new T.SphereGeometry(1, 40, 16, 0, 7, 0, 1.6), d = dome.attributes.position, uv = dome.attributes.uv; for (let i = 0; i < d.count; i++) { const x = d.getX(i), y = d.getY(i), z = d.getZ(i), r = 1 + .3 * (relief(x * 2 + 4, z * 2) - .5); d.setXYZ(i, x * r, y * .55, z * r); uv.setXY(i, Math.atan2(z, x) / 3.1416, y * .5); } dome.computeVertexNormals();
  place(26, () => { const q = hors(.55); return q && [q[0], q[1], alea(.07, .24), alea(.8, 1.3), .02]; }, dome, mat);
  place(40, () => { const q = hors(.35); return q && [q[0], q[1], alea(.012, .06), .6, .006]; }, roc.geometry, roc.material);
}
