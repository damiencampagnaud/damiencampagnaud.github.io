/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Tout début du Trias, bassin du Karoo (Afrique du Sud) : plaine semi-aride juste après la crise. Unité : le mètre.
   Plantes trouvées dans ces couches : prêles (Paracalamites), Glossopteris, bois de conifère (Agathoxylon). Rares et près de l'eau. */
import { X, Y, Z, geste, sin } from "../outils.js";
import { bete as lystrosaurus } from "../especes3d/lystrosaurus.js";
import { ecorce, pose } from "./car.js";

export const milieu = {
  large: 8.4, prof: 5.7, regle: [1, "1 m"], brume: [0xc0a68c, .034], sol: [0xf6d8c0, 0xb7b294],
  cam: { r: 8.2, az: .02, el: .14, y: .8 }, mare: [2.35, 1.75, 1.25, .5], echelle: ["humain", 1.75, "1,75 m", [-3.35, -.7]],
  decor: ["karoo/fond", "groenland_d/sol", "karoo/glossopteris", "car/calamite", "ecorce"], fond: "karoo/fond", terre: "groenland_d/sol", trame: [4.6, 3.1],
  lumiere: { ciel: 0xdcdcd6, terre: 0x7a4e38, force: 1, contre: 0xffc890, contreForce: 2, spot: 0xffeed2 },
  animaux: { lystrosaurus: { p: [-1.4, 0, 1.3], cap: .3 }, proterosuchus: { p: [.75, 0, -.75], cap: 3.38 } }
};

export const betes = {
  lystrosaurus,
  proterosuchus: { taille: 1, appui: true, vue: [.8, .12, .84], haut: .06, bouge(m, t, a) {      // clic : il lève la tête, ouvre la gueule et balaie l'air de côté. Modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 3.8), r = .012 * sin(t * 1.1), k = .6 + .4 * sin(a * 4);
    m("torse", Z, r); m("cou1", Z, -r + .16 * g); m("cou2", Z, .02 * sin(t * .6) + .06 * g); m("tete", Z, .03 * sin(t * .6 - .5) - .04 * g); m("machoire", Z, .306 - .004 * sin(t * 1.1) - .42 * g * k);
    m("cou1", Y, .09 * sin(t * .4) * (1 - g) + .16 * g * sin(a * 2.4)); m("cou2", Y, .08 * sin(t * .4 - .4) * (1 - g) + .14 * g * sin(a * 2.4 - .4)); m("tete", Y, .1 * sin(t * .4 - .8) * (1 - g) + .1 * g * sin(a * 2.4 - .8));
    for (let i = 1; i < 6; i++) m("queue" + i, Y, .07 * sin(t * .7 - i * .6) + .11 * g * sin(a * 2.4 - i * .6));
  } }
};

export function decor(K) {
  const { T, V, M, scene, images: im, haut, place, plante, bouquet, piece, alea, libre, bord } = K, [mx, mz, rx, rz] = M.mare;
  const sec = q => q && Math.hypot((q[0] - mx) / rx, (q[1] - mz) / rz) > 1.2 ? q : null;
  /* Quelques prêles et pousses de Glossopteris au bord de l'eau */
  const pr = bouquet(Array.from({ length: 5 }, () => { const l = alea(.6, 1); return { o: V(alea(-.2, .2), 0, alea(-.2, .2)), a: alea(6.3), el: alea(1.4, 1.56), l, w: l * .36, chute: .06 }; }));
  pose(K, pr, plante(0xc3cf9a, .03, .7, im["car/calamite"]), [[3.75, 1.3, .85], [3.9, 1.75, .6], [3.55, .9, 1], [3.95, .95, .75], [3.1, .95, .6], [.95, 2.3, .4], [1.2, 2.45, .32]].map(([x, z, h]) => [x, haut(x, z) - .02, z, alea(6), h]));
  const gl = bouquet(Array.from({ length: 22 }, (_, i) => { const y = .12 + .5 * (i / 22); return { o: V(0, y, 0), a: i * 2.4, el: alea(.35, .75) + .6 * i / 22, l: alea(.34, .46), w: .1, chute: alea(.4, .9), tour: alea(-.2, .2) }; })), pieds = [[3.35, 1.0, .62], [3.0, .7, .45], [3.85, .75, .75], [3.7, 2.3, .4], [-3.75, -2.2, .7], [-3.4, -2.45, .5]].map(([x, z, e]) => [x, haut(x, z) - .02, z, alea(6), e]);
  pose(K, gl, plante(0xb2cc98, .03, .7, im["karoo/glossopteris"]), pieds);
  const tige = new T.CylinderGeometry(.008, .018, .66, 8, 1, true); tige.translate(0, .33, 0); pose(K, tige, new T.MeshStandardMaterial({ color: 0x6a5a40, roughness: .9 }), pieds);
  /* Tronc de conifère apporté par une crue, à demi enfoui */
  const bois = new T.CylinderGeometry(.13, .19, 3, 24, 24), p = bois.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), k = 1 + .08 * sin(Math.atan2(p.getZ(i), p.getX(i)) * 5 + y * 2); p.setXYZ(i, p.getX(i) * k + .05 * sin(y * 1.7), y, p.getZ(i) * k); } bois.computeVertexNormals();
  const o = new T.Mesh(bois, ecorce(K, "ecorce", 2, 5)); o.material.color.set(0xb9a48e); o.position.set(-2.35, haut(-2.35, -1.95) + .08, -1.95); o.rotation.set(0, .22, Math.PI / 2 - .02); o.castShadow = o.receiveShadow = true; scene.add(o);
  /* Nodules calcaires et cailloux */
  const r = piece("rocher"); r.material.color.set(0xcdb49a);
  place(80, k => { const q = sec(bord(.8)()); return q && [q[0], q[1], k < 6 ? alea(.09, .16) : alea(.012, .05), .7, .01]; }, r.geometry, r.material);
  Object.assign(K.mare(mx, mz, rx * 1.35, rz * 1.35, 0x27444a).material, { roughness: .04, envMapIntensity: 1.3, bumpScale: .12 });
}
