/* Aramis (Moyen Awash, Éthiopie), il y a 4,4 millions d'années : un bois frais et humide sur une plaine inondable. Unité : le mètre. */
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
import { bete as ardi } from "../especes3d/ardi.js";
import { cherche as chercher, arbres, tubes, ecorce, herbe } from "./hom_commun.js";

const TRONC = .2, CAP = PI + .22, SINGE = [1.15, -.35];      // rayon du tronc couché, sa direction, la place du singe

export const milieu = {
  large: 6.6, prof: 4.5, eau: false, regle: [1, "1 m"], brume: [0x9aa392, .045], sol: [0xffffff, 0xd2b8a2],
  cam: { r: 6.5, az: .02, el: .11, y: .78 }, echelle: ["humain", 1.75, "1,75 m", [-2.55, .2]],
  decor: ["ardi/fond", "tri/sol", "neo/branche", "neo/ecorce", "palme"], fond: "ardi/fond", terre: "tri/sol", trame: [3.6, 2.4],
  lumiere: { ciel: 0xd3dcd8, terre: 0x5e4a35, force: 1, contre: 0xffdcae, contreForce: 1.5, spot: 0xffefd2 },
  animaux: { ardi: { p: [-1.25, 0, .55], cap: -.38 }, kuseracolobus: { p: [SINGE[0], TRONC * 1.8, SINGE[1]], cap: CAP } },
};
const demi = { ardi: .1, kuseracolobus: 1.5 };

export const betes = {
  ardi,
  kuseracolobus: { taille: 1, vue: [.75, .08, .95], bouge(m, t, a) {      // clic : il tend la main devant lui et balance la queue
    const g = geste(a, 4), r = 1 - g, b = g * (.6 + .4 * sin(a * 2.6));
    m("torse", Z, .01 * sin(t * 1.4)); m("cou", Y, .14 * sin(t * .4) * r); m("tete", Y, .24 * sin(t * .4 - .4) * r + .3 * g * sin(a * 1.8)); m("tete", Z, .05 * sin(t * .6) - .12 * g); m("tete", X, .06 * sin(t * .33));
    m("bras_G", Z, .95 * b); m("avantbras_G", Z, .35 * g - .5 * (g - b)); m("main_G", Z, -.5 * g);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .08 * sin(t * .9 - i * .6) + .16 * g * sin(a * 2.8 - i * .6)); m("queue" + i, Z, .03 * sin(t * .7 - i * .5)); } } },
};

export function decor(K) {
  const { T, V, W, D, scene, images: im, lus, haut, place, plante, bouquet, touffe, roc, alea, toile, garde, spot } = K, trouve = chercher(K, demi);
  const fond = (x, z) => z < -D * .22 || Math.abs(x) > W * .42, bois = ecorce(K, im["neo/ecorce"], 0xd2c6b4), vert = plante(0x9db07c, .04, .75, im["neo/branche"]);
  lus.kuseracolobus.traverse(o => { if (o.isMesh && o.material.map) o.material.color.set(0xc6d2e2); });      // pelage moins roux
  /* Figuiers et micocouliers */
  arbres(K, [[-2.5, -1.5, 3.6, .15], [-.7, -1.85, 3.9, .13], [1.6, -1.8, 3.7, .16], [2.95, -.9, 3.2, .11]], bois, vert);
  const bu = bouquet(Array.from({ length: 22 }, () => { const a = alea(2 * PI), r = alea(.3); return { o: V(cos(a) * r, alea(.3), sin(a) * r), a, el: alea(.2, 1.35), l: alea(.5, .9), w: alea(.45, .8), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
  place(30, () => { const q = trouve(.75, fond); return q && [...q, alea(.35, .75)]; }, bu, vert);
  place(5, () => { const q = trouve(.9, fond); return q && [...q, alea(.5, .8)]; }, touffe(11, 1, .85, [.4, 1.35], .7), plante(0xa3b083, .03, .7, im.palme));
  /* Le tronc couché où marche le singe, et du bois tombé */
  { const B = tubes(K), [x, z] = SINGE, y = haut(x, z) + TRONC * .82, c = cos(CAP), s = -sin(CAP); B.ajoute([-1.7, -1, -.4, .2, .8, 1.25].map((u, i) => V(x + c * u, y + (i === 0 ? -.03 : 0), z + s * u)), TRONC * 1.02, TRONC * .97);
    for (const [u, k, dy] of [[-1.7, -1, -.03], [1.25, 1, 0]]) { const bout = (l, h, w) => V(x + c * (u + k * l) - s * w, y + dy + h, z + s * (u + k * l) + c * w); B.ajoute([bout(0, 0, 0), bout(.07, -.02, .01)], TRONC, TRONC * .72); B.ajoute([bout(.05, -.03, .01), bout(.2, -.07, .03)], TRONC * .75, .02); B.ajoute([bout(.04, .05, -.05), bout(.17, .08, -.07)], .07, .008); }      // bouts cassés, pas sciés
    for (const [bx, bz, a, l, r] of [[-2.2, 1.55, .3, .9, .045], [.6, 1.6, -.2, .7, .03], [-.3, -.9, .5, 1, .05]]) { const h = haut(bx, bz) + r * .6; B.ajoute([V(bx, h, bz), V(bx + cos(a) * l * .5, h + .01, bz + sin(a) * l * .5), V(bx + cos(a) * l, h - .01, bz + sin(a) * l)], r, r * .6); }
    const m = new T.Mesh(B.forme(), bois); m.castShadow = m.receiveShadow = true; scene.add(m);
  }
  /* Sol herbeux, par taches */
  const ras = herbe(K), clair = plante(0x93a055, .12, .85), sec = plante(0xb8a566, .12, .85);
  place(620, () => { const q = trouve(.42, (x, z) => K.relief(x * .9 + 5, z * .9 + 3) > .44); return q && [...q, alea(.18, .42)]; }, ras, clair, false); place(240, () => { const q = trouve(.42); return q && [...q, alea(.15, .36)]; }, ras, sec, false);
  roc.material.color.set(0xb59a86); place(18, () => { const q = trouve(.5); return q && [...q, alea(.015, .05), .7, .01]; }, roc.geometry, roc.material);
  spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(6px)"; for (let i = 0; i < 130; i++) { x.fillStyle = `rgba(44,52,44,${alea(.1, .28)})`; x.beginPath(); x.ellipse(alea(w), alea(w), alea(8, 32), alea(5, 15), alea(6), 0, 7); x.fill(); } }));      // lumière tachetée
}
