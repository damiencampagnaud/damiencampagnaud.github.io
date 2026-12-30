/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Permien : plaine rouge du Texas, rivières et mares de saison, unité = mètre */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { pose, ecorce, calamites, tachete } from "./car.js";

export const milieu = {
  large: 15, prof: 10.4, regle: [2, "2 m"], brume: [0xb08f76, .02], sol: [0xe6e0da, 0xa89a90],
  cam: { r: 14.2, az: .02, el: .13, y: 1.2 }, mare: [1.3, 3.2, 2.4, 1.4], echelle: ["humain", 1.75, "1,75 m", [-4.75, 3.2]],
  decor: ["per/fond", "per/sol", "per/walchia", "per/callipteris", "car/calamite", "ecorce"], fond: "per/fond", terre: "per/sol", trame: [4.6, 3.2],
  lumiere: { ciel: 0xd6d8d6, terre: 0x7a4a34, contre: 0xffc27a, contreForce: 2.6, spot: 0xffecd0 },
  animaux: { dimetrodon: { p: [-1.5, 0, -.9], cap: -.32 }, eryops: { p: [4.7, 0, 1.9], cap: 3.5 }, seymouria: { p: [-2.5, 0, 3.7], cap: -.2 } }
};

export const betes = {
  dimetrodon: { taille: 1, appui: true, vue: [.66, .12, .98], bouge(m, t, a) {            // clic : il ouvre grand la gueule et secoue la tête
    const g = geste(a, 3.4), r = .012 * sin(t * 1.1);
    m("torse", Z, r); m("cou", Y, .13 * sin(t * .4) * (1 - g) + .16 * g * sin(a * 3)); m("cou", Z, -r + .14 * g); m("tete", Y, .13 * sin(t * .4 - .5) * (1 - g) + .12 * g * sin(a * 3 - .5)); m("tete", Z, .04 * sin(t * .6) + .14 * g);
    m("machoire", Z, .2 + .02 * sin(t * 1.1) - .42 * g); for (let i = 1; i < 5; i++) m("queue" + i, Y, .08 * sin(t * .7 - i * .6) + .1 * g * sin(a * 3 - i * .6));
  } },
  eryops: { taille: 1, appui: true, vue: [.72, .2, 1], bouge(m, t, a) {                   // clic : la gueule s'ouvre d'un coup, puis claque. Modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 3), r = .012 * sin(t * .9);
    m("torse", Z, r + .05 * g); m("tete", Z, -r + .03 * sin(t * .5) + .2 * g); m("tete", Y, .06 * sin(t * .37)); m("machoire", Z, .31 + .006 * sin(t * .9) - .42 * g);
    for (let i = 1; i < 4; i++) m("queue" + i, Y, .1 * sin(t * .6 - i * .6) + .14 * g * sin(a * 4 - i * .7));
  } },
  seymouria: { taille: 1, appui: true, vue: [.7, .16, 1.05], bouge(m, t, a) {             // clic : il se dresse sur ses pattes avant et regarde autour de lui
    const g = geste(a, 3.8), r = .015 * sin(t * 1.6);
    m("torse", Z, r + .13 * g); m("cou", Z, -r + .12 * g); m("cou", Y, .16 * sin(t * .6) * (1 - g) + .3 * g * sin(a * 2.2)); m("tete", Y, .14 * sin(t * .6 - .4) * (1 - g) + .22 * g * sin(a * 2.2 - .4)); m("tete", Z, .05 * sin(t * .9) + .06 * g);
    for (let i = 1; i < 4; i++) m("queue" + i, Y, .12 * sin(t * .9 - i * .7) + .16 * g * sin(a * 3 - i * .7));
  } }
};

export function decor(K) {
  const { T, V, W, D, M, scene, images: im, haut, place, plante, bouquet, touffe, piece, alea, libre, bord } = K;
  const mare = (x, z, k = 1.2) => Math.hypot((x - M.mare[0]) / M.mare[2], (z - M.mare[1]) / M.mare[3]) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !mare(...q) ? q : null; };
  /* Conifères anciens (Walchia) : étages de rameaux plats, de plus en plus courts vers la cime */
  const pins = [[-6.3, -3.6, 6.6], [-4.4, -4.3, 5.2], [-6.8, -1, 4.6], [5.9, -3.2, 6.8], [3.9, -4.4, 5], [6.8, -.6, 4.4], [1.2, -4.5, 3.6], [-2.2, -4.6, 4.2]];
  const g = new T.CylinderGeometry(.012, .03, 1, 12, 1, true); g.translate(0, .5, 0); pose(K, g, ecorce(K, "ecorce", 1, 6), pins.map(([x, z, h]) => [x, haut(x, z) - .1, z, alea(6), h]));
  const etage = bouquet(Array.from({ length: 7 }, (_, i) => ({ o: V(0, 0, 0), a: i / 7 * 2 * PI + alea(-.15, .15), el: alea(.05, .3), l: alea(.88, 1.05), w: .62, chute: alea(.2, .5), tour: alea(-.25, .25) })));
  pose(K, etage, plante(0xa6b894, .012, .75, im["per/walchia"]), pins.flatMap(([x, z, h]) => { const n = Math.round(h * 4); return Array.from({ length: n }, (_, i) => { const s = .2 + .8 * i / n; return [x, haut(x, z) + h * s - .1, z, alea(6), h * .33 * (1.12 - s)]; }); }));
  /* Fougères à graines (Callipteris) et prêles, surtout près de l'eau */
  const fg = touffe(10, 1, .55, [.45, 1.25], 1.1), mg = plante(0xc2bd8c, .03, .65, im["per/callipteris"]);
  place(34, () => { const q = sec(2, .02)(); return q && [q[0], q[1], alea(.6, 1.2)]; }, fg, mg); place(9, () => { const q = sec(1.5, .46)(); return q && [q[0], q[1], alea(.22, .42)]; }, fg, mg);
  place(16, () => { const a = alea(2 * PI), d = alea(1, 1.3), x = M.mare[0] + cos(a) * M.mare[2] * d, z = M.mare[1] + sin(a) * M.mare[3] * d; return z < D * .46 && libre(x, z, 1.2) ? [x, z, alea(.3, .6)] : null; }, fg, mg);
  calamites(K, [[-.6, 2.7, 1.1], [-.4, 3, .8], [-.9, 3.1, .9], [3, 1.6, .9], [2.8, 1.35, 1.1], [3.3, 1.4, .8], [6.4, .6, 2.2], [6.8, .9, 1.8], [6.1, .2, 2.5], [2, -2.9, 2.6], [2.4, -3.2, 2.2], [1.7, -3.3, 3]].filter(([x, z]) => libre(x, z, .9)));
  const r = piece("rocher"); r.material.color.set(0xb0775c);
  place(26, k => { const q = bord(1.7)(); return q && [q[0], q[1], k < 5 ? alea(.3, .55) : alea(.05, .18), .7, .03]; }, r.geometry, r.material);
  K.mare(M.mare[0], M.mare[1], M.mare[2] * 1.2, M.mare[3] * 1.2, 0x3a2a20).material.bumpScale = .35; tachete(K, 90);
}
