/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Désert de Gobi (Mongolie), fin du Crétacé : des dunes, presque pas de plantes. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as velociraptor } from "../especes3d/velociraptor.js";

export const milieu = {
  large: 14, prof: 9.6, eau: false, regle: [1, "1 m"], brume: [0xd9b98e, .02], sol: [0xfff6ea, 0xd9c6ae], relief: .05,
  cam: { r: 13.4, az: .02, el: .15, y: 1.15 }, mare: [-4.4, 3.5, 1.7, .8], echelle: ["humain", 1.75, "1,75 m", [5.6, 1.4]],
  decor: ["gobi/fond", "gobi/sol", "qua/saule"], fond: "gobi/fond", terre: "gobi/sol", trame: [4.4, 3],
  lumiere: { ciel: 0xd6dfe6, terre: 0x9a6a40, force: .95, contre: 0xffd2a0, contreForce: 1.3, spot: 0xfff0d6 },
  animaux: { velociraptor: { p: [-1.75, 0, 2.3], cap: .1 }, protoceratops: { p: [1.6, 0, 2.1], cap: PI + .22 }, pinacosaurus: { p: [-.3, 0, -1.5], cap: PI - .12 } },
};
const demi = { velociraptor: .9, protoceratops: .9, pinacosaurus: 2.2 };   // demi-longueurs, pour garder les corps dégagés

export const betes = {
  velociraptor,
  protoceratops: { taille: 1, vue: [.78, .12, .98], bouge(m, t, a) {      // clic : il relève sa collerette, puis donne des coups de bec
    const g = geste(a, 3.6), r = .012 * sin(t * 1.4), c = g * Math.max(0, sin(a * 4.2));
    m("torse", Z, r - .03 * g); m("cou1", Z, .02 * sin(t * .6) - .05 * g + .08 * c); m("cou2", Z, .02 * sin(t * .6 - .2) - .05 * g + .08 * c); m("cou1", Y, .06 * sin(t * .47) * (1 - g)); m("cou2", Y, .05 * sin(t * .47 - .2) * (1 - g)); m("tete", Z, .04 * sin(t * .6 - .5) - .10 * g + .22 * c); m("machoire", Z, .05 - .012 * (1 + sin(t * 1.3)) * (1 - g) - .30 * c); m("tete", Y, .14 * sin(t * .47 - .4) * (1 - g) + .14 * g * sin(a * 2.1));
    for (let i = 1; i < 4; i++) m("queue" + i, Y, .07 * sin(t * .9 - i * .6) + .1 * g * sin(a * 3.4 - i * .6)); } },
  pinacosaurus: { taille: 1, vue: [.90, .15, .97], bouge(m, t, a) {      // clic : il balance sa massue
    const g = geste(a, 3.4);
    m("torse", Z, .01 * sin(t * 1.1)); m("machoire", Z, .16 - .10 * g); for (const n of ["cou1", "cou2"]) { m(n, Y, .06 * sin(t * .4)); m(n, Z, .02 * sin(t * .55) - .04 * g); } m("tete", Y, .1 * sin(t * .4 - .4)); m("tete", Z, .05 * sin(t * .55 - .4));
    for (const [n, k] of [["queue1", 0], ["queue2", 1], ["manche", 2]]) m(n, Y, .06 * sin(t * .7 - k * .5) + (.24 + .05 * k) * g * sin(a * 4.2 - k * .4)); } },
};

export function decor(K) {
  const { V, M, W, D, images: im, place, plante, bouquet, roc, alea } = K, [mx, mz, rx, rz] = M.mare;
  const vide = (x, z, r) => Object.entries(M.animaux).every(([n, a]) => { const c = cos(a.cap), s = -sin(a.cap), u = Math.max(-demi[n], Math.min(demi[n], (x - a.p[0]) * c + (z - a.p[2]) * s)); return Math.hypot(x - a.p[0] - u * c, z - a.p[2] - u * s) > r; });
  const cherche = (r, ok = () => true) => { const x = alea(-W * .47, W * .47), z = alea(-D * .45, D * .45); return vide(x, z, r) && Math.hypot((x - mx) / rx, (z - mz) / rz) > 1.2 && Math.hypot(x - 5.6, z - 1.4) > .8 && ok(x, z) ? [x, z] : null; };
  roc.material.color.set(0xd9b590);
  place(40, k => { const q = cherche(k < 4 ? 1.5 : .6); return q && [...q, k < 4 ? alea(.16, .3) : alea(.02, .08), .7, .01]; }, roc.geometry, roc.material);
  /* Quelques arbustes bas et secs : on n'a trouvé que des traces de racines, donc très peu de plantes */
  const sec = bouquet(Array.from({ length: 18 }, () => { const a = alea(2 * PI), r = alea(.2); return { o: V(cos(a) * r, -.04, sin(a) * r), a, el: alea(.35, 1.3), l: alea(.7, 1.05), w: alea(.5, .75), chute: alea(-.2, .4), tour: alea(-.5, .5) }; }));
  place(7, () => { const q = cherche(1.1, (x, z) => z < -D * .24 || Math.abs(x) > W * .33); return q && [...q, alea(.35, .6), .8]; }, sec, plante(0x9c9f83, .02, .85, im["qua/saule"]));
  /* Un petit point d'eau, reste d'un ruisseau saisonnier */
  { const e = K.mare(mx, mz, rx * 1.1, rz * 1.1, 0x6b5a44); e.position.y += .03; e.material.bumpScale = .25; }
}
