/* Conglomérat de Meudon (Bassin parisien), début de l'Éocène : une basse plaine subtropicale, au bord d'une rivière. Pas d'herbe. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as gastornis } from "../especes3d/gastornis.js";
import { arbres, corps, etale } from "./bois_commun.js";

export const milieu = {
  large: 13, prof: 9, eau: false, regle: [1, "1 m"], brume: [0xb8a98c, .02], sol: [0xf4e6d4, 0xb8a68c],
  cam: { r: 12.6, az: .02, el: .12, y: 1.35 }, mare: [3.5, 3.1, 2.7, 1.15], echelle: ["humain", 1.75, "1,75 m", [-5, 2.3]],
  decor: ["paris/fond", "paris/feuille", "sol", "neo/branche", "neo/ecorce"], fond: "paris/fond", terre: "sol", trame: [5, 3.5],
  lumiere: { ciel: 0xd6dadb, terre: 0x5c4a36, force: 1, contre: 0xffd09a, contreForce: 1.7, spot: 0xffecd0 },
  animaux: { gastornis: { p: [-2.5, 0, .1], cap: -.22 }, coryphodon: { p: [2, 0, -.2], cap: PI + .2 } },
};

export const betes = {
  gastornis,
  coryphodon: { taille: 1, vue: [.9, .1, 1.02], bouge(m, t, a) {      // clic : il relève la tête et ouvre la gueule, ce qui dégage ses courtes défenses (modèle sculpté gueule ouverte : + .16 la ferme)
    const g = geste(a, 3.8), r = 1 - g;
    m("torse", Z, .008 * sin(t * 1.1)); m("cou", Z, .03 * sin(t * .45) - .05 + .14 * g); m("cou", Y, .08 * sin(t * .33) * r); m("tete", Z, .035 * sin(t * .45 - .5) + .16 * g); m("tete", Y, .14 * sin(t * .33 - .5) * r + .12 * g * sin(a * 1.9));
    m("machoire", Z, .16 + .004 * sin(t * .9) - .42 * g + .03 * g * sin(a * 7)); m("queue1", X, .2 * sin(t * 1.3)); m("queue2", X, .25 * sin(t * 1.3 - .7)); } },
};

export function decor(K) {
  const { T, V, M, W, D, scene, images: im, haut, place, plante, bouquet, piece, troue, percer, alea, toile, garde, spot } = K, [mx, mz, rx, rz] = M.mare;
  const vide = corps(M, { gastornis: .8, coryphodon: 1.25 }), eau = (x, z) => Math.hypot((x - mx) / rx, (z - mz) / rz);
  const cherche = (r, ok = () => true) => { const x = alea(-W * .48, W * .48), z = alea(-D * .47, D * .47); return vide(x, z, r) && eau(x, z) > 1.2 && Math.hypot(x + 5, z - 2.3) > .9 && ok(x, z) ? [x, z] : null; }, cotes = (x, z) => z < -D * .24 || Math.abs(x) > W * .41;

  etale(K, 2.6);

  /* Forêt-galerie à feuilles larges, et arbres de la famille des légumineuses, à feuilles composées (l'arbre à ambre) */
  arbres(K, [[-5.3, -3.2, 5.4, .3], [-2.7, -3.9, 4.6, .2], [5.6, -3.7, 4.4, .35]], { ecorce: im["neo/ecorce"], bois: 0xf0e6d2, feuille: plante(0xd6e0b4, .02, .8, im["neo/branche"]), taille: .85 });
  arbres(K, [[3.1, -3.7, 4.9, .7], [-5.9, -.6, 3.6, .6]], { ecorce: im["neo/ecorce"], bois: 0xf4ead6, feuille: plante(0xf2f6d2, .03, .75, im["paris/feuille"]), taille: .8 });
  /* Sous-bois : jeunes pousses des mêmes arbres */
  const pied = (n, l) => bouquet(Array.from({ length: n }, () => { const a = alea(2 * PI), r = alea(.2); return { o: V(cos(a) * r, alea(.15), sin(a) * r), a, el: alea(.35, 1.35), l: l * alea(.65, 1.05), w: l * alea(.6, .9), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
  place(34, () => { const q = cherche(1.3, cotes); return q && [...q, alea(.6, 1.15)]; }, pied(16, .9), plante(0xc3d0a0, .04, .8, im["neo/branche"]));
  place(26, () => { const q = cherche(1.1, (x, z) => cotes(x, z) || (z > 3 && x < 0)); return q && [...q, alea(.4, .85)]; }, pied(11, .9), plante(0xe2ebc0, .05, .75, im["paris/feuille"]));
  /* Une branche tombée et quelques galets (le conglomérat) */
  { const c = troue(new T.MeshStandardMaterial({ map: im["neo/ecorce"], color: 0xa4937c, roughness: .95 }), percer, "roc"), b = new T.Mesh(new T.CylinderGeometry(.07, .13, 2.6, 14, 6), c), p = b.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setX(i, p.getX(i) + .1 * sin(p.getY(i) * 1.7)); b.geometry.computeVertexNormals(); b.position.set(-2.2, haut(-2.2, 3.3) + .09, 3.3); b.rotation.set(0, .22, PI / 2); b.castShadow = b.receiveShadow = true; scene.add(b); }
  const roc = piece("rocher"); place(46, k => { const a = alea(2 * PI), d = alea(1.02, 1.5), x = mx + cos(a) * rx * d, z = mz + sin(a) * rz * d; return vide(x, z, .75) && Math.abs(x) < W * .48 && z < D * .47 ? [x, z, k < 5 ? alea(.14, .24) : alea(.03, .1), .7, .01] : null; }, roc.geometry, roc.material);

  { const e = K.mare(mx, mz, rx * 1.2, rz * 1.2, 0x3a3326); e.position.y += W * .006; Object.assign(e.material, { bumpScale: .12, roughness: .05, envMapIntensity: 1.2 }); }      // un bras de la rivière
  spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(6px)"; for (let i = 0; i < 150; i++) { x.fillStyle = `rgba(48,46,36,${alea(.1, .28)})`; x.beginPath(); x.ellipse(alea(w), alea(w), alea(8, 34), alea(4, 15), alea(6), 0, 7); x.fill(); } }));      // lumière tachetée
}
