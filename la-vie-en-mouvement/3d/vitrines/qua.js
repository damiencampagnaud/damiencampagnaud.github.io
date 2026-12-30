/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* QUATERNAIRE : une grande prairie froide d'Amérique du Nord, il y a 50 000 ans. Le mammouth laineux y rencontre le mammouth de Colomb, Smilodon et Aenocyon (Rancho La Brea).
   Herbes sèches, laîches, saules nains, plaques de neige. Pas d'arbres, et pas de bitume : il n'est connu qu'en Californie. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as smilodon } from "../especes3d/smilodon.js";
import { corps } from "./bois_commun.js";

export const milieu = {
  large: 22, prof: 15, eau: false, regle: [2, "2 m"], brume: [0xb9c2c8, .014], sol: [0xffffff, 0xc6bca6],
  cam: { r: 18.6, az: .02, el: .115, y: 2.45 }, echelle: ["humain", 1.75, "1,75 m", [1.5, 1.6]],
  decor: ["qua/fond", "qua/sol", "qua/saule"], fond: "qua/fond", terre: "qua/sol", trame: [7, 4.8],
  lumiere: { ciel: 0xdde8f2, terre: 0x6d675c, force: 1.15, contre: 0xffe6c4, contreForce: 1.9, spot: 0xf4f3f0 },
  animaux: { mammouth: { p: [6, 0, -2], cap: PI + .25, plat: 2.6 }, columbi: { p: [-2.7, 0, -3.4], cap: -.2, plat: 3 },
    smilodon: { p: [-3.4, 0, 4], cap: -.15, plat: 1.4 }, aenocyon: { p: [4.6, 0, 4.2], cap: PI + .12, plat: 1.4 } },
};

export const betes = {
  smilodon,
  columbi: { taille: 1, vue: [.8, .07, .94], haut: .02, bouge(m, t, a) {      // clic : il lève la trompe et balance ses défenses
    const g = geste(a, 4.6), b = sin(a * 2.3), r = 1 - g;
    m("torse", Z, .006 * sin(t * .9)); m("cou", Z, .015 * sin(t * .4) + .04 * g); m("cou", Y, .05 * sin(t * .3) * r + .08 * g * b); m("tete", Z, .025 * sin(t * .4 - .5) + .12 * g); m("tete", Y, .06 * sin(t * .3 - .5) * r + .16 * g * b);
    m("trompe1", Z, .04 * sin(t * .7) + .5 * g); m("trompe2", Z, .06 * sin(t * .7 - .6) + .6 * g); m("trompe3", Z, .08 * sin(t * .7 - 1.2) + g * (.6 + .1 * sin(a * 3))); m("trompe4", Z, .12 * sin(t * .7 - 1.8) + g * (.5 + .2 * sin(a * 3 - .6)));
    m("trompe1", X, .03 * sin(t * .5)); m("trompe3", X, .06 * sin(t * .5 - .9)); m("queue1", X, .1 * sin(t * 1.1)); m("queue2", X, .16 * sin(t * 1.1 - .7));
    for (const c of ["_G", "_D"]) m("oreille" + c, Y, (c === "_G" ? 1 : -1) * .1 * sin(t * .8)); } },
  aenocyon: { taille: 1, vue: [.95, .08, 1.02], haut: .03, bouge(m, t, a) {      // clic : il baisse la tête et montre les dents (modèle sculpté gueule entrouverte : + .135 la ferme)
    const g = geste(a, 3.6), r = 1 - g;
    m("torse", Z, .008 * sin(t * 1.6) - .03 * g); m("cou", Z, .03 * sin(t * .5) - .22 * g); m("cou", Y, .1 * sin(t * .37) * r); m("tete", Z, .04 * sin(t * .6) + .16 * g + .012 * g * sin(a * 32)); m("tete", Y, .22 * sin(t * .37 - .5) * r + .12 * g * sin(a * 2));
    m("machoire", Z, .135 - .485 * g - .02 * g * sin(a * 9)); m("queue1", Y, .16 * sin(t * 1.2) * r); m("queue2", Y, .2 * sin(t * 1.2 - .7) * r); m("queue1", Z, -.25 * g);
    for (const c of ["_G", "_D"]) m("oreille" + c, Z, .35 * g + .05 * sin(t * .9)); } },
  mammouth: { taille: 1, vue: [.8, .08, .98], haut: .02, bouge(m, t, a) {      // il lève la trompe et balance ses défenses
    const g = geste(a, 4.6), b = sin(a * 2.3), r = 1 - g;
    m("torse", Z, .008 * sin(t * .9)); m("cou", Z, .02 * sin(t * .4) + .05 * g); m("cou", Y, .05 * sin(t * .3) * r + .1 * g * b);
    m("tete", Z, .03 * sin(t * .4 - .5) + .12 * g); m("tete", Y, .07 * sin(t * .3 - .5) * r + .2 * g * b); m("tete", X, .05 * g * b);
    m("trompe1", Z, .04 * sin(t * .7) + .5 * g); m("trompe2", Z, .06 * sin(t * .7 - .6) + .62 * g); m("trompe3", Z, .08 * sin(t * .7 - 1.2) + g * (.6 + .1 * sin(a * 3))); m("trompe4", Z, .12 * sin(t * .7 - 1.8) - .1 + g * (.55 + .2 * sin(a * 3 - .6)));
    m("trompe1", X, .04 * sin(t * .5)); m("trompe3", X, .07 * sin(t * .5 - .9));
    m("queue1", X, .14 * sin(t * 1.1)); m("queue2", X, .2 * sin(t * 1.1 - .7)); } },
};

export function decor(K) {
  const { T, V, W, D, M, scene, images: im, haut, place, plante, bouquet, feuillage, piece, alea, relief, garde } = K;
  const vide = corps(M, { mammouth: 1.6, columbi: 2, smilodon: .7, aenocyon: .7 }), bord = (r, avant = .47) => () => { const x = alea(-W * .48, W * .48), z = alea(-D * .46, D * avant); return vide(x, z, r) && Math.hypot(x - 1.5, z - 1.6) > .6 ? [x, z] : null; };
  const roc = piece("rocher"); roc.material.color.set(0xb9b8b4);
  place(26, k => { const q = bord(2)(); return q && [q[0], q[1], k < 3 ? alea(.25, .4) : alea(.05, .16), .7, .04]; }, roc.geometry, roc.material);
  /* Plaques de neige : une seconde surface qui ne dépasse du sol que là où la neige s'est accumulée */
  { const g = new T.PlaneGeometry(W * .998, D * .998, 260, 180); g.rotateX(-PI / 2); const p = g.attributes.position;
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i), n = relief(x * .62 + 31, z * 1.05 + 12) + .05 * relief(x * 6, z * 6) + (z < -D * .2 ? .05 : 0); p.setY(i, haut(x, z) + Math.max(-.12, Math.min(.05, (n - .64) * .7))); }
    g.computeVertexNormals(); const m = new T.Mesh(g, new T.MeshStandardMaterial({ color: 0xd3dbe3, roughness: .8, bumpMap: im["qua/sol"], bumpScale: .6 })); m.receiveShadow = true; scene.add(m); }
  /* Herbes : des touffes de brins fins */
  const brins = (n, h, e) => feuillage(Array.from({ length: n }, () => { const a = alea(2 * PI), r = alea(.16), k = alea(e); return [V(cos(a) * r, -.03, sin(a) * r), V(cos(a) * k, 1, sin(a) * k).normalize(), h * alea(.55, 1.1), .016, alea(.7, 1.15)]; }));
  const paille = plante(0xc9ad74, .1, .9), laiche = plante(0x98935c, .1, .9);
  place(2000, () => { const q = bord(.6)(); return q && [q[0], q[1], alea(.22, .5)]; }, brins(38, 1, .9), paille, false); place(620, () => { const q = bord(.8)(); return q && [q[0], q[1], alea(.18, .36)]; }, brins(34, 1, 1.5), laiche, false);
  place(260, () => { const q = bord(1.4, .3)(); return q && [q[0], q[1], alea(.45, .75)]; }, brins(46, 1, .7), paille);
  /* Saules nains, au ras du sol */
  const saule = bouquet(Array.from({ length: 16 }, () => { const a = alea(2 * PI), r = alea(.25); return { o: V(cos(a) * r, -.04, sin(a) * r), a, el: alea(.35, 1.3), l: alea(.7, 1.05), w: alea(.55, .8), chute: alea(-.2, .4), tour: alea(-.5, .5) }; }));
  place(54, k => { const q = bord(1.9, k < 8 ? .46 : .1)(); return q && (k > 7 || Math.abs(q[0]) > W * .22) ? [q[0], q[1], alea(.4, .8), .85] : null; }, saule, plante(0xcdbf9a, .03, .7, im["qua/saule"]));
}
