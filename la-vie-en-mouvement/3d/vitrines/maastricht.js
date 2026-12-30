/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Maastricht (Pays-Bas), toute fin du Crétacé : une mer chaude et peu profonde, vue en coupe, sur un fond de craie. Unité : le mètre. La profondeur est réduite pour tenir dans la vitrine. */
import { X, Y, Z, geste, sin, PI } from "../outils.js";
import { bete as mosasaure } from "../especes3d/mosasaure.js";
import { bete as hoploscaphites } from "../especes3d/hoploscaphites.js";
import { coupe } from "./mer_coupe.js";

const MER = 7.7;

export const milieu = {
  large: 30, prof: 19.5, eau: true, regle: [5, "5 m"], brume: [0x7cc4c6, .0065], sol: [0xe2ddcc, 0xb9b5a2], relief: .03,
  cam: { r: 29, az: .02, el: .07, y: 5.8 }, echelle: ["humain", 1.75, "1,75 m", [12.4, 1.6]],
  decor: ["maastricht/fond", "solnhofen/sol"], fond: "maastricht/fond", terre: "solnhofen/sol", trame: [6, 4], modeles: [],
  lumiere: { ciel: 0xdff4f4, terre: 0x9a9a86, force: 1.35, contre: 0xd2f2f2, contreForce: 1.2, spot: 0xfff4de },
  animaux: { mosasaure: { p: [2, 4, -2.8], tour: [4.6, 2.2, .1] }, plioplatecarpus: { p: [-5.6, 3.5, 4.4], tour: [3.2, 1.4, -.16] }, allopleuron: { p: [6.2, 2.3, 5.4], tour: [2.4, 1.1, .2] },
    hoploscaphites: { p: [-1.6, 1.5, 7.6], tour: [.25, .12, .06] } },
};

export const betes = {
  mosasaure: { ...mosasaure, vue: [.75, .08, .98] },      // caméra plus basse : elle reste sous la surface
  hoploscaphites: { ...hoploscaphites, taille: .01 },      // sculptée en centimètres
  plioplatecarpus: { taille: 1, vit: 1, vue: [.75, .2, .98], bouge(m, t, a) {      // clic : de grands coups de ses larges palettes avant. Modèle sculpté gueule ouverte de 0,28
    const g = geste(a, 4.2), v = t * 1.9, b = d => .14 * sin(t * 1.1 - d) * (1 - g) + .42 * g * sin(a * 3.4 - d);
    m("torse", Y, .03 * sin(v + .5)); m("torse", Z, .04 * g * sin(a * 3.4 - 1.4)); m("cou", Y, .04 * sin(v + 1.2)); m("tete", Y, .06 * sin(v + 1.7) + .16 * g * sin(a * 1.7)); m("machoire", Z, .27 - .16 * g * Math.max(0, sin(a * 1.7 - .6)));
    for (let i = 1; i < 6; i++) m("queue" + i, Y, (.05 + .04 * i) * sin(v - i * .7));
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("avant" + c, X, s * (.06 + b(0))); m("avant" + c, Y, s * .5 * b(1.5)); m("avant2" + c, X, s * .6 * b(1.2)); m("arriere" + c, X, s * (.05 + .5 * b(1.8))); } } },
  allopleuron: { taille: 1, vit: 1, vue: [.7, .46, .88], bouge(m, t, a) {      // elle « vole » dans l'eau ; clic : grands battements et la tête qui se lève
    const g = geste(a, 4.4), b = (d, k) => k * (sin(t * 1.5 - d) * (1 - g) + 1.7 * g * sin(a * 3.2 - d));
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("avant1" + c, X, s * (.06 + b(0, .3))); m("avant2" + c, X, s * b(.7, .2)); m("avant1" + c, Y, s * b(1.5, .12)); m("arriere" + c, Y, s * .12 * sin(t * .8)); }
    m("cou", Z, .05 * sin(t * .6) + .16 * g); m("tete", Z, .04 * sin(t * .6 - .5) + .12 * g); m("tete", Y, .14 * sin(t * .45));
    m("machoire", Z, .27 - .15 * g * Math.max(0, sin(a * 1.6 - .5))); } },      // modèle sculpté bec ouvert de 0,28
};

export function decor(K) {
  const { W, D, place, plante, touffe, alea, br } = K;
  /* Herbiers : des plantes à fleurs marines à feuilles en ruban, par taches */
  const herbier = (x, z) => br(x * .2 + 7, z * .26 + 2) + (z < -D * .2 ? .1 : 0) > .55, ruban = touffe(8, 1, .03, [1.1, 1.5], .35);
  const seme = (n, a, b, c) => place(n, () => { const x = alea(-W * .48, W * .48), z = alea(-D * .48, D * .48); return herbier(x, z) && Math.hypot(x - 12.4, z - 1.6) > 1.2 ? [x, z, alea(a, b), 1, .02] : null; }, ruban, plante(c, .16, .7));
  seme(1500, .4, .75, 0x7fa35c); seme(700, .3, .55, 0x9db36a);
  coupe(K, MER, 0x6cc0c4, 0x57b7bd);
}
