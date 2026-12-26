import { Y, Z, geste, sin, cos } from "../outils.js";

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

/* Copie immobile d'un animal, en pose de repos : pour en semer d'autres individus dans le décor avec place() */
export function fige({ T, V, lus, troue, percer }, nom) {
  const s = lus[nom]; s.updateMatrixWorld(true); let k; s.traverse(o => { if (o.isMesh && (!k || o.geometry.attributes.position.count > k.geometry.attributes.position.count)) k = o; }); k.skeleton?.update();
  const g = k.geometry.clone(), n = g.attributes.position.count, P = new Float32Array(n * 3), v = V(); for (let i = 0; i < n; i++) k.getVertexPosition(i, v).applyMatrix4(k.matrixWorld).toArray(P, i * 3);
  g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.deleteAttribute("skinIndex"); g.deleteAttribute("skinWeight"); return [g, troue(k.material.clone(), percer, "roc")];
}
