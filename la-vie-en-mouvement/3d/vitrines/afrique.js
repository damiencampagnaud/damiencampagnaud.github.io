/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Afrique de la lignée humaine, il y a 4,4 à 3 millions d'années environ. Unité : le mètre.
   Au centre, Hadar (Éthiopie) : la rive d'un lac, des herbes, des acacias dispersés. À gauche, Aramis (Éthiopie) : un bois frais, un tronc couché. À droite, Sterkfontein (Afrique du Sud) : des blocs de dolomie. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as lucy } from "../especes3d/lucy.js";
import { bete as ardi } from "../especes3d/ardi.js";
import { bete as littlefoot } from "../especes3d/littlefoot.js";
import { cherche as chercher, arbres, tubes, ecorce, herbe } from "./hom_commun.js";

const TRONC = .2, CAP = PI + .22, SINGE = [-3.5, -.35], BLOC = [5.5, -.9], H = .4;      // rayon du tronc couché et direction des deux singes, place du tronc, place et hauteur du bloc

export const milieu = {
  large: 15, prof: 10.2, eau: false, regle: [2, "2 m"], brume: [0xb8b7a4, .016], sol: [0xffffff, 0xd3c3a0],
  cam: { r: 12.6, az: .02, el: .12, y: 1.5 }, mare: [2, 3.8, 1.9, .8], echelle: ["humain", 1.75, "1,75 m", [3.1, .1]],
  decor: ["lucy/fond", "neo/sol", "lucy/acacia", "neo/ecorce", "neo/branche", "sterkfontein/dolomie"], fond: "lucy/fond", terre: "neo/sol", trame: [5, 3.4],
  lumiere: { ciel: 0xd8dde0, terre: 0x7a6540, force: 1, contre: 0xffd49a, contreForce: 1.9, spot: 0xffecc8 },
  animaux: { lucy: { p: [-.7, 0, 2.7], cap: -.4, plat: .8 }, deinotherium: { p: [1.2, 0, -2.3], cap: PI + .2, plat: 2 },
    ardi: { p: [-4.6, 0, 1.9], cap: -.38, plat: .8 }, kuseracolobus: { p: [SINGE[0], TRONC * 1.8, SINGE[1]], cap: CAP, plat: 1.6 },
    littlefoot: { p: [4.1, 0, 2.6], cap: PI + .5, plat: .8 }, parapapio: { p: [BLOC[0], H, BLOC[1]], cap: CAP, plat: .9 } },
};
const demi = { lucy: .1, deinotherium: 2.7, ardi: .1, kuseracolobus: 1.5, littlefoot: .1, parapapio: .7 };

export const betes = {
  lucy, ardi, littlefoot,
  kuseracolobus: { taille: 1, vue: [.75, .08, .95], bouge(m, t, a) {      // clic : il tend la main devant lui et balance la queue
    const g = geste(a, 4), r = 1 - g, b = g * (.78 + .22 * sin(a * 2.6));
    m("torse", Z, .01 * sin(t * 1.4)); m("cou", Y, .14 * sin(t * .4) * r); m("tete", Y, .24 * sin(t * .4 - .4) * r + .3 * g * sin(a * 1.8)); m("tete", Z, .05 * sin(t * .6) - .12 * g); m("tete", X, .06 * sin(t * .33));
    m("bras_G", Z, .95 * b); m("avantbras_G", Z, .35 * g - .5 * (g - b)); m("main_G", Z, -.5 * g);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .08 * sin(t * .9 - i * .6) + .16 * g * sin(a * 2.8 - i * .6)); m("queue" + i, Z, .03 * sin(t * .7 - i * .5)); } } },
  parapapio: { taille: 1, vue: [.75, .17, .95], bouge(m, t, a) {      // clic : il se penche vers le puits, regarde de côté et d'autre, puis se redresse
    const g = geste(a, 4.2), r = 1 - g;
    m("torse", Z, .01 * sin(t * 1.4)); m("cou", Z, -.5 * g); m("cou", Y, .13 * sin(t * .4) * r); m("tete", Z, .05 * sin(t * .6) * r - .3 * g); m("tete", Y, .22 * sin(t * .4 - .4) * r + .3 * g * sin(a * 2.2)); m("tete", X, .05 * sin(t * .33) * r);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .07 * sin(t * .8 - i * .6) + .12 * g * sin(a * 2.6 - i * .6)); m("queue" + i, Z, .03 * sin(t * .6 - i * .5)); } } },
  deinotherium: { taille: 1, vue: [.78, .07, 1.16], bouge(m, t, a) {      // clic : il lève la trompe, comme pour attraper des feuilles
    const g = geste(a, 4.6), r = 1 - g;
    m("torse", Z, .007 * sin(t * .9)); m("cou", Z, .02 * sin(t * .4) + .05 * g); m("cou", Y, .05 * sin(t * .3) * r); m("tete", Z, .025 * sin(t * .4 - .5) + .1 * g); m("tete", Y, .07 * sin(t * .3 - .5) * r + .1 * g * sin(a * 1.7));
    m("trompe1", Z, .04 * sin(t * .7) + .55 * g); m("trompe2", Z, .06 * sin(t * .7 - .6) + .6 * g); m("trompe3", Z, .08 * sin(t * .7 - 1.2) + g * (.5 + .1 * sin(a * 3))); m("trompe4", Z, .1 * sin(t * .7 - 1.8) + g * (.35 + .25 * sin(a * 3 - .6))); m("trompe1", X, .04 * sin(t * .5)); m("trompe3", X, .06 * sin(t * .5 - .9));
    for (const [c, s] of [["_G", 1], ["_D", -1]]) m("oreille" + c, Y, s * (.06 + .1 * Math.max(0, sin(t * .8)) + .12 * g * sin(a * 4)));
    m("queue1", X, .12 * sin(t * 1.1)); m("queue2", X, .18 * sin(t * 1.1 - .7)); } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, haut, relief, images: im, place, plante, bouquet, touffe, roc, troue, percer, alea } = K, [mx, mz, rx, rz] = M.mare, trouve = chercher(K, demi);
  const fond = (x, z) => z < -D * .26 || Math.abs(x) > W * .43, bois = ecorce(K, im["neo/ecorce"], 0xc8b49a);
  /* Acacias à cime plate, et buissons bas */
  arbres(K, [[6.4, -3.7, 4.6, .18], [3.6, -4.6, 4.2, .15], [-1.9, -4.5, 4.2, .15]], bois, plante(0xc4cba4, .01, .85, im["lucy/acacia"]), { plat: true, touffe: .8 });
  const bu = bouquet(Array.from({ length: 24 }, () => { const a = alea(2 * PI), r = alea(.3); return { o: V(cos(a) * r, alea(.3), sin(a) * r), a, el: alea(.2, 1.35), l: alea(.5, .9), w: alea(.45, .8), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
  place(20, () => { const q = trouve(1.9, fond); return q && [...q, alea(.6, 1.3)]; }, bu, plante(0xb3b488, .03, .85, im["neo/branche"]));
  /* Massettes (Typha) et laîches au bord de l'eau */
  const rive = [], epi = new T.CylinderGeometry(1, 1, 1.62, 8, 27);
  { const p = epi.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i) + .81, r = y > 1.29 && y < 1.49 ? .027 : .006; p.setXYZ(i, p.getX(i) * r, y, p.getZ(i) * r); } epi.computeVertexNormals(); }      // tige et épi brun
  const bord = (n, arc, d0, d1, e0, e1, note) => [n, () => { const a = alea(...arc), d = alea(d0, d1), x = mx + cos(a) * rx * d, z = mz + sin(a) * rz * d; if (x > W * .48 || z > D * .47 || Math.hypot(x + .7, z - 2.7) < 1.1 || Math.hypot(x - 4.1, z - 2.6) < 1.2) return null; const q = [x, z, alea(e0, e1)]; note && rive.push(q); return q; }];
  place(...bord(26, [-2.5, -.7], .9, 1.25, .45, .7, true), touffe(13, 1.5, .035, [1.25, 1.53], .28), plante(0x8fa35e, .012, .7));
  place(rive.length, k => [rive[k][0] + .06, rive[k][1], rive[k][2]], epi, troue(new T.MeshStandardMaterial({ color: 0x6b4526, roughness: 1 }), percer, "roc"));
  place(...bord(110, [0, 2 * PI], 1.05, 1.4, .25, .5), touffe(22, 1, .03, [.8, 1.5], .9), plante(0x9ba35c, .05, .8));
  /* Herbes */
  const ras = herbe(K), blond = plante(0xcdb274, .08, .9), vert = plante(0xa0a360, .08, .9);
  place(1000, () => { const q = trouve(.75, (x, z) => K.relief(x * .4 + 5, z * .4 + 3) > .42); return q && [...q, alea(.4, .85)]; }, ras, blond, false); place(420, () => { const q = trouve(.7); return q && [...q, alea(.3, .65)]; }, ras, vert, false);
  roc.material.color.set(0xb8a892); place(22, k => { const q = trouve(1.1); return q && [...q, k < 3 ? alea(.16, .3) : alea(.03, .1), .7, .02]; }, roc.geometry, roc.material);
  { const e = K.mare(mx, mz, rx * 1.2, rz * 1.2, 0x3b4a48); e.position.y += W * .006; e.material.bumpScale = .3; }

  /* Le bois d'Aramis : figuiers et micocouliers, buissons, et le tronc couché où marche le singe */
  const feuilles = plante(0x9db07c, .04, .75, im["neo/branche"]); arbres(K, [[-6.5, -2.4, 4.2, .17], [-4.4, -3.6, 4.6, .16], [-6.9, .4, 3.6, .13]], ecorce(K, im["neo/ecorce"], 0xd2c6b4), feuilles);
  place(24, () => { const q = trouve(1, (x, z) => x < -3 && (z < -1.2 || x < -6)); return q && [...q, alea(.45, .95)]; }, bu, feuilles);
  { const B = tubes(K), [x, z] = SINGE, y = haut(x, z) + TRONC * .82, c = cos(CAP), s = -sin(CAP); B.ajoute([-1.7, -1, -.4, .2, .8, 1.25].map((u, i) => V(x + c * u, y + (i === 0 ? -.03 : 0), z + s * u)), TRONC * 1.02, TRONC * .97);
    for (const [u, k, dy] of [[-1.7, -1, -.03], [1.25, 1, 0]]) { const bout = (l, h, w) => V(x + c * (u + k * l) - s * w, y + dy + h, z + s * (u + k * l) + c * w); B.ajoute([bout(0, 0, 0), bout(.07, -.02, .01)], TRONC, TRONC * .72); B.ajoute([bout(.05, -.03, .01), bout(.2, -.07, .03)], TRONC * .75, .02); B.ajoute([bout(.04, .05, -.05), bout(.17, .08, -.07)], .07, .008); }      // bouts cassés, pas sciés
    const m = new T.Mesh(B.forme(), bois); m.castShadow = m.receiveShadow = true; scene.add(m); }

  /* Les blocs de Sterkfontein */
  const pierre = im["sterkfontein/dolomie"]; pierre.wrapS = pierre.wrapT = T.RepeatWrapping;
  const nue = () => new T.MeshStandardMaterial({ map: pierre, bumpMap: pierre, bumpScale: 3, roughness: .95, vertexColors: true, side: T.DoubleSide }), roche = troue(nue(), percer, "roc");
  const pose = (g, mat = roche) => { g.computeVertexNormals(); const m = new T.Mesh(g, mat); m.castShadow = m.receiveShadow = true; scene.add(m); };
  /* Un bloc de dolomie en bancs : dessus presque plat, côtés rongés en lits horizontaux */
  const bloc = (x, z, l, h, d, cap, mat) => { const g = new T.BoxGeometry(l, h, d, 36, 18, 26), p = g.attributes.position, u = g.attributes.uv, N = g.attributes.normal, C = [], y0 = haut(x, z), c = cos(cap), s = -sin(cap);
    for (let i = 0; i < p.count; i++) { const a = p.getX(i), y = p.getY(i), b = p.getZ(i), A = a / l * 2, B = b / d * 2, bord = Math.max(Math.abs(A), Math.abs(B)), e = x * 3 + z * 5;
      const n = Math.floor((y / h + .5) * 2.99 + .3 * relief(a * 2 + e, b * 2)), lit = relief(e + n * 3.7, n * 5.3), joint = Math.abs(((y / h + .5) * 2.99 + .3 * relief(a * 2 + e, b * 2)) % 1 - .02) < .12 ? .05 : 0;
      const ronge = 1 - .1 * Math.pow(Math.min(Math.abs(A), Math.abs(B)), 3) - .22 * (lit - .3) - joint - .34 * (relief(A * 2.6 + e + n, B * 2.6 + 4) - .4) + .06 * (.5 - y / h), a2 = a * ronge, b2 = b * ronge;
      const y2 = y - (y > 0 ? 1 : 0) * (y / h * 2) * h * .1 * Math.pow(bord, 9) + (y > h * .49 ? .06 * bord * (relief(a * 5 + e, b * 5) - .5) : 0), X0 = x + a2 * c - b2 * s, Z0 = z + a2 * s + b2 * c;
      p.setXYZ(i, X0, y0 + h / 2 + y2, Z0); const m = N.getY(i) > .5; u.setXY(i, (m || Math.abs(N.getZ(i)) > .5 ? a : b) * .8 + e, (m ? b : y) * .8 + e); const v = (.72 + .28 * (y / h + .5)) * (.8 + .4 * lit); C.push(v, v, v); }
    g.setAttribute("color", new T.Float32BufferAttribute(C, 3)); pose(g, mat); };
  bloc(BLOC[0], BLOC[1], 1.5, H, .95, CAP, nue());      // celui du singe ne s'efface jamais sous ses pieds
  for (const b of [[6.9, -1.7, 1.2, .7, .9, .4], [5.2, -1.9, 1.5, .5, .8, -.15], [6.3, 1.9, .7, .24, .5, -.4]]) bloc(...b);
}
