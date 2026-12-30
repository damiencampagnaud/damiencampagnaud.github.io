/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as erbenochile } from "../especes3d/erbenochile.js";
import { bete as erbenoceras } from "../especes3d/erbenoceras.js";

/* Haut-fond clair, à gauche : du sable et du calcaire où l'eau contient du dioxygène. C'est là que vivent Erbenochile et Erbenoceras (Maroc) */
const BANC = [-24, 22, 21, 11, 3];      // x, z, demi-longueur, demi-largeur, hauteur

/* Dévonien, schistes de Cleveland. Unité : le décimètre. Fond de vase noire sans dioxygène : rien n'y vit, il n'y tombe que du bois et des branches venus des forêts */
export const milieu = {
  large: 104, prof: 69, eau: true, relief: .018, reflets: false,     // fond de vase calme et sombre : ni bosses, ni reflets de surface
  regle: [10, "1 m"], brume: [0x123a58, .0052], sol: [0xffffff, 0xb0b4bc],
  cam: { r: 106, az: .02, el: .16, y: 11 }, echelle: ["humain", 17.5, "1,75 m", [30, -8]],
  decor: ["dev/fond", "dev/sol", "dev/rameau", "ecorce", "alice/sol"], fond: "dev/fond", terre: "dev/sol", trame: [5, 3.4], modeles: ["rocher"],
  lumiere: { ciel: 0xb4d4ea, terre: 0x2c3440, force: 1.25, contre: 0x7fc4ec, contreForce: 1.8, spot: 0xeaf4ff },
  animaux: { dunkleosteus: { p: [2, 23.5, 3], tour: [15, 4.5, .085] },
    cladoselache: { p: [22, 13, 15], tour: [12, 4, .12] }, titanichthys: { p: [-17, 12.5, -13], tour: [11, 3, -.05] },
    erbenochile: { p: [-17, BANC[4], 25.5], cap: .5 }, erbenoceras: { p: [-29, BANC[4] + 3.4, 23], tour: [2.4, .8, .05] } },
};

export const betes = {
  erbenochile: { ...erbenochile, taille: .1 }, erbenoceras: { ...erbenoceras, taille: .1 },
  /* Clic : il ouvre grand sa gueule sans lames et avance ainsi, comme un filtreur */
  titanichthys: { taille: 10, vue: [.72, .06, .84], vit: 1, bouge(m, t, a) {
    const g = geste(a, 4.4), v = t * 1.3;
    m("tete", Y, .02 * sin(v + .9)); [.02, .04, .07, .1, .13].forEach((q, i) => m("queue" + (i + 1), Y, q * (1 + .4 * g) * sin(v - i * .6)));
    m("tete", Z, .1 * g); m("machoire", Z, -.02 - .012 * sin(t * .8) - .42 * g);
    for (const [c, s] of [["_G", -1], ["_D", 1]]) { m("nageoire" + c, X, s * .1 * sin(t * .8)); m("nageoire" + c, Z, .06 * sin(t * .8 + 1)); } } },
  /* Clic : une accélération, puis il happe */
  cladoselache: { taille: 10, vue: [.72, .1, .9], vit: 1, bouge(m, t, a) {
    const g = geste(a, 3.4), v = t * 3, k = Math.pow(Math.abs(sin(a * 2.4)), .7);
    m("tete", Y, .03 * sin(v + .9) + .05 * g * sin(a * 9)); [.03, .06, .1, .15, .2].forEach((q, i) => m("queue" + (i + 1), Y, q * (sin(v - i * .6) + .8 * g * sin(a * 9 - i * .6))));
    m("tete", Z, .12 * g * k); m("machoire", Z, -.015 - .4 * g * k);
    for (const [c, s] of [["_G", -1], ["_D", 1]]) { m("nageoire" + c, X, s * (.08 * sin(t * 1.2) + .2 * g)); m("nageoire" + c, Z, .05 * sin(t * 1.2 + 1)); } } },
  dunkleosteus: { taille: 10, vue: [.78, -.03, .9], vit: 1, bouge(m, t, a) {
    const g = geste(a, 3.6), v = t * 2, k = Math.pow(Math.abs(sin(a * 2.2)), .7);      // la gueule s'ouvre d'un coup, puis claque
    m("tete", Y, .025 * sin(v + .9) + .09 * g * sin(a * 8)); [.025, .05, .085, .125, .17].forEach((q, i) => m("queue" + (i + 1), Y, q * (sin(v - i * .6) + .7 * g * sin(a * 8 - i * .6))));
    m("tete", Z, .04 + .015 * sin(t * .9) + .18 * g * k); m("machoire", Z, -.64 - .04 * sin(t * .9) - .2 * g * k);
    for (const [c, s] of [["_G", -1], ["_D", 1]]) { m("nageoire" + c, X, s * .1 * sin(t * 1.1)); m("nageoire" + c, Z, .08 * sin(t * 1.1 + 1)); } } },
};

export function decor({ T, V, W, D, M, scene, images, haut, place, plante, bouquet, piece, troue, percer, alea, bord, br, relief }) {
  const banc = (x, z) => { const q = 1 - Math.hypot((x - BANC[0]) / BANC[2], (z - BANC[1]) / BANC[3]) + .22 * (br(x * .16 + 3, z * .16) - .5), t = Math.min(1, Math.max(0, q / .42)); return t * t * (3 - 2 * t); };      // 0 dans la vase, 1 sur le haut-fond
  const roc = piece("rocher"), vase = troue(new T.MeshStandardMaterial({ map: images["dev/sol"], color: 0xc8ccd4, roughness: 1 }), percer, "rocv");
  const tous = M.animaux; M.animaux = { dunkleosteus: tous.dunkleosteus };      // les bosses de vase restent où elles étaient avant l'arrivée des deux autres nageurs
  place(20, () => { const q = bord(6)(), e = alea(1.5, 5); return q && banc(...q) < .02 && [q[0], q[1], e, .32, .3]; }, roc.geometry, vase); M.animaux = tous;      // bosses de vase
  /* Troncs coulés, à demi enfouis, aux bouts cassés */
  const ec = images.ecorce; ec.wrapS = ec.wrapT = T.RepeatWrapping; ec.repeat.set(2, 5);
  const bois = troue(new T.MeshStandardMaterial({ map: ec, bumpMap: ec, bumpScale: 6, color: 0x8d8a88, roughness: .95 }), percer, "roc"), coupe = troue(new T.MeshStandardMaterial({ color: 0x3a312a, roughness: 1 }), percer, "roc");
  const tronc = (x, z, l, r, a, penche, enfoui) => { const g = new T.CylinderGeometry(r * .72, r, l, 28, 40), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const q = Math.atan2(p.getZ(i), p.getX(i)), y = p.getY(i) * (1 + (Math.abs(p.getY(i)) > l * .47 ? .16 * br(q * 1.7 + 8, x) - .06 : 0)), k = 1 + .22 * br(Math.abs(q) * 2.2 + x, y * .12 + 9) + .05 * sin(q * 9 + y * .1) - .1; p.setXYZ(i, p.getX(i) * k + 1.2 * sin(y * .07 + x), y, p.getZ(i) * k); } g.computeVertexNormals();
    const o = new T.Mesh(g, [bois, coupe, coupe]); o.rotation.set(0, a, PI / 2 + penche); o.position.set(x, haut(x, z) + r * enfoui, z); o.castShadow = o.receiveShadow = true; scene.add(o);
    const m = (y, el, L) => { const b = new T.Mesh(new T.CylinderGeometry(r * .12, r * .26, L, 10, 6), bois); b.position.set(0, y, 0); b.rotation.set(el, 0, .5); b.translateY(r * .8 + L / 2); b.castShadow = true; o.add(b); }; m(l * .22, 1.1, l * .1); m(-l * .12, -.9, l * .07); };      // moignons de branches
  tronc(-24, -15, 58, 3.6, .22, .03, .55); tronc(31, -20, 44, 2.7, -.5, -.05, .5); tronc(27, 20, 26, 1.7, .35, .02, .45);
  /* Branches d'Archaeopteris, à plat sur la vase */
  const ra = bouquet(Array.from({ length: 3 }, (_, i) => ({ o: V(alea(-.2, .2), .05 + .04 * i, alea(-.2, .2)), a: i * 2.2 + alea(-.4, .4), el: alea(.05, .25), l: alea(.7, 1.1), w: alea(.45, .6), chute: alea(.1, .35), tour: alea(-.12, .12) })));
  const tas = [[-30, -8], [-12, -12], [-40, 6], [24, -12], [36, -10], [18, 24], [34, 25], [-24, 25], [2, -24]];
  place(44, k => { const c = tas[k % tas.length], x = c[0] + alea(-9, 9), z = c[1] + alea(-6, 6); return Math.abs(x) < W * .47 && Math.abs(z) < D * .47 && banc(x, z) < .05 ? [x, z, alea(3.5, 8), .8] : null; }, ra, plante(0xfff0c8, .002, .8, images["dev/rameau"]), true).material.color.multiplyScalar(2.4);      // feuilles mouillées, sombres sur la photo : on les éclaircit
  /* Le haut-fond : une nappe de sable clair posée sur la vase, avec des dalles de calcaire et des débris de coquilles */
  { const g = new T.PlaneGeometry(BANC[2] * 2.4, BANC[3] * 2.4, 120, 80); g.rotateX(-PI / 2); const p = g.attributes.position, uv = g.attributes.uv, C = [];
    for (let i = 0; i < p.count; i++) { const x = Math.max(-W * .497, p.getX(i) + BANC[0]), z = Math.min(D * .497, p.getZ(i) + BANC[1]), k = banc(x, z), v = .72 + .4 * relief(x * .5, z * .5); p.setXYZ(i, x, haut(x, z) + BANC[4] * k - .25 * (k < .02), z); uv.setXY(i, x * .15, z * .15); C.push(v * (.35 + .65 * k), v * (.38 + .62 * k), v * (.45 + .55 * k)); }
    g.setAttribute("color", new T.Float32BufferAttribute(C, 3)); g.computeVertexNormals(); const t = images["alice/sol"]; t.wrapS = t.wrapT = T.RepeatWrapping;
    const n = new T.Mesh(g, troue(new T.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 2, vertexColors: true, roughness: .95 }), percer, "banc")); n.receiveShadow = true; scene.add(n);
    const clair = troue(new T.MeshStandardMaterial({ map: t, bumpMap: t, bumpScale: 4, color: 0xd8ccb4, roughness: .95 }), percer, "banc");
    place(46, k => { const x = BANC[0] + alea(-1, 1) * BANC[2], z = BANC[1] + alea(-1, 1) * BANC[3], q = banc(x, z); return q > .5 && Object.values(M.animaux).every(a => a.p[1] > 9 || Math.hypot(x - a.p[0], z - a.p[2]) > 2.4) ? [x, z, k < 9 ? alea(1, 2.2) : alea(.12, .5), .5, -BANC[4] * q + .06] : null; }, roc.geometry, clair); }
}
