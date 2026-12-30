/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Arbres à larges cimes, communs aux vitrines paris et labrea : tronc et branches d'un seul maillage, rameaux feuillus au bout. */
import { sin, cos, PI } from "../outils.js";

/* liste : [x, z, hauteur, étalement (0 = élancé, 1 = très large)] ; feuille : matériau de K.plante ; taille : longueur d'un rameau en unités */
export function arbres(K, liste, { ecorce, bois = 0xffffff, feuille, taille = 1 }) {
  const { T, V, scene, haut, place, bouquet, troue, percer, alea } = K, P = [], U = [], I = [], bouts = [];
  const tube = (pts, r0, r1) => { const n = 9, k = P.length / 3; pts.forEach((p, i) => { const s = i / (pts.length - 1), d = pts[Math.min(i + 1, pts.length - 1)].clone().sub(pts[Math.max(0, i - 1)]).normalize(), u = V(d.y, -d.x, .01).normalize(), v = d.clone().cross(u), r = r0 + (r1 - r0) * s;
      for (let j = 0; j <= n; j++) { const a = j / n * 2 * PI, q = r * (1 + .1 * sin(a * 3 + i)); P.push(p.x + (u.x * cos(a) + v.x * sin(a)) * q, p.y + (u.y * cos(a) + v.y * sin(a)) * q, p.z + (u.z * cos(a) + v.z * sin(a)) * q); U.push(j / n * 2, i * .5); } });
    for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < n; j++) { const b = k + i * (n + 1) + j; I.push(b, b + n + 1, b + 1, b + 1, b + n + 1, b + n + 2); } };
  const pousse = (o, d, l, r, niveau, large, e) => { const pts = [o.clone()], q = o.clone(), c = d.clone(), n = 6; for (let i = 0; i < n; i++) { q.addScaledVector(c, l / n); pts.push(q.clone()); c.add(V(alea(-.17, .17), alea(-.02, .1), alea(-.17, .17))).normalize(); } tube(pts, r, r * .5);
    if (niveau === 0) { for (const i of [3, 4, 5, 6]) bouts.push([pts[i], e * alea(.8, 1.3)]); return; }
    const m = niveau === 2 ? 6 : 3; for (let i = 0; i < m; i++) { const a = i / m * 2 * PI + alea(1), h = (niveau === 2 ? alea(.5, 1.6) : alea(.1, 1.2)) * (1 - .65 * large); pousse(pts[n - (i % 3 === 2 ? 1 : 0)], V(cos(a), h, sin(a)).normalize(), l * alea(.6, .85) * (1 + .4 * large), r * .5, niveau - 1, large, e); } };
  for (const [x, z, h, large = 0] of liste) { const y = haut(x, z), k = h / 5; tube([V(x, y - .15, z), V(x + .03, y + .3 * k, z), V(x + .06, y + .9 * k, z)], .42 * k, .24 * k); pousse(V(x + .05, y + .7 * k, z), V(alea(-.14, .14), 1, .04).normalize(), h * (.42 - .16 * large), .25 * k, 2, large, k); }
  ecorce.wrapS = ecorce.wrapT = T.RepeatWrapping;
  const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new T.Float32BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals();
  const m = new T.Mesh(g, troue(new T.MeshStandardMaterial({ map: ecorce, bumpMap: ecorce, bumpScale: 4, roughness: .95, color: bois }), percer, "roc")); m.castShadow = m.receiveShadow = true; scene.add(m);
  const cime = bouquet(Array.from({ length: 12 }, (_, i) => ({ o: V(alea(-.25, .25), alea(-.14, .22), alea(-.25, .25)), a: i * 2.4, el: alea(-.7, 1.3), l: taille * alea(.6, 1), w: taille * alea(.55, .85), chute: alea(.2, .9), tour: alea(-1.1, 1.1) })));
  place(bouts.length, k => { const [p, s] = bouts[k]; return [p.x, p.z, s, 1, haut(p.x, p.z) - p.y]; }, cime, feuille);
}
/* Étale le fond peint sur un plus grand arc (4 = le quart de tour du moteur) : la jointure en miroir sort du champ des gros plans */
export function etale(K, tour = 3) {
  const { M, W, scene, images } = K, f = images[M.fond], k = 4 / tour, h = PI * W * 1.02 / 2 * 9 / 16, H = W * 2.85 / h / k;
  f.repeat.set(tour, H); f.offset.set(2.5 - tour / 2, -(H - 1) / 2); scene.traverse(o => { if (o.isMesh && o.material.map === f) o.position.y = M.cam.y + h * k * .13; });
}
/* Garde les corps dégagés : distance au segment de chaque animal (demi-longueurs données) */
export const corps = (M, demi) => (x, z, r) => Object.entries(M.animaux).every(([n, a]) => { const c = cos(a.cap), s = -sin(a.cap), u = Math.max(-demi[n], Math.min(demi[n], (x - a.p[0]) * c + (z - a.p[2]) * s)); return Math.hypot(x - a.p[0] - u * c, z - a.p[2] - u * s) > r; });
