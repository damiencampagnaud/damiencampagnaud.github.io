/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { Y, Z, geste, sin, cos, PI } from "../outils.js";

/* Partagé par les fonds marins du Cambrien (milieux3d.js), baltique et alice */

/* Un trilobite posé sur le fond : n paires de pattes en vague ; au clic, il soulève la tête et balaie l'eau de ses antennes */
export const marche = n => (m, t, a) => {
  const g = geste(a, 4.4), v = t * 2;
  m("corps0", Z, .01 * sin(t * .8) + .13 * g); m("corps1", Z, -.12 * g); for (let i = 1; i < 5; i++) m("corps" + i, Z, .04 * g * sin(a * 4 - i * .9));      // la queue reste à plat
  for (let i = 0; i < n; i++) for (const [c, p] of [["_G", 0], ["_D", .5]]) m("patte" + String(i).padStart(2, "0") + c, Z, (.1 + .3 * g) * sin(v - i * .55 + p + 3 * g * a));
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("antenne1" + c, Y, s * (.12 * sin(t * .9 + s) + .25 * g * (.4 + sin(a * 3)))); m("antenne2" + c, Y, s * (.15 * sin(t * .9 - .8 + s) + .3 * g * (.3 + sin(a * 3 - .8)))); m("antenne1" + c, Z, .1 * sin(t * .7 + s) + .15 * g); }
};

/* Écarte (angle > 0) un bras planté sur un animal debout ; u = [cos, sin] de son azimut dans le modèle, y vers la gauche */
export const ecarte = (m, os, az, angle) => m(os, { x: -sin(az), y: 0, z: -cos(az) }, angle);

/* L'eau trouble autour d'un petit animal : des voiles l'un derrière l'autre, invisibles de l'extérieur, qui estompent le fond de la vitrine quand on le regarde de près */
export function trouble({ T, scene }, x, z, bas, haut, rayons, couleur) {
  for (const r of rayons) { const m = new T.Mesh(new T.CylinderGeometry(r, r, haut - bas, 40, 1, true), new T.MeshBasicMaterial({ color: couleur, side: T.BackSide, transparent: true, opacity: .34, depthWrite: false, fog: false })); m.position.set(x, (bas + haut) / 2, z); m.renderOrder = 10 - r; scene.add(m); }
}

/* Copie immobile d'un animal, en pose de repos : pour en semer d'autres individus dans le décor avec place() */
export function fige({ T, V, lus, troue, percer }, nom) {
  const s = lus[nom]; s.updateMatrixWorld(true); let k; s.traverse(o => { if (o.isMesh && (!k || o.geometry.attributes.position.count > k.geometry.attributes.position.count)) k = o; }); k.skeleton?.update();
  const g = k.geometry.clone(), n = g.attributes.position.count, P = new Float32Array(n * 3), v = V(); for (let i = 0; i < n; i++) k.getVertexPosition(i, v).applyMatrix4(k.matrixWorld).toArray(P, i * 3);
  g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.deleteAttribute("skinIndex"); g.deleteAttribute("skinWeight"); return [g, troue(k.material.clone(), percer, "roc")];
}

/* Plusieurs formes réunies en une seule */
export function joint(T, G) { const g = new T.BufferGeometry(), I = []; let k = 0; for (const o of G) { for (const i of o.index.array) I.push(i + k); k += o.attributes.position.count; }
  for (const [n, d] of [["position", 3], ["normal", 3], ["uv", 2], ["color", 3]]) g.setAttribute(n, new T.Float32BufferAttribute(G.flatMap(o => Array.from(o.attributes[n].array)), d)); g.setIndex(I); return g; }
/* Crinoïde (lys de mer) : tige d'articles empilés, calice, couronne de bras. Hauteur 1 */
export function crinoide({ T, V, bouquet, alea }, bras, ouvert) {
  const tige = new T.CylinderGeometry(.012, .015, .74, 7, 56, true), P = tige.attributes.position, n = P.count, C = [];
  for (let i = 0; i < n; i++) { const y = P.getY(i) + .32; P.setXYZ(i, P.getX(i) + .07 * y + .035 * sin(y * 7), y, P.getZ(i) + .03 * sin(y * 5)); tige.attributes.uv.setXY(i, .5, .07); const v = (i / 8 | 0) % 2 ? .95 : .5; C.push(v, v, v); } tige.setAttribute("color", new T.Float32BufferAttribute(C, 3));
  const cal = new T.SphereGeometry(.027, 12, 8); cal.scale(1, 1.25, 1); cal.translate(.05, .7, 0); const m = cal.attributes.position.count; for (let i = 0; i < m; i++) cal.attributes.uv.setXY(i, .5, .07); cal.setAttribute("color", new T.Float32BufferAttribute(new Float32Array(m * 3).fill(.8), 3));
  return joint(T, [tige, cal, bouquet(Array.from({ length: bras }, (_, i) => ({ o: V(.05, .71, 0), a: i / bras * 2 * PI, el: ouvert * alea(.9, 1.1), l: alea(.3, .37), w: .062, chute: alea(-.7, -.2) })))]);
}
/* Brachiopode : une coquille côtelée, posée sur le fond. Largeur 1 */
export function brachiopode({ T }) {
  const g = new T.SphereGeometry(.5, 40, 12), q = g.attributes.position, C = [], cote = (x, z) => cos(Math.atan2(z, x + .5) * 34);
  for (let i = 0; i < q.count; i++) { const x = q.getX(i), z = q.getZ(i), k = cote(x, z), v = .725 + .225 * k; C.push(v, v * .88, v * .74); q.setXYZ(i, x, q.getY(i) * (.5 + .04 * k), z * (.85 + .5 * x)); }
  g.setAttribute("color", new T.Float32BufferAttribute(C, 3)); g.computeVertexNormals(); return g;
}
