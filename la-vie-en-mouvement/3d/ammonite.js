/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Le mouvement commun aux sept ammonites. Au clic : l'animal rentre dans sa coquille, puis ressort.
   axe et recul : la rotation qui fait glisser le corps dans la loge ; f, h, l : l'avant, le haut et le côté de l'ouverture (relevés sur le modèle Blender)
   courbe : de combien la tête et les bras se plient quand l'animal rentre, si la loge est en crochet */
import { Z, geste, sin, cos, PI } from "./outils.js";
const vec = ([x, y, z]) => ({ x, y, z }), croix = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
export function ammonite({ axe = [0, 0, -1], recul, courbe = 0, f = [.883, .469, 0], h = [-.469, .883, 0], l = [0, 0, -1] }) {
  const A = vec(axe), H = vec(croix(f, h)), bras = [78, 42, 6, -30, -64].flatMap((d, i) => [["_G", 1], ["_D", -1]].map(([k, w]) => { const s = sin(d * PI / 180), c = cos(d * PI / 180); return { i, k, w, x: vec(croix(f, h.map((v, j) => v * s + l[j] * w * c))) }; }));
  return (m, t, a) => {
    const g = geste(a, 4.2);
    m("coquille", Z, .05 * sin(t * .7) - .06 * g);                                   // la coquille se balance, comme suspendue dans l'eau
    m("corps", A, recul * g + .03 * recul * (1 - g) * (1 + sin(t * 1.4)));              // la respiration
    m("tete", H, .04 * (1 - g) * sin(t * .6)); if (courbe) m("tete", A, -courbe * g);
    for (const { i, k, w, x } of bras) { const n = (1 - g) * sin(t * 1.2 + i * 1.3 + w); m(`bras${i}a` + k, x, .1 * n - .42 * g); m(`bras${i}b` + k, x, .16 * n - .1 * g); if (courbe) { m(`bras${i}a` + k, A, -courbe * g); m(`bras${i}b` + k, A, -courbe * g); } }
  };
}
