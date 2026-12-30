/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Mare aux Songes (île Maurice), il y a environ 4 200 ans : un lac peu profond qui s'assèche, entouré de forêt. Unité : le mètre.
   Pas de cocotiers, ni aucun animal ou objet apporté par l'Homme. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as dodo } from "../especes3d/dodo.js";
import { cherche as chercher, arbres, tubes, ecorce } from "./hom_commun.js";

export const milieu = {
  large: 5, prof: 3.4, eau: false, regle: [.5, "50 cm"], brume: [0xaeb3a4, .05], sol: [0xf2d6b8, 0xc09c7c],
  cam: { r: 5.6, az: .02, el: .13, y: .72 }, mare: [.55, 1.15, 1.45, .38], echelle: ["humain", 1.75, "1,75 m", [-1.3, -.42]],
  decor: ["maurice/fond", "wheeler/sol", "palme", "neo/branche", "pal/ecorce"], fond: "maurice/fond", terre: "wheeler/sol", trame: [3, 2],
  lumiere: { ciel: 0xd6dfe0, terre: 0x5a5138, force: 1, contre: 0xffe2b0, contreForce: 1.6, spot: 0xfff0d2 },
  animaux: { dodo: { p: [-.88, 0, .3], cap: -.3 }, cylindraspis: { p: [.85, 0, 0], cap: PI + .3 } },
};
const demi = { dodo: .3, cylindraspis: .42 };

export const betes = {
  dodo,
  cylindraspis: { taille: 1, vue: [.75, .16, 1], bouge(m, t, a) {      // clic : elle tend le cou, puis le baisse vers le sol
    const g = geste(a, 4.4), r = 1 - g, b = g * Math.max(0, sin(a * 1.6 - 1.2));
    m("tronc", Z, .008 * sin(t * 1.1)); m("cou1", Z, .04 * sin(t * .5) + .12 * g - .3 * b); m("cou2", Z, .04 * sin(t * .5 - .5) + .06 * g - .62 * b); m("tete", Z, .05 * sin(t * .7) - .1 * g + .12 * b);
    m("cou1", Y, .08 * sin(t * .33) * r); m("cou2", Y, .1 * sin(t * .33 - .4) * r); m("tete", Y, .16 * sin(t * .33 - .8) * r + .06 * g * sin(a * 3)); m("queue", Y, .15 * sin(t * .9)); } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, images: im, haut, place, plante, bouquet, touffe, roc, alea, toile, garde, spot } = K, [mx, mz, rx, rz] = M.mare, trouve = chercher(K, demi);
  const fond = (x, z) => z < -D * .2 || Math.abs(x) > W * .4, bois = ecorce(K, im["pal/ecorce"], 0xc9c0b0), vert = plante(0x9aa87c, .05, .75, im["neo/branche"]);
  /* La forêt sèche */
  arbres(K, [[-2.05, -1.2, 2.7, .085], [-.75, -1.45, 3, .1], [.75, -1.4, 2.8, .08], [2.25, -.95, 2.5, .075]], bois, vert);
  const bu = bouquet(Array.from({ length: 22 }, () => { const a = alea(2 * PI), r = alea(.3); return { o: V(cos(a) * r, alea(.3), sin(a) * r), a, el: alea(.2, 1.35), l: alea(.5, .9), w: alea(.45, .8), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
  place(38, () => { const q = trouve(.6, fond); return q && [...q, alea(.3, .62)]; }, bu, vert);
  /* Palmiers à feuilles en éventail (Latania) et vacoas (Pandanus) sur leurs racines échasses */
  const B = tubes(K), palmes = [], vacoas = [], P = [[-1.5, -1.05, .95], [1.55, -1.2, 1.25], [-2.3, .1, .3]], R = [[2.1, .15, .75], [.05, -1.25, .9], [-2.15, -.55, .6]];
  for (const [x, z, h] of P) { const y = haut(x, z); B.ajoute([V(x, y - .05, z), V(x + .01, y + h * .5, z), V(x + .03, y + h, z)], .06, .04); palmes.push([x + .03, z, .62, 1, haut(x + .03, z) - y - h]); }
  for (const [x, z, h] of R) { const y = haut(x, z); B.ajoute([V(x, y + h * .35, z), V(x + .01, y + h * .7, z), V(x + .02, y + h, z)], .035, .032); vacoas.push([x + .02, z, .62, 1, haut(x + .02, z) - y - h]);
    for (let i = 0; i < 9; i++) { const a = i / 9 * 2 * PI + alea(.4), e = h * alea(.25, .34); B.ajoute([V(x, y + h * alea(.36, .55), z), V(x + cos(a) * e * .55, y + h * .24, z + sin(a) * e * .55), V(x + cos(a) * e, y - .03, z + sin(a) * e)], .013, .011); } }
  { const m = new T.Mesh(B.forme(), bois); m.castShadow = m.receiveShadow = true; scene.add(m); }
  place(P.length, k => palmes[k], touffe(17, 1, .8, [-.1, 1.4], .9), plante(0xa9b48c, .02, .7, im.palme)); place(R.length, k => vacoas[k], touffe(54, 1, .06, [-.1, 1.45], 1.7), plante(0x6f8648, .03, .6));
  place(9, () => { const q = trouve(.62, fond); return q && [...q, alea(.28, .45)]; }, touffe(9, 1, .85, [.5, 1.3], .7), plante(0xa9b48c, .04, .7, im.palme));
  /* Berge : laîches clairsemées, pierres de basalte, bois tombé */
  place(26, () => { const a = alea(PI, 2 * PI), d = alea(1.15, 1.5), x = mx + cos(a) * rx * d, z = mz + sin(a) * rz * d; return trouve(0, () => true) && Math.hypot(x - .85, z) > .6 && Math.hypot(x + .88, z - .3) > .45 ? [x, z, alea(.1, .2)] : null; }, touffe(16, 1, .035, [.8, 1.5], .9), plante(0x8c9458, .06, .8));
  roc.material.color.set(0x77736e); place(34, k => { const q = trouve(.42); return q && [...q, k < 4 ? alea(.07, .12) : alea(.012, .04), .7, .006]; }, roc.geometry, roc.material);
  { const c = tubes(K), y = haut(-1.75, 1.15); c.ajoute([V(-2.3, y + .05, 1.0), V(-1.8, y + .06, 1.17), V(-1.3, y + .035, 1.25)], .055, .03); const m = new T.Mesh(c.forme(), bois); m.castShadow = m.receiveShadow = true; scene.add(m); }
  { const e = K.mare(mx, mz, rx * 1.2, rz * 1.2, 0x37352a); e.position.y += W * .006; e.material.bumpScale = .25; }
  spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(7px)"; for (let i = 0; i < 90; i++) { x.fillStyle = `rgba(44,52,44,${alea(.08, .24)})`; x.beginPath(); x.ellipse(alea(w), alea(w), alea(8, 34), alea(5, 16), alea(6), 0, 7); x.fill(); } }));
}
