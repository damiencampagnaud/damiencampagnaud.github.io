/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin, cos } from "../outils.js";
import { bete as isotelus } from "../especes3d/isotelus.js";
import { bete as arandaspis } from "../especes3d/arandaspis.js";

/* Ordovicien, mers chaudes : cratère de Decorah, avec Isotelus (Churchill), Arandaspis et Cyrtodonta (Alice Springs). Unité : le décimètre. Eau calme et peu salée : ni coraux ni crinoïdes, seulement des algues, des voiles de microbes et les blocs du cratère */
export const milieu = {
  large: 56, prof: 37, eau: true, regle: [10, "1 m"], brume: [0x2f6a60, .0085], sol: [0xffffff, 0xc4c8b0],
  cam: { r: 57, az: .02, el: .18, y: 5.4 }, echelle: ["humain", 17.5, "1,75 m", [12.5, -12]],
  decor: ["ord/fond", "ord/sol", "ord/algue"], fond: "ord/fond", terre: "ord/sol", trame: [4, 2.7], modeles: ["rocher"],
  lumiere: { ciel: 0xcfeade, terre: 0x5a5a3c, force: 1.25, contre: 0x9fe6cf, contreForce: 1.4, spot: 0xfff2d8 },
  animaux: { pentecopterus: { p: [1, 8.5, 2], tour: [8.5, 2.4, .1] },
    ceratiocaris: { p: [1, .9, 2], tour: [1.1, .8, .05] }, iowagnathus: { p: [1, 4.8, 2], tour: [13, 5.5, -.09] },
    isotelus: { p: [14, 0, 7.5], cap: 2.75, plat: 4.2 }, arandaspis: { p: [-10, 3.2, 11], tour: [3.4, 1.4, .13] }, cyrtodonta: { p: [-4.5, -.085, 14.5], cap: .5 } },      // même x et z que Pentecopterus : le décor semé autour de lui ne bouge pas
};

export const betes = {
  isotelus: { ...isotelus, taille: 1 }, arandaspis: { ...arandaspis, taille: .1 },
  cyrtodonta: { taille: .1, vue: [.7, .3, 1.15], haut: .1, bouge(m, t, a) {      // au clic : la coquille se balance et s'enfonce dans le sable, puis remonte
    const g = geste(a, 4.6), r = sin(a * 5), o = .05 + .03 * sin(t * .8) + g * .1 * Math.max(0, r);
    m("sol", Z, -.024 * g); m("corps", Z, -.32 + .2 * g * r); m("valve_G", X, o); m("valve_D", X, -o); } },
  /* Conodonte géant : nage d'anguille ; clic : une forte ondulation, tête relevée, lèvre ouverte sur les pièces de la bouche */
  iowagnathus: { taille: 10, vue: [.75, .22, .9], vit: 1, bouge(m, t, a) {
    const g = geste(a, 3.8), v = t * 3.2;
    for (let i = 0; i < 7; i++) m("corps" + i, Y, (.05 + .035 * i) * (1 + .9 * g) * sin(v - i * .85 + 4 * g));
    m("tete", Y, -.05 * sin(v)); m("tete", Z, .3 * g); m("levre", Z, -.75 * g * Math.abs(sin(a * 2.6))); } },
  /* Groupe de neuf petits crustacés, à l'échelle vraie ; clic : coups de queue, les uns après les autres */
  ceratiocaris: { taille: .1, vue: [.7, .2, .8], vit: 1, bouge(m, t, a) {
    for (let i = 0; i < 9; i++) { const g = geste(a - i * .09, 3), v = t * 1.1 + i * 2.1, q = g * Math.abs(sin((a - i * .09) * 5));
      m("corps_" + i, Z, .07 * sin(v) + .22 * g); m("corps_" + i, Y, .1 * sin(v * .6) + .25 * g * sin(i * 2));
      m("abd1_" + i, Z, .06 * sin(v + 1) + .5 * q); m("abd2_" + i, Z, .08 * sin(v + .5) + .7 * q); m("telson_" + i, Z, .3 * q);
      for (let k = 1; k < 4; k++) m("pattes" + k + "_" + i, Z, .3 * sin(t * 7 - k * .9 + i));
      m("nage1_" + i, Z, (.3 + .25 * q) * sin(t * 7 - 3.6 + i)); m("nage2_" + i, Z, (.3 + .25 * q) * sin(t * 7 - 4.5 + i)); } } },
  pentecopterus: { taille: 10, vue: [.6, .4, 1], vit: 1, bouge(m, t, a) {
    const g = geste(a, 3.8), o = geste(a, 1.7), f = geste(a - 1, 2.7);      // o : les pattes s'écartent ; f : elles se referment d'un coup sous la tête
    for (let i = 1; i < 6; i++) m("corps" + i, Z, (.035 + .012 * i) * sin(t * 1.9 - i * .7) + .07 * g);      // l'abdomen ondule de haut en bas
    m("corps0", Z, .03 * sin(t * 1.9 + .6) + .1 * g);
    for (const [c, s] of [["_G", -1], ["_D", 1]]) {      // s : sens qui referme vers le milieu
      const r = sin(t * 1.9); m("rame1" + c, Y, -s * .3 * r); m("rame2" + c, Y, -s * .22 * sin(t * 1.9 - .6)); m("rame2" + c, X, s * .28 * cos(t * 1.9));
      ["a", "c", "d"].forEach((p, i) => { m(p + "1" + c, Y, s * (.06 * sin(t * 1.1 + i) - .2 * o + .4 * f)); m(p + "2" + c, Z, .1 * sin(t * 1.3 + i * 1.4)); });
      m("b1" + c, Y, s * (.05 * sin(t * .8) - .5 * o + .36 * f)); m("b1" + c, Z, .06 * sin(t * .9) + .4 * o - .22 * f); m("b2" + c, Y, s * (.06 * sin(t * .8 - .5) - .35 * o + .52 * f)); } } },
};

export function decor({ T, V, W, D, images, place, plante, bouquet, piece, troue, percer, alea, libre, bord }) {
  const roc = piece("rocher"), fond = () => { const x = alea(-W * .47, W * .47), z = alea(-D * .46, -D * .22); return [x, z]; };
  place(15, k => { const [x, z] = fond(); return Math.abs(x) > W * .12 && [x, z, alea(1.6, 4.6), alea(.6, 1), .8]; }, roc.geometry, roc.material);      // la brèche au pied du bord du cratère
  place(26, () => { const q = bord(5)(); return q && [q[0], q[1], alea(.25, 1), .7, .1]; }, roc.geometry, roc.material);
  /* Coussins de microbes : dômes bas, couverts du même voile vert que le fond */
  const dome = new T.SphereGeometry(1, 36, 14, 0, 7, 0, 1.6), p = dome.attributes.position, uv = dome.attributes.uv; for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), a = Math.atan2(z, x), r = 1 + .09 * sin(a * 3 + 1) + .05 * sin(a * 7); p.setXYZ(i, x * r, p.getY(i) * .42, z * r); uv.setXY(i, x * .3, z * .3); } dome.computeVertexNormals();
  place(22, () => { const q = bord(5)(); return q && [q[0], q[1], alea(.6, 2.1), alea(.7, 1.2), .1]; }, dome, troue(new T.MeshStandardMaterial({ map: images["ord/sol"], bumpMap: images["ord/sol"], bumpScale: 3, color: 0xa9bd74, roughness: .9 }), percer, "roc"));
  /* Algues : petits bouquets de thalles fourchus */
  const al = bouquet(Array.from({ length: 9 }, (_, i) => ({ o: V(alea(-.12, .12), 0, alea(-.12, .12)), a: i * .7 + alea(-.3, .3), el: alea(1.05, 1.5), l: alea(.6, 1.1), w: alea(.34, .5), chute: alea(-.1, .5), tour: alea(-.8, .8) }))), im = images["ord/algue"];
  const pres = n => { const C = Array.from({ length: n }, () => bord(5)() || [W * .4, -D * .3]); return () => { const c = C[alea(n) | 0], x = c[0] + alea(-3, 3), z = c[1] + alea(-2, 2); return Math.abs(x) < W * .47 && Math.abs(z) < D * .47 && libre(x, z, 4) ? [x, z, alea(1.2, 3.6)] : null; }; };      // en touffes, pas en semis
  place(110, pres(13), al, plante(0xc9d6a0, .1, .6, im)); place(50, pres(8), al, plante(0xd8b27a, .1, .6, im));
}
