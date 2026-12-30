/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Trias moyen, mer peu profonde d'Allemagne : Nothosaurus (Bayreuth) et Ceratites (Gottwollshausen). Unité : le mètre. */
import { X, Y, Z, geste, sin, cos } from "../outils.js";
import { bete as ceratites } from "../especes3d/ceratites.js";
import { crinoide } from "./mer_commun.js";

export const milieu = {
  large: 9, prof: 6, eau: true, regle: [1, "1 m"], brume: [0x4fa6ac, .022], sol: [0xffffff, 0xd2c8aa], relief: .035,
  cam: { r: 7.9, az: .02, el: .12, y: 1.42 }, echelle: ["humain", 1.75, "1,75 m", [-2.5, -1.35]],
  decor: ["alice/fond", "alice/sol", "sil/bras"], fond: "alice/fond", terre: "alice/sol", trame: [4, 2.7], modeles: ["rocher"],
  lumiere: { ciel: 0xdcf4f2, terre: 0x8a8060, force: 1.3, contre: 0xb8f0ea, contreForce: 1.4, spot: 0xfff4da },
  animaux: { nothosaurus: { p: [.3, 1.6, .1], tour: [1.3, .6, .13] },
    ceratites: { p: [1.9, .55, 2.05], tour: [.3, .1, .05], copies: [{ p: [-.75, .16, .1], ph: 1.7, k: .8 }, { p: [.8, .3, -.5], ph: 3.3, k: .9 }, { p: [-3.4, .1, -.3], ph: 4.6, k: .7 }] } },
};

export const betes = {
  ceratites: { ...ceratites, taille: .01 },      // sculptée en centimètres
  nothosaurus: { taille: 1, vue: [.7, .16, .95], vit: 1, bouge(m, t, a) {      // il rame avec ses pattes avant ; clic : le cou balaie l'eau, puis il claque deux fois des mâchoires. Modèle sculpté gueule ouverte de 0,27
    const g = geste(a, 4.4), v = t * 1.7, k = g * Math.max(0, sin(a * 2.9 - 1.5));
    m("torse", Y, .03 * sin(v + .6)); for (let i = 1; i < 4; i++) { m("cou" + i, Y, .045 * sin(t * .6 - i * .5) * (1 - g) + .15 * g * sin(a * 2 - i * .35)); m("cou" + i, Z, .02 * sin(t * .7 - i * .6)); }
    m("tete", Y, .07 * sin(t * .6 - 2) + .12 * g * sin(a * 2 - 1.5)); m("tete", Z, .1 * k); m("machoire", Z, .25 - .3 * k);
    for (let i = 1; i < 6; i++) m("queue" + i, Y, (.04 + .035 * i) * (1 + .5 * g) * sin(v - i * .7));
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { const b = d => sin(v - d) * (1 + .5 * g); m("avant" + c, X, s * (.08 + .22 * b(0))); m("avant" + c, Y, s * .2 * b(1.4)); m("avant2" + c, X, s * .16 * b(.7)); m("avant3" + c, X, s * .14 * b(1.2)); m("arriere" + c, Y, s * .12 * b(2.4)); m("arriere2" + c, X, s * .1 * b(3)); m("arriere3" + c, X, s * .1 * b(3.5)); }
  } },
};

export function decor(K) {
  const { T, W, D, images: im, place, plante, troue, percer, alea, libre, bord, algue, roc } = K; roc.material.color.setRGB(1.6, 1.5, 1.2);
  place(34, k => { const q = bord(.9)(); return q && (k > 8 || q[1] < -.6) && [q[0], q[1], k < 9 ? alea(.25, .5) : alea(.04, .18), .75, .01]; }, roc.geometry, roc.material);
  /* Encrinus, le lys de mer du Muschelkalk : environ 40 à 60 cm ici, bras serrés en épi */
  const pres = C => () => { const c = C[alea(C.length) | 0], x = c[0] + alea(-.75, .75), z = c[1] + alea(-.5, .5); return Math.abs(x) < W * .47 && Math.abs(z) < D * .47 && libre(x, z, .5) ? [x, z, alea(.35, .62)] : null; };
  place(60, pres([[-3.6, -2.2], [-.8, -2.4], [2.6, -2.1], [3.7, -.6]]), crinoide(K, 12, 1.35), plante(0xffe2b8, .02, .7, im["sil/bras"]));
  place(24, pres([[-3.7, 1.6], [3.6, 1.7]]), crinoide(K, 10, 1.3), plante(0xf2c090, .02, .7, im["sil/bras"]));
  const tige = new T.CylinderGeometry(.1, .1, .16, 10); place(420, () => { const q = bord(.2)(); return q && [q[0], q[1], alea(.05, .1), 1, -.004]; }, tige, troue(new T.MeshStandardMaterial({ color: 0xf0e4c6, roughness: .8 }), percer, "roc"), false);      // articles de tiges d'Encrinus
  place(18, () => { const q = bord(.6)(); return q && [q[0], q[1], alea(.12, .3)]; }, algue(), plante(0x6b8a50, .1));
}
