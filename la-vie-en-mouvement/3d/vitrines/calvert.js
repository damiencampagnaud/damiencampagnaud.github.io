/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Falaises de Calvert (Maryland), Miocène : une mer côtière au large d'une côte boisée, vue en coupe. Unité : le mètre. La profondeur est réduite pour tenir dans la vitrine. */
import { X, Y, Z, geste, sin } from "../outils.js";
import { bete as megalodon } from "../especes3d/megalodon.js";
import { coupe } from "./mer_coupe.js";

const MER = 7.2;

export const milieu = {
  large: 28, prof: 18.2, eau: true, regle: [5, "5 m"], brume: [0x3d7f7c, .011], sol: [0xffffff, 0xbfc2b0], relief: .035,
  cam: { r: 27, az: .02, el: .07, y: 5.4 }, echelle: ["humain", 1.75, "1,75 m", [-10.8, -3.4]],
  decor: ["calvert/fond", "wheeler/sol"], fond: "calvert/fond", terre: "wheeler/sol", trame: [6, 4], modeles: [],
  lumiere: { ciel: 0xd4ebe6, terre: 0x5f6a58, force: 1.35, contre: 0xbfe6de, contreForce: 1.3, spot: 0xfff2dc },
  animaux: { megalodon: { p: [1.6, 3.8, -2.4], tour: [4.6, 2.2, .11] }, squalodon: { p: [-2.6, 3.7, 4.6], tour: [4, 1.7, -.2] } },
};

export const betes = {
  megalodon,
  squalodon: { taille: 1, vit: 1, vue: [.8, .12, .98], bouge(m, t, a) {      // la queue bat de haut en bas, comme chez tous les dauphins ; clic : il ouvre la gueule et montre ses dents. Modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 3.8), v = t * 2.6;
    m("torse", Z, .02 * sin(v + .6)); m("cou", Z, -.02 * sin(v + .6) + .05 * g); m("tete", Y, .07 * sin(t * .6) + .16 * g * sin(a * 2.2)); m("tete", Z, .05 * g); m("machoire", Z, .3 - .36 * g);
    ["queue1", "queue2", "nageoire"].forEach((n, i) => m(n, Z, (.07 + .06 * i) * sin(v - i * .8)));
    for (const [c, s] of [["_G", 1], ["_D", -1]]) m("palette" + c, X, s * (.08 * sin(t * .8) + .12 * g)); } },
};

/* Aucune plante connue sur ce fond : la vase reste nue */
export const decor = K => coupe(K, MER, 0x4b9a94, 0x3b8a86);
