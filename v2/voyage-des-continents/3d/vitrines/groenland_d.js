/* Dévonien, formations d'Aina Dal et de Britta Dal (Groenland) : plaine de boue craquelée et bras de rivière peu profond. Unité : le mètre.
   Aucune plante de ces deux formations dans les sources lues : le sol reste nu. */
import { X, Y, Z, geste, sin } from "../outils.js";
import { bete as ichthyostega } from "../especes3d/ichthyostega.js";

export const milieu = {
  large: 4.4, prof: 3, regle: [.5, "50 cm"], brume: [0xa39482, .07], sol: [0xffffff, 0xc2b8ac],
  cam: { r: 5.1, az: .02, el: .17, y: .68 }, mare: [.95, .62, 1.05, .55], echelle: ["humain", 1.75, "1,75 m", [-1.32, -1.1]],
  decor: ["groenland_d/fond", "groenland_d/sol"], fond: "groenland_d/fond", terre: "groenland_d/sol", trame: [3, 2],
  lumiere: { ciel: 0xd2d8dc, terre: 0x6a5342, force: 1, contre: 0xffd2a0, contreForce: 1.9, spot: 0xffeed4 },
  animaux: { ichthyostega: { p: [-.62, 0, -.3], cap: -.2 }, acanthostega: { p: [.72, 0, .64], cap: 3.45 } }
};

export const betes = {
  ichthyostega,
  acanthostega: { taille: 1, vue: [.75, .34, 1], bouge(m, t, a) {      // clic : il nage sur place, la queue ondule, les pattes rament, puis il happe
    const g = geste(a, 4.2), v = a * 6, h = g * Math.max(0, sin(a * 2.6 - 1.2));
    m("tete", Y, .09 * sin(t * .5) * (1 - g) - .08 * g * sin(v)); m("tete", Z, .02 * sin(t * .8) + .16 * h); m("machoire", Z, -.008 - .008 * sin(t * 1.1) - .42 * h);
    for (const [c, s, d] of [["_G", -1, 0], ["_D", 1, 3.14]]) { m("bras" + c, Y, s * (.05 * sin(t * .8) + .4 * g * sin(v + d))); m("cuisse" + c, Y, s * (.05 * sin(t * .8 + 1) + .35 * g * sin(v + d + 1.6))); }
    for (let i = 1; i < 5; i++) m("queue" + i, Y, (.05 + .02 * i) * sin(t * 1.1 - i * .7) * (1 - g) + (.1 + .05 * i) * g * sin(v - i * .8));
  } }
};

export function decor(K) {
  const { M, haut, place, piece, alea, bord } = K, r = piece("rocher"), [x, , z] = M.animaux.acanthostega.p, sec = q => q && Math.hypot((q[0] - M.mare[0]) / M.mare[2], (q[1] - M.mare[1]) / M.mare[3]) > 1.15;
  r.material.color.set(0xb09a84);
  place(60, k => { const q = bord(.42)(); return sec(q) && [q[0], q[1], k < 5 ? alea(.05, .1) : alea(.006, .028), .65, .006]; }, r.geometry, r.material);      // nodules et cailloux
  const eau = K.mare(M.mare[0], M.mare[1], M.mare[2] * 1.16, M.mare[3] * 1.3, 0x1f4048); eau.position.y = haut(x, z) + .046; Object.assign(eau.material, { opacity: .5, roughness: .04, envMapIntensity: 1.3, depthWrite: false }); eau.material.bumpScale = .12;      // eau trouble mais transparente : on voit les pattes d'Acanthostega
}
