/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Wadi al-Hitan (Égypte), Éocène : une mer côtière chaude et peu profonde, vue en coupe. Unité : le mètre. La profondeur est réduite pour tenir dans la vitrine. */
import { X, Y, Z, geste, sin } from "../outils.js";
import { coupe } from "./mer_coupe.js";

const MER = 8.4;

export const milieu = {
  large: 32, prof: 20.8, eau: true, regle: [5, "5 m"], brume: [0x6fc0c0, .0065], sol: [0xf0e2c0, 0xc4b48e], relief: .03,
  cam: { r: 31, az: .02, el: .07, y: 6.2 }, echelle: ["humain", 1.75, "1,75 m", [2.6, -2.4]],
  decor: ["lyme/fond", "solnhofen/sol"], fond: "lyme/fond", terre: "solnhofen/sol", trame: [6, 4], modeles: [],
  lumiere: { ciel: 0xdff4f0, terre: 0xa09470, force: 1.35, contre: 0xd2f2ee, contreForce: 1.2, spot: 0xfff2d8 },
  /* Les Dorudon nagent sous Basilosaurus : leurs routes ne se croisent pas */
  animaux: { basilosaurus: { p: [.6, 5.1, -2], tour: [4.4, 1.6, .08] }, dorudon: { p: [-4.4, 2.5, 5], tour: [3.4, 1.5, -.17], copies: [{ p: [11, -.2, -2.4], k: .7, ph: 2.2, tour: [2.6, 1.3, -.17] }] } },
};

/* Nage de baleine : le corps ondule de haut en bas. Modèles sculptés gueule ouverte de 0,3 */
const nage = (m, t, g, force) => {
  ["bassin", "queue1", "queue2", "queue3", "queue4", "nageoire"].forEach((n, i) => m(n, Z, force * (.35 + .22 * i) * (1 + .5 * g) * sin(t - i * .7)));
  m("torse", Z, -force * .5 * sin(t + .7)); m("cou", Z, force * .5 * sin(t + .9));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("palette" + c, X, s * (.1 * sin(t * .4) + .22 * g)); m("main" + c, X, s * .08 * sin(t * .4 - .6)); m("patte" + c, Z, .14 * sin(t * .8) + .3 * g); }
};
export const betes = {
  basilosaurus: { taille: 1, vit: 1, vue: [.8, .1, .98], bouge(m, t, a) {      // clic : il balaie la tête et claque deux fois des mâchoires
    const g = geste(a, 4.6), k = g * Math.max(0, sin(a * 3 - .8));
    nage(m, t * 1.3, g, .11); m("cou", Y, .16 * g * sin(a * 1.6)); m("tete", Y, .05 * sin(t * .5) + .16 * g * sin(a * 1.6 - .5)); m("tete", Z, .10 * k); m("machoire", Z, .3 - .45 * k); } },
  dorudon: { taille: 1, vit: 1, vue: [.8, .14, .98], bouge(m, t, a) {      // clic : il accélère, cabre la tête et ouvre la gueule
    const g = geste(a, 4);
    nage(m, t * 2.3 + 2.4 * g, g, .10); m("cou", Z, .07 * g); m("tete", Z, .10 * g); m("tete", Y, .07 * sin(t * .6) + .16 * g * sin(a * 2.4)); m("machoire", Z, .3 - .3 * g * (.6 + .4 * sin(a * 3.4))); } },
};

export function decor(K) {
  const { W, D, place, plante, touffe, alea, br } = K;
  /* Herbiers marins : on en a trouvé des fossiles au Wadi al-Hitan */
  const ruban = touffe(8, 1, .03, [1.1, 1.5], .35);
  const seme = (n, a, b, c) => place(n, () => { const x = alea(-W * .48, W * .48), z = alea(-D * .48, D * .48); return br(x * .2 + 3, z * .26 + 5) + (z < -D * .2 ? .1 : 0) > .52 && Math.hypot(x - 2.6, z + 2.4) > 1.2 ? [x, z, alea(a, b), 1, .02] : null; }, ruban, plante(c, .16, .7));
  seme(1500, .4, .8, 0x6f9a55); seme(700, .3, .55, 0x93ab64);
  coupe(K, MER, 0x5fc0bc, 0x4bb0b0);
}
