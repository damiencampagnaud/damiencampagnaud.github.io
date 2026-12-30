/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Commun à maurice.js, ardi.js et lucy.js : arbres, touffes d'herbe et recherche d'un endroit dégagé */
const { sin, cos, PI } = Math;

/* Un point libre du socle, loin du corps des animaux (demi = demi-longueurs), de la mare et du repère d'échelle */
export const cherche = ({ alea, M, W, D }, demi) => (r, ok = () => true) => {
  const x = alea(-W * .48, W * .48), z = alea(-D * .47, D * .47), [ex, ez] = M.echelle[3];
  const loin = Object.entries(M.animaux).every(([n, a]) => { const c = cos(a.cap), s = -sin(a.cap), u = Math.max(-demi[n], Math.min(demi[n], (x - a.p[0]) * c + (z - a.p[2]) * s)); return Math.hypot(x - a.p[0] - u * c, z - a.p[2] - u * s) > r; });
  return loin && (!M.mare || Math.hypot((x - M.mare[0]) / M.mare[2], (z - M.mare[1]) / M.mare[3]) > 1.15) && Math.hypot(x - ex, z - ez) > W * .05 && ok(x, z) ? [x, z] : null; };

/* Des tubes réunis en un seul maillage : troncs, branches, racines */
export function tubes({ T, V }) { const P = [], U = [], I = [], n = 9;
  return { ajoute(pts, r0, r1) { const k = P.length / 3; pts.forEach((p, i) => { const s = i / (pts.length - 1), d = pts[Math.min(i + 1, pts.length - 1)].clone().sub(pts[Math.max(0, i - 1)]).normalize(), u = V(d.y, -d.x, .01).normalize(), v = d.clone().cross(u), r = r0 + (r1 - r0) * s;
      for (let j = 0; j <= n; j++) { const a = j / n * 2 * PI, q = r * (1 + .09 * sin(a * 3 + i)); P.push(p.x + (u.x * cos(a) + v.x * sin(a)) * q, p.y + (u.y * cos(a) + v.y * sin(a)) * q, p.z + (u.z * cos(a) + v.z * sin(a)) * q); U.push(j / n * 2, i * .5); } });
      for (let i = 0; i < pts.length - 1; i++) for (let j = 0; j < n; j++) { const b = k + i * (n + 1) + j; I.push(b, b + n + 1, b + 1, b + 1, b + n + 1, b + n + 2); } },
    forme() { const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new T.Float32BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); return g; } }; }

export const ecorce = ({ T, troue, percer }, image, couleur = 0xffffff) => { image.wrapS = image.wrapT = T.RepeatWrapping; return troue(new T.MeshStandardMaterial({ map: image, bumpMap: image, bumpScale: 4, roughness: .95, color: couleur }), percer, "roc"); };

/* Arbres [x, z, hauteur, rayon du tronc] : les branches partent d'un tronc ; plat = cime étalée d'acacia */
export function arbres(K, liste, bois, feuille, { plat = false, touffe = 1 } = {}) {
  const { T, V, scene, haut, alea, place, bouquet } = K, B = tubes(K), bouts = [];
  const pousse = (o, d, l, r, niveau) => { const pts = [o.clone()], q = o.clone(), e = d.clone(), n = 6; for (let i = 0; i < n; i++) { q.addScaledVector(e, l / n); pts.push(q.clone()); e.add(V(alea(-.16, .16), plat ? alea(-.1, .02) : alea(-.02, .1), alea(-.16, .16))).normalize(); } B.ajoute(pts, r, r * .5);
    if (!niveau) { for (const i of [2, 4, 6]) bouts.push([pts[i], l * alea(.8, 1.3)]); return; }
    const m = niveau === 2 ? 6 : 3; for (let i = 0; i < m; i++) { const a = i / m * 2 * PI + alea(1), h = plat ? (niveau === 2 ? alea(.35, .75) : alea(.05, .25)) : niveau === 2 ? alea(.4, 1.5) : alea(0, 1.2); pousse(pts[n - (i % 3 === 2 ? 1 : 0)], V(cos(a), h, sin(a)).normalize(), l * (plat ? alea(.65, .85) : alea(.6, .85)), r * .5, niveau - 1); } };
  for (const [x, z, h, r] of liste) { const y = haut(x, z); B.ajoute([V(x, y - .1, z), V(x, y + h * .06, z), V(x + .02, y + h * .2, z)], r * 1.6, r); pousse(V(x + .02, y + h * .17, z), V(alea(-.12, .12), 1, .04).normalize(), h * .42, r, 2); }
  const m = new T.Mesh(B.forme(), bois); m.castShadow = m.receiveShadow = true; scene.add(m);
  const touffu = bouquet(Array.from({ length: 11 }, (_, i) => ({ o: V(alea(-.4, .4), alea(-.2, .4), alea(-.4, .4)), a: i * 2.4, el: plat ? alea(-.2, .6) : alea(-.7, 1.3), l: alea(.7, 1.1), w: alea(.7, 1.05), chute: alea(.2, .9), tour: alea(-1.1, 1.1) })));
  place(bouts.length, k => { const [p, s] = bouts[k]; return [p.x, p.z, s * touffe, plat ? .5 : 1, haut(p.x, p.z) - p.y]; }, touffu, feuille);
}

/* Une touffe d'herbe rase : n brins fins */
export const herbe = ({ V, alea, feuillage }, n = 46) => feuillage(Array.from({ length: n }, () => { const a = alea(2 * PI), d = alea(.2), p = alea(.12, .75); return [V(cos(a) * d, -.02, sin(a) * d), V(cos(a) * p, 1, sin(a) * p).normalize(), alea(.3, .7), alea(.007, .013), alea(.75, 1.2)]; }));
