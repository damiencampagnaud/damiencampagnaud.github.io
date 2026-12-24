/* Rancho La Brea (Californie), fin du Pléistocène : des suintements d'asphalte dans un bois clair de chênes et de genévriers. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as smilodon } from "../especes3d/smilodon.js";
import { arbres, corps, etale } from "./bois_commun.js";

export const milieu = {
  large: 20, prof: 13.8, eau: false, regle: [2, "2 m"], brume: [0xaeb2ac, .012], sol: [0xffffff, 0xc3b79c],
  cam: { r: 18.6, az: .02, el: .125, y: 2.1 }, mare: [-3.4, 4.3, 4.4, 1.7], echelle: ["humain", 1.75, "1,75 m", [-7.9, .7]],
  decor: ["labrea/fond", "labrea/chene", "labrea/genevrier", "neo/sol", "neo/herbe", "neo/ecorce", "qua/saule"], fond: "labrea/fond", terre: "neo/sol", trame: [6, 4],
  lumiere: { ciel: 0xd9e0e4, terre: 0x6b5c42, force: 1.05, contre: 0xffe2b8, contreForce: 1.3, spot: 0xfff2dc },
  animaux: { smilodon: { p: [6.6, 0, -1.2], cap: PI + .24 }, columbi: { p: [-3.4, 0, -1.9], cap: -.1 }, aenocyon: { p: [4.4, 0, 3.5], cap: PI + .12 } },
};

export const betes = {
  smilodon,
  columbi: { taille: 1, vue: [.8, .07, 1.05], haut: .02, bouge(m, t, a) {      // clic : il lève la trompe et balance ses défenses
    const g = geste(a, 4.6), b = sin(a * 2.3), r = 1 - g;
    m("torse", Z, .006 * sin(t * .9)); m("cou", Z, .015 * sin(t * .4) + .04 * g); m("cou", Y, .05 * sin(t * .3) * r + .08 * g * b); m("tete", Z, .025 * sin(t * .4 - .5) + .12 * g); m("tete", Y, .06 * sin(t * .3 - .5) * r + .16 * g * b);
    m("trompe1", Z, .04 * sin(t * .7) + .5 * g); m("trompe2", Z, .06 * sin(t * .7 - .6) + .6 * g); m("trompe3", Z, .08 * sin(t * .7 - 1.2) + g * (.6 + .1 * sin(a * 3))); m("trompe4", Z, .12 * sin(t * .7 - 1.8) + g * (.5 + .2 * sin(a * 3 - .6)));
    m("trompe1", X, .03 * sin(t * .5)); m("trompe3", X, .06 * sin(t * .5 - .9)); m("queue1", X, .1 * sin(t * 1.1)); m("queue2", X, .16 * sin(t * 1.1 - .7));
    for (const c of ["_G", "_D"]) m("oreille" + c, Y, (c === "_G" ? 1 : -1) * .1 * sin(t * .8)); } },
  aenocyon: { taille: 1, vue: [.95, .08, 1.02], haut: .03, bouge(m, t, a) {      // clic : il baisse la tête et montre les dents (modèle sculpté gueule ouverte : + .52 la ferme)
    const g = geste(a, 3.6), r = 1 - g;
    m("torse", Z, .008 * sin(t * 1.6) - .03 * g); m("cou", Z, .03 * sin(t * .5) - .22 * g); m("cou", Y, .1 * sin(t * .37) * r); m("tete", Z, .04 * sin(t * .6) + .16 * g + .012 * g * sin(a * 32)); m("tete", Y, .22 * sin(t * .37 - .5) * r + .12 * g * sin(a * 2));
    m("machoire", Z, .52 - .6 * g - .02 * g * sin(a * 9)); m("queue1", Y, .16 * sin(t * 1.2) * r); m("queue2", Y, .2 * sin(t * 1.2 - .7) * r); m("queue1", Z, -.25 * g);
    for (const c of ["_G", "_D"]) m("oreille" + c, Z, .35 * g + .05 * sin(t * .9)); } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, images: im, lus, haut, place, plante, bouquet, feuillage, piece, troue, percer, alea } = K, [mx, mz, rx, rz] = M.mare;
  const vide = corps(M, { smilodon: .9, columbi: 3.2, aenocyon: .9 }), bitume = (x, z) => Math.hypot((x - mx) / rx, (z - mz) / rz);
  const cherche = (r, ok = () => true) => { const x = alea(-W * .48, W * .48), z = alea(-D * .47, D * .47); return vide(x, z, r) && bitume(x, z) > 1.3 && Math.hypot(x - 6.6, z - 5.4) > .9 && Math.hypot(x + 7.9, z - .7) > 1.1 && ok(x, z) ? [x, z] : null; }, cotes = (x, z) => z < -D * .24 || Math.abs(x) > W * .43;

  etale(K); lus.aenocyon.traverse(o => { if (o.isMesh && o.material.map) o.material.color.set(0xd2dbe6); });      // pelage un peu moins roux

  /* Chênes verts de Californie, bas et larges */
  arbres(K, [[-8.4, -5.4, 5.6, .9], [7.2, -5.6, 6, .85], [1.6, -6.3, 5, .8]], { ecorce: im["neo/ecorce"], bois: 0xe0d8cc, feuille: plante(0xf4f6dc, .012, .75, im["labrea/chene"]), taille: .8 });
  /* Genévriers : des cônes touffus depuis le sol */
  const gen = bouquet(Array.from({ length: 62 }, (_, i) => { const s = i / 62, a = i * 2.4, r = .5 * Math.pow(1 - s, .8); return { o: V(cos(a) * r * .5, .05 + s * 1.75, sin(a) * r * .5), a: a + alea(-.4, .4), el: .35 + s * 1, l: alea(.5, .72) * (1.1 - .45 * s), w: alea(.42, .58) * (1.1 - .4 * s), chute: alea(-.3, .3), tour: alea(-.6, .6) }; }));
  place(9, k => { const q = cherche(1.9, (x, z) => (z < -D * .3 || Math.abs(x) > W * .44) && Math.abs(x) > 2.5); return q && [...q, alea(.9, 1.6)]; }, gen, plante(0xe6ead0, .01, .85, im["labrea/genevrier"]));
  /* Armoises : buissons gris-vert */
  const arm = bouquet(Array.from({ length: 60 }, () => { const a = alea(2 * PI), r = alea(.22); return { o: V(cos(a) * r, alea(.08), sin(a) * r), a, el: alea(.4, 1.45), l: alea(.4, .75), w: alea(.2, .3), chute: alea(-.2, .4), tour: alea(-.6, .6) }; }));
  place(44, () => { const q = cherche(2.3, (x, z) => cotes(x, z) || z > 5.2 || Math.abs(x) > 8.2); return q && [...q, alea(.6, 1.15), .85]; }, arm, plante(0xf0f2e6, .03, .95, im["labrea/genevrier"]));
  /* Herbes sèches */
  const fin = c => { const m = plante(c, .06, .85, im["neo/herbe"]); m.alphaTest = .6; return m; }, herbe = bouquet(Array.from({ length: 7 }, () => { const a = alea(2 * PI), d = alea(.3), l = alea(.6, .95); return { o: V(cos(a) * d, -.03, sin(a) * d), a: alea(2 * PI), el: alea(1.2, 1.5), l, w: l * .65, chute: alea(.15, .5), tour: alea(-.3, .3) }; })),
    ras = feuillage(Array.from({ length: 44 }, () => { const a = alea(2 * PI), d = alea(.2), p = alea(.12, .75); return [V(cos(a) * d, -.02, sin(a) * d), V(cos(a) * p, 1, sin(a) * p).normalize(), alea(.2, .45), alea(.006, .011), alea(.75, 1.2)]; }));
  place(330, () => { const q = cherche(1.2, (x, z) => z < -D * .1 || Math.abs(x) > W * .38); return q && [...q, alea(.6, 1.1)]; }, herbe, fin(0xf2dfb2));
  place(620, () => { const q = cherche(.75); return q && [...q, alea(.35, .9)]; }, ras, plante(0xc9ab6c, .12, .85));

  /* L'asphalte : noir, lisse et collant, une grande nappe et deux petits suintements ; feuilles mortes prises dedans */
  const nappe = (x, z, a, b) => { const e = K.mare(x, z, a, b, 0x070605); Object.assign(e.material, { opacity: 1, roughness: .42, bumpScale: .12, envMapIntensity: .3 });
    e.material.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace("#include <opaque_fragment>", "outgoingLight = min(outgoingLight, vec3(.05, .05, .055));\n#include <opaque_fragment>"); };      // reste noir même à contre-jour
    const p = e.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const u = Math.atan2(p.getZ(i) / b, p.getX(i) / a), k = 1 + .09 * sin(u * 3 + x) + .06 * sin(u * 5 + 2) + .03 * sin(u * 9); p.setX(i, p.getX(i) * k); p.setZ(i, p.getZ(i) * k); } return e; };
  { const e = nappe(mx, mz, rx * 1.12, rz * 1.12); e.position.y += W * .006;
    const f = new T.PlaneGeometry(.09, .05), o = new T.Object3D(), n = 260, l = new T.InstancedMesh(f, new T.MeshStandardMaterial({ color: 0x8a6a40, roughness: .9, side: T.DoubleSide }), n); for (let i = 0; i < n; i++) { const a = alea(2 * PI), d = Math.sqrt(alea(.25, 1)) * .98; o.position.set(mx + cos(a) * rx * d, e.position.y + .012, mz + sin(a) * rz * d); o.rotation.set(-PI / 2 + alea(-.25, .25), alea(-.2, .2), alea(6.3)); o.scale.setScalar(alea(.6, 1.6)); o.updateMatrix(); l.setMatrixAt(i, o.matrix); l.setColorAt(i, new T.Color().setHSL(.09, .35, alea(.25, .6))); } l.receiveShadow = true; scene.add(l); }
  const roc = piece("rocher"); roc.material.color.set(0xd0c2a8); place(20, k => { const q = cherche(1.1); return q && [...q, k < 4 ? alea(.25, .42) : alea(.05, .15), .7, .03]; }, roc.geometry, roc.material);
}
