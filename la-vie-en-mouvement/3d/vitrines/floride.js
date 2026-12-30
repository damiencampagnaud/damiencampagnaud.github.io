/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Rivière Santa Fe 1 (Floride), début du Pléistocène, il y a 2,6 à 2,3 millions d'années. Milieu inconnu et aucune plante trouvée : une rive nue, du sédiment et de l'eau. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as titanis } from "../especes3d/titanis.js";
import { corps, etale } from "./bois_commun.js";

export const milieu = {
  large: 12, prof: 8.2, eau: false, regle: [1, "1 m"], brume: [0xc3c6c4, .02], sol: [0xffffff, 0xcfc6b4],
  cam: { r: 11.6, az: .02, el: .125, y: 1.15 }, mare: [2.9, 2.7, 3.2, 1.05], echelle: ["humain", 1.75, "1,75 m", [-4.6, 1.5]],
  decor: ["floride/fond", "ellesmere/sol"], fond: "floride/fond", terre: "ellesmere/sol", trame: [4, 2.8],
  lumiere: { ciel: 0xdde4ea, terre: 0x857860, force: 1, contre: 0xffe6c6, contreForce: 1.4, spot: 0xfff4e2 },
  animaux: { titanis: { p: [-2.6, 0, .2], cap: -.2 }, glyptotherium: { p: [1.1, 0, .35], cap: PI + .3 }, nannippus: { p: [3.7, 0, -1.3], cap: PI + .16 } },
};

export const betes = {
  titanis,
  glyptotherium: { taille: 1, vue: [1.2, .12, 1], bouge(m, t, a) {      // clic : il rentre la tête sous le casque et balance sa queue cuirassée
    const g = geste(a, 4), r = 1 - g;
    m("torse", Z, .006 * sin(t * 1.1)); m("tete", Z, .04 * sin(t * .5) - .3 * g); m("tete", Y, .12 * sin(t * .35) * r); m("queue1", Y, .1 * sin(t * .7) * r + .42 * g * sin(a * 3.2)); m("queue2", Y, .12 * sin(t * .7 - .6) * r + .4 * g * sin(a * 3.2 - .7)); m("queue1", Z, -.12 * g); } },
  nannippus: { taille: 1, vue: [.95, .08, 1.02], bouge(m, t, a) {      // clic : il gratte le sol du sabot en secouant la tête
    const g = geste(a, 3.8), p = g * Math.max(0, sin(a * 5)), h = g * sin(a * 6.5);
    m("torse", Z, .008 * sin(t * 1.3)); m("cou1", Z, .05 * sin(t * .5) - .08 + .1 * g); m("cou1", Y, .1 * sin(t * .37)); m("cou2", Z, .04 * sin(t * .5 - .5) + .08 * h); m("tete", Z, .05 * sin(t * .8) - .08 * g + .18 * h); m("tete", Y, .14 * sin(t * .37 - .5));
    m("epaule_G", Z, .6 * p + .08 * g); m("avantbras_G", Z, .12 * p); m("main_G", Z, -1.15 * p - .12 * g); m("doigts_G", Z, -.35 * p);
    m("queue1", X, .2 * sin(t * 1.9)); m("queue2", X, .25 * sin(t * 1.9 - .8)); } },
};

export function decor(K) {
  const { M, W, D, place, piece, alea } = K, [mx, mz, rx, rz] = M.mare, vide = corps(M, { titanis: .7, glyptotherium: 1, nannippus: .65 }), eau = (x, z) => Math.hypot((x - mx) / rx, (z - mz) / rz);
  etale(K);
  /* Galets et graviers, plus serrés près de l'eau */
  const roc = piece("rocher"); roc.material.color.set(0xc9c0ae);
  place(260, k => { const a = alea(2 * PI), d = alea(1, 1.35), x = mx + cos(a) * rx * d, z = mz + sin(a) * rz * d; return vide(x, z, k < 7 ? 1.7 : .5) && Math.abs(x) < W * .48 && z < D * .47 ? [x, z, k < 7 ? alea(.12, .22) : alea(.018, .07), .65, .008] : null; }, roc.geometry, roc.material);
  place(170, k => { const x = alea(-W * .48, W * .48), z = alea(-D * .47, D * .47); return vide(x, z, k < 9 ? 1.5 : .6) && eau(x, z) > 1.3 && Math.hypot(x + 4.6, z - 1.5) > .6 ? [x, z, k < 9 ? alea(.1, .26) : alea(.015, .06), .6, .01] : null; }, roc.geometry, roc.material);
  /* La rivière */
  const e = K.mare(mx, mz, rx * 1.2, rz * 1.2, 0x46493f); e.position.y += W * .006; Object.assign(e.material, { bumpScale: .14, roughness: .05, envMapIntensity: 1.2 });
}
