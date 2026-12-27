/* LES VITRINES EN 3D : un écosystème posé sur ses couches de roche, comme un diorama de musée.
   MILIEUX décrit chaque vitrine : qui est là, à quelle taille réelle, ce qu'il fait quand on clique dessus.
   Les textes viennent de contenu.js. Pour ajouter une vitrine : un bloc dans MILIEUX et un modèle .glb par animal. */
import * as T from "./three.min.js";
import { marche, ecarte, fige } from "./vitrines/mer_commun.js";
import { bete as trilobite } from "./especes3d/trilobite.js";

const V = (x, y, z) => new T.Vector3(x, y, z), { lerp, clamp } = T.MathUtils, calme = matchMedia("(prefers-reduced-motion:reduce)");
const X = V(1, 0, 0), Y = V(0, 1, 0), Z = V(0, 0, 1), base = new URL(".", import.meta.url).href;
const sin = Math.sin, cos = Math.cos, PI = Math.PI;
/* Courbe d'une action : monte, tient, redescend (0 à 1) */
const geste = (t, d = 3.4) => t < 0 || t > d ? 0 : T.MathUtils.smoothstep(t, 0, .7) * (1 - T.MathUtils.smoothstep(t, d - .9, d));

/* ---------- Les animaux : m = articulations, t = temps, a = secondes depuis le clic ---------- */
const nage = (m, t, n, amp, v, pas) => { for (let i = 0; i < n; i++) for (const c of ["_G", "_D"]) { const l = "lobe" + String(i).padStart(2, "0"), k = c === "_G" ? -amp : amp; m(l + c, X, k * sin(t * v - i * pas)); m(l + "b" + c, X, k * .8 * sin(t * v - i * pas - 1)); } };      // le bout de la nageoire suit avec un temps de retard
const BRAS = [9, 58, 72, 87, 131, 146, 162].map(d => d * PI / 180);
const BETES = {
  trilobite,
  asaphiscus: { taille: 1, vue: [.75, .42, .95], bouge: marche(19) },
  gogia: { taille: 1, vue: [.5, .12, 1], bouge(m, t, a) {      // au clic : les bras se serrent, puis s'ouvrent en corolle
    const s = geste(a, 1.9), o = geste(a - 1.5, 3); m("coupe", Z, .03 * sin(t * .6)); m("base", Z, .015 * sin(t * .6 + .5));
    BRAS.forEach((az, i) => { for (const [c, k] of [["_G", 1], ["_D", -1]]) { const q = k * az, w = sin(t * .9 + i * 1.7 + k);
      ecarte(m, `bras${i}a${c}`, q, .05 * w - .2 * s + .16 * o); ecarte(m, `bras${i}b${c}`, q, .07 * sin(t * .9 - .7 + i * 1.7 + k) - .16 * s + .2 * o); ecarte(m, `bras${i}c${c}`, q, .1 * sin(t * .9 - 1.4 + i * 1.7 + k) + .1 * s + .3 * o); } }); } },
  anomalocaris: { taille: 26, vue: [.8, .42, .98], vit: 1, bouge(m, t, a) {
    const g = geste(a); nage(m, t, 13, .24, 3.2, .42);
    for (const c of ["_G", "_D"]) { const s = c === "_G" ? 1 : -1; m("bras1" + c, Z, .1 * sin(t * .9) + .35 * g); m("bras2" + c, Z, -.15 * sin(t * .9 + 1) + g * (.5 - .9 * Math.abs(sin(a * 3.2)))); m("bras3" + c, Z, -.7 * g * Math.abs(sin(a * 3.2))); m("bras1" + c, Y, -s * .12 * g); m("eventail" + c, X, .14 * s * sin(t * 1.7)); }
    m("corps2", Z, .05 * sin(t * 1.7)); m("corps3", Z, .08 * sin(t * 1.7 - .8)); } },
  opabinia: { taille: 6.3, vue: [.8, .28, 1.05], vit: .7, bouge(m, t, a) {
    const g = geste(a, 4); nage(m, t, 15, .26, 4.2, .42);
    m("trompe1", Z, .16 * sin(t * .8) - .5 * g); m("trompe2", Z, .2 * sin(t * .8 + .9) - 1.1 * g); m("pince", Z, .25 * sin(t * 1.3) - .7 * g); m("trompe1", Y, .16 * sin(t * .53));
    m("corps2", Z, .05 * sin(t * 2.1)); m("corps3", Z, .07 * sin(t * 2.1 - .7)); } },
  hallucigenia: { taille: 3.6, vue: [.95, .16, .98], bouge(m, t, a) {
    const g = geste(a, 4), v = .22 + g * .9;
    for (let i = 0; i < 7; i++) for (const c of ["_G", "_D"]) { const s = c === "_G" ? 1 : -1; const w = a * 4.6 + i * .9 + (s > 0 ? 0 : PI), l = Math.max(0, cos(w)); m("patte" + i + c, Z, .02 * sin(t + i) + g * .24 * sin(w)); m("patte" + i + "b" + c, Z, -.5 * g * l); m("patte" + i + "b" + c, X, -s * .22 * g * l); m("epine" + i + c, X, s * (.03 * sin(t + i) + .22 * g * sin(a * 5 + i * .6))); }
    m("cou", Y, .22 * sin(t * .6)); m("tete", Z, -.18 + .16 * sin(t * .8)); for (let j = 0; j < 3; j++) for (const c of ["_G", "_D"]) { m("tentacule" + j + c, Z, v * .6 * sin(t * 1.4 + j)); m("tentacule" + j + "b" + c, Z, v * .9 * sin(t * 1.4 + j - .9)); } } },
  pikaia: { taille: 5, vue: [1.15, .14, 1], vit: 1.5, bouge(m, t, a) { const g = geste(a, 2.6); for (let i = 0; i < 7; i++) m("corps" + i, Y, (.1 + .035 * i) * (1 + .7 * g) * sin(t * (3.4 + 3 * (g > .4)) - i * .85)); } },
  trex: { taille: 1, appui: "arriere", vue: [.72, .08, .98], haut: .05, bouge(m, t, a) {      // au clic : il ouvre grand la gueule ; modèle sculpté gueule ouverte de 0,3
    const g = geste(a, 3.4), r = .012 * sin(t * 1.1), k = .016 * g * sin(a * 32);
    m("bassin", Z, .05 * g); m("torse", Z, r + .04 * g); m("cou1", Z, -r + .08 * g); m("cou2", Z, .02 * sin(t * .55) + .07 * g); m("cou1", Y, .07 * sin(t * .37) * (1 - g)); m("cou2", Y, .08 * sin(t * .37 - .3) * (1 - g));
    m("tete", Y, .15 * sin(t * .37 - .6) * (1 - g)); m("tete", Z, .04 * sin(t * .55) + .08 * g + k); m("machoire", Z, .305 - .52 * g + k);
    for (let i = 1; i < 5; i++) { m("queue" + i, Y, .055 * sin(t * .75 - i * .6) + .08 * g * sin(a * 2.8 - i * .6)); m("queue" + i, Z, -.012 * g); }
    for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("bras" + c, Z, .05 * sin(t * 1.3 + s) + .12 * g); m("avantbras" + c, Z, .04 * sin(t * 1.3 - .5 + s) + .1 * g); } } },
  triceratops: { taille: 1, appui: true, vue: [.72, .12, 1.0], bouge(m, t, a) {      // au clic : il baisse la tête et donne deux coups de cornes ; modèle sculpté bec ouvert de 0,16
    const g = geste(a, 3.8), k = g * Math.max(0, sin(a * 2.9));
    m("torse", Z, .006 * sin(t * 1.1) - .03 * g); m("cou1", Z, .02 * sin(t * .5) - .16 * g + .10 * k); m("cou2", Z, .02 * sin(t * .5 - .4) - .14 * g + .14 * k); m("tete", Z, .03 * sin(t * .5 - .8) - .12 * g + .24 * k);
    m("cou1", Y, .04 * sin(t * .4)); m("cou2", Y, .05 * sin(t * .4 - .3)); m("tete", Y, .07 * sin(t * .4 - .6) + .12 * g * sin(a * 1.45)); m("machoire", Z, .16 - .06 * (1 - g) * Math.max(0, sin(t * 2.4)) * Math.max(0, sin(t * .21)));      // il mâche par moments
    for (let i = 1; i < 4; i++) m("queue" + i, Y, .07 * sin(t * .7 - i * .6) + .08 * g * sin(a * 3 - i * .5)); } },
  ankylosaurus: { taille: 1, appui: true, vue: [.82, .16, 1.0], bouge(m, t, a) {      // au clic : il balance sa massue ; le bout de la queue reste raide, comme un manche ; modèle sculpté bec ouvert de 0,16
    const g = geste(a, 3.8), k = sin(a * 3.6);
    m("torse", Z, .006 * sin(t * 1.1)); m("cou1", Z, .02 * sin(t * .5) - .03); m("cou2", Z, .02 * sin(t * .5 - .4)); m("tete", Z, .03 * sin(t * .5 - .8)); m("cou1", Y, .05 * sin(t * .4) * (1 - g)); m("cou2", Y, .06 * sin(t * .4 - .3) * (1 - g)); m("tete", Y, .08 * sin(t * .4 - .6) * (1 - g));
    m("machoire", Z, .18 - .07 * (1 - g) * Math.max(0, sin(t * 2.4)) * Math.max(0, sin(t * .21)));      // il mâche par moments
    m("queue1", Y, .07 * sin(t * .7) + .30 * g * k); m("queue2", Y, .08 * sin(t * .7 - .5) + .34 * g * sin(a * 3.6 - .4)); m("manche", Y, .04 * sin(t * .7 - .8) + .12 * g * sin(a * 3.6 - .7)); } }
};

/* Pattes posées : le corps bouge, le pied reste où il est au repos, le coude et le genou se plient (appui: true, ou "arriere" pour les animaux sur deux pattes ; os bras, avantbras, main, cuisse, jambe, pied) ; trop loin du sol, la patte se tend et suit */
const PATTES = ["_G", "_D"].flatMap(c => [["bras" + c, "avantbras" + c, "main" + c], ["cuisse" + c, "jambe" + c, "pied" + c]]);
const campe = (() => { const a = V(), b = V(), c = V(), but = V(), axe = V(), plie = V(), q = new T.Quaternion(), p = new T.Quaternion();
  const tourne = (k, de, vers) => { k.getWorldQuaternion(q).premultiply(p.setFromUnitVectors(de.normalize(), vers.normalize())); k.quaternion.copy(k.parent.getWorldQuaternion(p).invert()).multiply(q); k.updateWorldMatrix(false, true); };
  return (g, { h, m, f, lieu, sens }) => { h.updateWorldMatrix(true, true); h.getWorldPosition(a); m.getWorldPosition(b); f.getWorldPosition(c); but.copy(lieu).applyMatrix4(g.matrixWorld);
    const l1 = a.distanceTo(b), l2 = b.distanceTo(c), d = clamp(a.distanceTo(but), Math.abs(l1 - l2) * 1.01, (l1 + l2) * .999), x = (l1 * l1 - l2 * l2 + d * d) / (2 * d);
    axe.copy(but).sub(a).normalize(); plie.copy(b).sub(a); plie.addScaledVector(axe, -plie.dot(axe)).normalize(); but.copy(a).addScaledVector(axe, d); const coude = plie.multiplyScalar(Math.sqrt(Math.max(0, l1 * l1 - x * x))).addScaledVector(axe, x).add(a);
    tourne(h, b.sub(a), axe.copy(coude).sub(a)); m.getWorldPosition(b); f.getWorldPosition(c); tourne(m, c.sub(b), axe.copy(but).sub(b));
    f.quaternion.copy(f.parent.getWorldQuaternion(p).invert()).multiply(g.getWorldQuaternion(q)).multiply(sens); }; })();

/* ---------- Les vitrines ---------- */
export const MILIEUX = {
  cam: { u: 1, large: 112, prof: 74, eau: true, regle: [10, "10 cm"], brume: [0x0a3a4a, .0052], sol: [0x8f8463, 0x5f6350], cam: { r: 116, az: 0, el: .19, y: 12 }, echelle: ["main", 18, "18 cm", [-36, 30]],
    animaux: { anomalocaris: { p: [2, 31, -8], tour: [27, 11, .12] }, opabinia: { p: [-23, 8.5, 21], tour: [5, 3, -.2], cap: .5 }, hallucigenia: { p: [13, 1.02, 25], cap: 2.75 }, pikaia: { p: [33, 13, 17], tour: [7, 5, .42] },
      /* Schistes de Wheeler (Utah), réunis ici aux schistes de Burgess */
      trilobite: { p: [-5, 0, 27], cap: .45 }, asaphiscus: { p: [31, 0, 27], cap: 2.8 }, gogia: { p: [1, 0, 13], cap: .4 } } },
  cr2: { large: 31, prof: 21, regle: [5, "5 m"], brume: [0x7f8a83, .0135], sol: [0xffffff, 0xb9b2a4], cam: { r: 31, az: .02, el: .13, y: 3.2 }, mare: [1.6, 6.6, 4.4, 2.3], echelle: ["humain", 1.75, "1,75 m", [-10.6, 8.9]],
    decor: ["fond-cretace", "sol", "ecorce", "fronde", "feuilles", "palme", "rameau"], fond: "fond-cretace", terre: "sol",
    animaux: { trex: { p: [-4.6, 0, -2.6], cap: -.42 }, triceratops: { p: [6.4, 0, .8], cap: 3.5 }, ankylosaurus: { p: [-7, 0, 5.2], cap: .2 } } }
};

/* Un arbre passe entre la caméra et l'animal choisi : il s'ouvre au lieu de cacher la vue */
const troue = (m, U, cle, avant) => { m.customProgramCacheKey = () => cle; m.onBeforeCompile = s => { avant && avant(s); Object.assign(s.uniforms, U);
  s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vW;").replace("#include <project_vertex>", "#include <project_vertex>\nvec4 wq=vec4(transformed,1.);\n#ifdef USE_INSTANCING\nwq=instanceMatrix*wq;\n#endif\nvW=(modelMatrix*wq).xyz;");
  s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nvarying vec3 vW;uniform vec3 uA,uB;uniform float uP,uR,uF;").replace("#include <clipping_planes_fragment>", `#include <clipping_planes_fragment>
    if(uP>.02){vec3 ab=uB-uA;float t=dot(vW-uA,ab)/dot(ab,ab);if(uR>9e3?t<2.:t<uF){float r=uR*(.5+.6*max(t,0.))*uP;if((uR>9e3?uP:smoothstep(r,r*.72,length(vW-uA-ab*t)))>fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453))discard;}}`); }; return m; };

/* ---------- Outils de décor ---------- */
let graine = 5; const alea = (a = 1, b) => { graine = (graine * 16807) % 2147483647; const r = graine / 2147483647; return b === undefined ? r * a : a + r * (b - a); };
const h2 = (x, y) => { const s = sin(x * 127.1 + y * 311.7) * 43758.5453; return s - Math.floor(s); };
const br = (x, y) => { const i = Math.floor(x), j = Math.floor(y), f = x - i, g = y - j, u = f * f * (3 - 2 * f), v = g * g * (3 - 2 * g); return lerp(lerp(h2(i, j), h2(i + 1, j), u), lerp(h2(i, j + 1), h2(i + 1, j + 1), u), v); };
const relief = (x, y) => br(x, y) * .55 + br(x * 2.1, y * 2.1) * .28 + br(x * 4.7, y * 4.7) * .17;
const toile = (w, h, f) => { const c = document.createElement("canvas"); c.width = w; c.height = h; f(c.getContext("2d"), w, h); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 4; return t; };
/* Une feuille courbée : liste de folioles [origine, direction, longueur, largeur] réunies en une seule forme */
function feuillage(F) {
  const P = [], N = [], C = [], I = [];
  for (const [o, d, l, w, c = 1] of F) { const c0 = V().crossVectors(d, Y).normalize(); if (!c0.lengthSq()) c0.set(1, 0, 0); const n = V().crossVectors(c0, d).normalize(), k = P.length / 3;
    [[0, .12], [.35, 1], [.75, .62], [1, 0]].forEach(([s, e]) => [-1, 1].forEach(z => { const q = o.clone().addScaledVector(d, l * s).addScaledVector(c0, z * e * w).addScaledVector(Y, -l * .22 * s * s); P.push(q.x, q.y, q.z); N.push(n.x + c0.x * z * .35, Math.abs(n.y) + .25, n.z + c0.z * z * .35); const g = c * (.62 + .38 * s); C.push(g, g, g); }));
    for (let i = 0; i < 6; i += 2) I.push(k + i, k + i + 1, k + i + 2, k + i + 1, k + i + 3, k + i + 2); }
  const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setAttribute("normal", new T.Float32BufferAttribute(N, 3)); g.setAttribute("color", new T.Float32BufferAttribute(C, 3)); g.setIndex(I); return g;
}
const fougere = (n = 9, L = 1, fol = 15) => { const F = []; for (let i = 0; i < n; i++) { const a = i / n * 2 * PI + alea(.5), el = alea(.7, 1.15), l = L * alea(.75, 1.1);
  for (let j = 1; j <= fol; j++) { const s = j / fol, r = l * s, p = V(cos(a) * r * cos(el * (1 - .35 * s)), l * (sin(el) * s - .62 * s * s * s), sin(a) * r * cos(el * (1 - .35 * s))), w = l * .3 * sin(PI * Math.min(1, .16 + s * .86));
    for (const c of [-1, 1]) F.push([p, V(cos(a) * .45 - sin(a) * c, .12, sin(a) * .45 + cos(a) * c).normalize(), w, l * .026, .8 + .4 * s]); } } return feuillage(F); };
const buisson = () => { const F = []; for (let i = 0; i < 150; i++) { const u = alea(2 * PI), v = Math.acos(alea(-.15, 1)), r = alea(.45, 1), d = V(sin(v) * cos(u), cos(v), sin(v) * sin(u)); F.push([d.clone().multiplyScalar(r).add(V(0, .25, 0)), d.clone().add(V(alea(-.6, .6), alea(-.1, .5), alea(-.6, .6))).normalize(), .32, .085, .45 + .6 * r]); } return feuillage(F); };
const algue = () => { const F = []; for (let i = 0; i < 9; i++) { let p = V(alea(-.08, .08), 0, alea(-.08, .08)), d = V(alea(-.25, .25), 1, alea(-.25, .25)).normalize(); for (let j = 0; j < 7; j++) { F.push([p.clone(), d.clone(), .19, .02, .5 + j * .09]); if (j > 1) F.push([p.clone(), d.clone().add(V(alea(-1, 1), .2, alea(-1, 1))).normalize(), .13, .014, .6 + j * .08]); p.addScaledVector(d, .14); d.add(V(alea(-.2, .2), 0, alea(-.2, .2))).normalize(); } } return feuillage(F); };

/* Les fichiers d'une vitrine : app.js les demande en avance, pour que l'ouverture soit immédiate */
/* Les autres vitrines sont chacune dans un fichier : vitrines/<étape>.js, qui exporte milieu, betes et decor */
const DECORS = {}, modeles = M => [...Object.keys(M.animaux), ...(M.modeles || ["rocher", ...(M.eau ? ["eponge"] : [])]), ...(M.echelle ? [M.echelle[0]] : [])];
async function prepare(id) { if (!MILIEUX[id]) {
    if (id[0] === "@") {      // un animal seul sur son socle : especes3d/<animal>.js exporte bete et pose
      const n = id.slice(1), { bete, pose = {} } = await import(`./especes3d/${n}.js`), L = pose.large; BETES[n] = bete;
      MILIEUX[id] = { salle: true, eau: !!pose.eau, large: L, prof: L * .68, regle: pose.regle, brume: [pose.eau ? 0x0a3a4a : 0x10191a, (pose.eau ? .42 : .2) / L], sol: pose.eau ? [0x8f8463, 0x6f6a55] : [0x9aa3a0, 0x7d8683], cam: { r: Math.max(L * 1.1, (pose.echelle?.[1] || 0) * 3.4), az: .2, el: .17, y: pose.y ?? L * .02 },
        echelle: pose.echelle && [...pose.echelle, [-L * .33, -L * .06]], modeles: [], relief: 0, reflets: false, lumiere: pose.eau ? undefined : { force: 1.3 }, animaux: { [n]: { p: pose.p || [0, 0, 0], cap: pose.cap ?? .3, tour: pose.tour } } };
    } else { const m = await import(`./vitrines/${id}.js`); MILIEUX[id] = m.milieu; Object.assign(BETES, m.betes); DECORS[id] = m.decor; } }
  return MILIEUX[id]; }
const fichiers = M => modeles(M).map(n => base + n + ".glb").concat((M.decor || []).map(n => `${base}decor/${n}.webp`));
export const precharge = id => prepare(id).then(M => fichiers(M).forEach(u => fetch(u).catch(() => {})));

/* Une feuille peinte, courbée et pliée le long de sa nervure ; bouquet = plusieurs feuilles réunies */
function bouquet(F) { const P = [], N = [], U = [], C = [], I = [];
  for (const { o, a, el, l, w, chute = .5, tour = 0, pend } of F) { const k = P.length / 3, d = V(cos(a), 0, sin(a)), c = V(-sin(a), 0, cos(a)), n = 7; let p = o.clone(), e = el;
    for (let i = 0; i <= n; i++) { const s = i / n, dir = d.clone().multiplyScalar(cos(e)).addScaledVector(Y, sin(e)), nr = d.clone().multiplyScalar(-sin(e)).addScaledVector(Y, cos(e)), cc = c.clone().applyAxisAngle(dir, tour);
      for (const z of [-1, 0, 1]) { const q = p.clone().addScaledVector(cc, z * w / 2).addScaledVector(nr, Math.abs(z) * w * .1); P.push(q.x, q.y, q.z); N.push(nr.x * .5 + cc.x * z * .3, Math.abs(nr.y) * .5 + .6, nr.z * .5 + cc.z * z * .3); U.push(.5 + z / 2, pend ? 1 - s : s); const g = .5 + .5 * s; C.push(g, g, g); }
      p.addScaledVector(dir, l / n); e -= chute / n * (1 + s); }
    for (let i = 0; i < n; i++) for (const j of [0, 1]) { const b = k + i * 3 + j; I.push(b, b + 3, b + 1, b + 1, b + 3, b + 4); } }
  const g = new T.BufferGeometry(); for (const [n, a, k] of [["position", P, 3], ["normal", N, 3], ["uv", U, 2], ["color", C, 3]]) g.setAttribute(n, new T.Float32BufferAttribute(a, k)); g.setIndex(I); return g; }
const O = (x = 0, y = 0, z = 0) => V(x, y, z);
const touffe = (n, l, w, el, chute) => bouquet(Array.from({ length: n }, (_, i) => ({ o: O(alea(-.03, .03), 0, alea(-.03, .03)), a: i / n * 2 * PI + alea(-.25, .25), el: alea(...el), l: l * alea(.75, 1.1), w: w * alea(.85, 1.1), chute: chute * alea(.8, 1.2), tour: alea(-.25, .25) })));

export async function ouvre(boite, id, { noms, couleur, choisit, avance, lent }) {
  const M = await prepare(id), W = M.large, D = M.prof, U = M.lumiere || {}, ambF = U.force ?? (M.eau ? 1.25 : .9); graine = 5;
  const rendu = new T.WebGLRenderer({ antialias: true, powerPreference: "high-performance" });
  rendu.toneMapping = T.ACESFilmicToneMapping; rendu.shadowMap.enabled = true; rendu.shadowMap.type = T.PCFShadowMap;
  boite.append(rendu.domElement); rendu.domElement.setAttribute("aria-hidden", "true");
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(36, 1, W * .004, W * 9), temps = { value: 0 }, aJeter = [];
  const garde = o => (aJeter.push(o), o);
  scene.fog = new T.FogExp2(...M.brume); scene.background = new T.Color(M.brume[0]).multiplyScalar(.35);

  /* Chargement */
  const L = new T.GLTFLoader().setMeshoptDecoder(T.MeshoptDecoder), noms3d = modeles(M); let faits = 0;
  const images = {}, Ti = new T.TextureLoader();
  await Promise.all((M.decor || []).map(async n => { const t = garde(await Ti.loadAsync(`${base}decor/${n}.webp`)); t.colorSpace = T.SRGBColorSpace; t.anisotropy = 8; images[n] = t; }));
  const lus = Object.fromEntries(await Promise.all(noms3d.map(async n => { const g = await L.loadAsync(base + n + ".glb"); avance(++faits / noms3d.length); return [n, g.scene]; })));

  /* Lumières de musée : une ambiance froide, un projecteur principal, un contre-jour */
  const amb = new T.HemisphereLight(U.ciel ?? (M.eau ? 0xb9dcdc : 0xc4d6de), U.terre ?? (M.eau ? 0x3a4a3c : 0x5b5038), ambF);
  const contre = new T.DirectionalLight(U.contre ?? (M.eau ? 0x6fcfe0 : 0xffc27a), U.contreForce ?? (M.eau ? 1.1 : 2.6)); contre.position.set(-W * .6, W * .3, -W * .5);
  const spot = new T.SpotLight(U.spot ?? (M.eau ? 0xfff4e2 : 0xffe9c8), 1, 0, .5, .75, 0); spot.position.set(W * (M.eau ? .22 : -.3), W * .72, W * .42); spot.castShadow = true; spot.shadow.mapSize.set(2048, 2048); spot.shadow.camera.near = W * .1; spot.shadow.camera.far = W * 1.8; spot.shadow.bias = -.0006; spot.shadow.normalBias = W * .0009;
  scene.add(amb, contre, spot, spot.target);
  if (!M.fond) { // reflets : une petite pièce sombre avec deux panneaux lumineux
    const p = new T.PMREMGenerator(rendu), s = new T.Scene(), bx = (c, k, x, y, z, a, b) => { const m = new T.Mesh(new T.BoxGeometry(a, b, a), new T.MeshBasicMaterial({ color: new T.Color(c).multiplyScalar(k), side: T.DoubleSide })); m.position.set(x, y, z); s.add(m); };
    s.add(new T.Mesh(new T.SphereGeometry(20), new T.MeshBasicMaterial({ color: M.eau ? 0x0d3440 : 0x24221f, side: T.BackSide }))); bx(M.eau ? 0xbff5ee : 0xffdcb0, 7, 4, 11, 5, 6, .3); bx(M.eau ? 0x3fb6cf : 0xff8a4a, 3, -10, 4, -8, 3, 5);
    scene.environment = garde(p.fromScene(s, .04).texture); scene.environmentIntensity = .75; p.dispose(); }

  /* Sol et coupe des couches */
  const debout = Object.values(M.animaux).filter(a => !a.tour).map(a => ({ x: a.p[0], z: a.p[2], r: W * (M.eau ? .035 : .13) }));
  const bordure = (x, z) => clamp(Math.min(W / 2 - Math.abs(x), D / 2 - Math.abs(z)) / (W * .05), 0, 1);
  const haut = (x, z) => { let y = brut(x, z); for (const d of debout) { d.y ??= brut(d.x, d.z); y = lerp(d.y * bordure(x, z), y, T.MathUtils.smoothstep(Math.hypot(x - d.x, z - d.z), d.r, d.r * 2)); } return y; };   // le sol s'aplanit sous les pattes
  const brut = (x, z) => { const l = M.eau ? 8 : 3.4; return (relief(x * l / W * 3 + 9, z * l / W * 3 + 4) - .5) * W * (M.relief ?? (M.eau ? .05 : .03)) * bordure(x, z) + clamp((-z - D * .22) / D, 0, 1) * W * .1 - (M.mare ? Math.pow(clamp(1.25 - Math.hypot((x - M.mare[0]) / M.mare[2], (z - M.mare[1]) / M.mare[3]) + .3 * (br(x * .9, z * .9) - .5), 0, 1), .8) * W * .022 : 0); };
  { const g = new T.PlaneGeometry(W, D, 220, 150); g.rotateX(-PI / 2); const p = g.attributes.position, c = [], A = new T.Color(M.sol[0]), B = new T.Color(M.sol[1]), k = new T.Color();
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), z = p.getZ(i); p.setY(i, haut(x, z)); const n = relief(x * 14 / W + 3, z * 14 / W); k.copy(A).lerp(B, clamp((n - .3) * 1.7 + .5 * (br(x * 60 / W, z * 60 / W) - .5), 0, 1)).multiplyScalar(.62 + .5 * br(x * 90 / W, z * 90 / W) + .3 * br(x * 260 / W, z * 260 / W)); c.push(k.r, k.g, k.b); }
    g.setAttribute("color", new T.Float32BufferAttribute(c, 3)); g.computeVertexNormals();
    const grain = garde(toile(512, 512, (x, w) => { x.fillStyle = "#808080"; x.fillRect(0, 0, w, w); for (let i = 0; i < 16000; i++) { const v = 128 + alea(-90, 90) | 0; x.fillStyle = `rgba(${v},${v},${v},.5)`; const r = alea(.5, 2.4); x.fillRect(alea(w), alea(w), r, r); } })); grain.wrapS = grain.wrapT = T.RepeatWrapping; grain.repeat.set(M.eau ? 26 : 9, M.eau ? 17 : 6);
    const sable = garde(toile(512, 512, (x, w) => { x.fillStyle = "#d8d8d8"; x.fillRect(0, 0, w, w); for (let i = 0; i < 26000; i++) { const v = alea(130, 256) | 0; x.fillStyle = `rgba(${v},${v},${v},.55)`; const r = alea(.6, 2.6); x.fillRect(alea(w), alea(w), r, r); } })); sable.wrapS = sable.wrapT = T.RepeatWrapping; sable.repeat.copy(grain.repeat);
    const m = new T.MeshStandardMaterial({ vertexColors: true, map: sable, roughness: .96, bumpMap: grain, bumpScale: 2.2 });
    if (M.terre) { const t = images[M.terre]; t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(...(M.trame || [7, 4.8])); m.map = m.bumpMap = t; m.bumpScale = 2; m.roughness = .85; }
    if (M.eau && M.reflets !== false) m.onBeforeCompile = s => { s.uniforms.uT = temps; s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nvarying vec3 vM;").replace("#include <begin_vertex>", "#include <begin_vertex>\nvM=position;");   // reflets de la surface sur le fond
      s.fragmentShader = s.fragmentShader.replace("#include <common>", "#include <common>\nuniform float uT;varying vec3 vM;").replace("#include <emissivemap_fragment>", `#include <emissivemap_fragment>
        vec2 q=vM.xz*.17;float w=0.;for(int i=0;i<3;i++){q+=vec2(sin(q.y*1.7+uT*.5),cos(q.x*1.5-uT*.4))*.55;w+=abs(sin(q.x+uT*.2)*cos(q.y));q*=1.35;}
        totalEmissiveRadiance+=diffuseColor.rgb*vec3(.5,1.,.95)*pow(clamp(1.-w/2.1,0.,1.),4.)*1.5;`); };
    const sol = new T.Mesh(g, m); sol.receiveShadow = true; scene.add(sol);
    // Tranche du socle : couches teintées de la couleur officielle de la période, échelle vraie gravée dessus
    const H = W * .085, tr = garde(toile(2048, 2048 * H / W | 0, (x, w, h) => { const c = new T.Color(couleur), n = 6;
      for (let i = 0; i < n; i++) { const k = c.clone().lerp(new T.Color(0x17262b), [.74, .84, .7, .88, .78, .9][i]); x.fillStyle = "#" + k.getHexString(); x.beginPath(); x.moveTo(0, h); for (let a = 0; a <= w; a += 16) x.lineTo(a, h * i / n + (i ? 7 * sin(a * .006 + i * 2) + 4 * sin(a * .021 + i) : 0)); x.lineTo(w, h); x.fill();
        x.strokeStyle = x.fillStyle = "rgba(8,16,18,.42)"; x.lineWidth = 2; const y = h * (i + .5) / n, e = h / n;
        for (let a = alea(20); a < w; a += 34) { x.beginPath(); if (i % 3 === 0) { x.moveTo(a, y + alea(-6, 6)); x.lineTo(a + 18, y + alea(-6, 6)); } else if (i % 3 === 1) { x.moveTo(a, y - e * .4); x.lineTo(a, y + e * .4); x.moveTo(a, y); x.lineTo(a + 34, y); } else x.arc(a, y + alea(-e * .3, e * .3), 2.4, 0, 7); i % 3 === 2 ? x.fill() : x.stroke(); } }
      const [l, t] = M.regle, px = l / W * w, x0 = w / 2 - px / 2, y = h * .5; x.fillStyle = "#0c1c21"; x.fillRect(x0 - 26, h * .2, px + 52, h * .6); x.fillStyle = "#EEF5F5"; for (let i = 0; i < 5; i++) if (!(i % 2)) x.fillRect(x0 + px * i / 5, y + h * .06, px / 5, h * .09); x.strokeStyle = "#EEF5F5"; x.lineWidth = 3; x.strokeRect(x0, y + h * .06, px, h * .09); x.font = `600 ${h * .22}px Atkinson,Verdana,sans-serif`; x.textAlign = "center"; x.fillText(t, w / 2, y - h * .04); }));
    const socle = new T.Mesh(new T.BoxGeometry(W, H, D), [0, 1, 2, 3, 4, 5].map(i => new T.MeshStandardMaterial(i === 4 ? { map: tr, roughness: .95, color: 0x9a9a9a, emissive: 0xffffff, emissiveMap: tr, emissiveIntensity: .2 } : { color: 0x1a2a2f, roughness: 1, visible: i !== 2 }))); socle.position.y = -H / 2 - W * .0004; scene.add(socle); }

  /* Fond peint, courbé comme dans un diorama */
  if (M.fond) { const f = images[M.fond], r = W * 1.02, H = W * 2.85, h = PI * r / 2 * 9 / 16; f.wrapS = f.wrapT = T.MirroredRepeatWrapping; f.repeat.set(4, H / h); f.offset.set(.5, -(H / h - 1) / 2);
    const m = new T.Mesh(new T.CylinderGeometry(r, r, H, 96, 1, true), new T.MeshBasicMaterial({ map: f, side: T.BackSide, fog: false, toneMapped: false, color: 0xe6e6e6 })); m.position.set(0, M.cam.y + h * .13, W * .42); scene.add(m); scene.background = new T.Color(0x20261f);
    { const sol = new T.Mesh(new T.CylinderGeometry(r, r, .02, 64), new T.MeshBasicMaterial({ color: 0x1b211c, fog: false })); sol.position.set(0, -W * .085, W * .42); scene.add(sol); }      // le plancher de la salle, autour du socle
    const p = new T.PMREMGenerator(rendu), s2 = new T.Scene(), c = m.clone(); c.position.set(0, h * .13, 0); s2.add(c); scene.environment = garde(p.fromScene(s2, .02, .1, W * 6).texture); scene.environmentIntensity = .8; p.dispose(); rendu.toneMappingExposure = 1.12; } else
  { const f = garde(toile(2048, 1024, (x, w, h) => { const g = x.createLinearGradient(0, 0, 0, h), S = M.eau ? ["#4fc0c4", "#1c7c8c", "#0b4153", "#072a36"] : M.salle ? ["#0b1516", "#12211f", "#1a2c29", "#0d1a1a"] : ["#1b2c3b", "#46525a", "#b0764b", "#d99a5b"]; S.forEach((c, i) => g.addColorStop(M.eau ? [0, .22, .6, 1][i] : [0, .3, .56, .68][i], c)); x.fillStyle = g; x.fillRect(0, 0, w, h);
      if (M.eau) for (let i = 0; i < 90; i++) { x.fillStyle = `rgba(190,255,245,${alea(.01, .05)})`; const a = alea(w); x.beginPath(); x.moveTo(a, 0); x.lineTo(a + alea(20, 90), 0); x.lineTo(a + alea(-160, 120), h * .8); x.lineTo(a - alea(40, 160), h * .8); x.fill(); }
      const plan = (y0, amp, c, arbres, e) => { x.fillStyle = c; x.beginPath(); x.moveTo(0, h); for (let a = 0; a <= w; a += 6) x.lineTo(a, y0 - amp * relief(a * .004 + y0, y0 * .01)); x.lineTo(w, h); x.fill();
        for (let i = 0; i < arbres; i++) { const a = alea(w), b = y0 - amp * relief(a * .004 + y0, y0 * .01) + 6, t = e * alea(.55, 1.15); x.fillRect(a - t * .018, b - t, t * .036, t); for (let k = 0; k < 9; k++) { const s = k / 9, l = t * (.05 + .2 * s); x.beginPath(); x.moveTo(a, b - t * (1.02 - s * .72)); x.lineTo(a - l, b - t * (.88 - s * .72)); x.lineTo(a + l, b - t * (.88 - s * .72)); x.fill(); } } };
      if (M.eau) { plan(h * .74, 120, "#0c4a5a", 0); plan(h * .8, 100, "#083a48", 0); } else if (!M.salle) { plan(h * .7, 190, "#8a6a55", 0); plan(h * .7, 110, "#5d5148", 150, 46); plan(h * .72, 70, "#3a3a34", 90, 92); plan(h * .76, 40, "#22281f", 46, 190); } }));
    const m = new T.Mesh(new T.CylinderGeometry(W * 1.02, W * 1.02, W * 2.85, 96, 1, true), new T.MeshBasicMaterial({ map: f, side: T.BackSide, fog: false, color: M.eau ? 0xb9c9c9 : 0xb8b0a8 })); f.wrapS = T.MirroredRepeatWrapping; f.repeat.set(2, 3); f.offset.set(.5, -1); m.position.set(0, W * (M.eau ? .2 : .19), W * .42); scene.add(m); }

  /* Plantes, éponges, rochers */
  const place = (n, R, geo, mat, ombre = true) => { const m = new T.InstancedMesh(geo, mat, n), o = new T.Object3D(); let k = 0; for (let e = 0; e < n * 30 && k < n; e++) { const q = R(k); if (!q) continue; o.position.set(q[0], haut(q[0], q[1]) - (q[4] || 0), q[1]); o.rotation.set(alea(-.08, .08), alea(6.3), alea(-.08, .08)); o.scale.set(q[2] * alea(.9, 1.1), q[2] * (q[3] || 1), q[2] * alea(.9, 1.1)); o.updateMatrix(); m.setMatrixAt(k, o.matrix); m.setColorAt(k++, new T.Color().setHSL(0, 0, alea(.7, 1))); } m.count = k; m.castShadow = ombre; m.receiveShadow = true; m.frustumCulled = false; scene.add(m); return m; };
  const percer = { uA: { value: V() }, uB: { value: V() }, uP: { value: 0 }, uR: { value: 1 }, uF: { value: .8 } };
  const plante = (c, amp, rough = .7, map) => { const m = new T.MeshStandardMaterial({ color: c, vertexColors: true, side: T.DoubleSide, roughness: rough, ...(map && { map, alphaTest: .45, emissive: 0xb8c890, emissiveMap: map, emissiveIntensity: .07, envMapIntensity: .55 }) }); return troue(m, percer, "plante" + amp + (m.map ? "t" : ""), s => { s.uniforms.uT = temps; s.vertexShader = s.vertexShader.replace("#include <common>", "#include <common>\nuniform float uT;").replace("#include <begin_vertex>", `#include <begin_vertex>\nfloat ph=instanceMatrix[3].x*.7+instanceMatrix[3].z;float hh=max(position.y,0.);transformed.x+=hh*hh*${amp.toFixed(3)}*sin(uT*1.1+ph+hh*2.);transformed.z+=hh*hh*${(amp * .6).toFixed(3)}*cos(uT*.8+ph);`); }); };
  const libre = (x, z, r) => Object.values(M.animaux).every(a => { const dz = z - a.p[2]; return a.p[1] > W * .2 || Math.hypot((x - a.p[0]) / (dz > 0 ? 1 + dz / r * .8 : 1), dz > 0 ? dz / 3 : dz) > r; });     // rien entre l'animal et la vitre
  const bord = (r, avant = .47) => () => { const x = alea(-W * .47, W * .47), z = alea(-D * .46, D * avant); return libre(x, z, r) ? [x, z] : null; };
  const piece = n => { let m; lus[n].traverse(o => { if (o.isMesh && !m) m = o; }); return m; }, roc = lus.rocher && piece("rocher");
  if (roc) { roc.material.color.set(M.eau ? 0xc9d6c0 : 0xb8bfae); troue(roc.material, percer, "roc"); }
  /* Une mare : surface sombre qui reflète le décor, ridée par une trame qui glisse */
  const animes = [], mare = (x, z, rx, rz, teinte = 0x1d2a26) => { const rides = garde(toile(256, 256, (c, w) => { c.fillStyle = "#808080"; c.fillRect(0, 0, w, w); c.lineWidth = 2; for (let i = 0; i < 700; i++) { c.strokeStyle = alea() > .5 ? "rgba(255,255,255,.3)" : "rgba(0,0,0,.3)"; c.beginPath(); c.ellipse(alea(w), alea(w), alea(6, 28), alea(1, 3), 0, 0, 7); c.stroke(); } }));
    rides.wrapS = rides.wrapT = T.RepeatWrapping; rides.repeat.set(Math.max(1, rx / (W * .05)), Math.max(1, rz / (W * .05))); animes.push(t => rides.offset.set(t * .012, t * .007));
    const g = new T.CylinderGeometry(1, 1, .001, 56); g.scale(rx, 1, rz); let bas = 1e9; for (let i = 0; i < 40; i++) bas = Math.min(bas, haut(x + alea(-.5, .5) * rx, z + alea(-.5, .5) * rz));
    const m = new T.Mesh(g, new T.MeshStandardMaterial({ color: teinte, roughness: .12, transparent: true, opacity: .9, bumpMap: rides, bumpScale: .6, envMapIntensity: .85 })); m.position.set(x, bas + W * .008, z); m.receiveShadow = true; scene.add(m); return m; };
  /* La boîte à outils passée au décor d'une vitrine */
  const K = { T, V, O, M, W, D, scene, images, lus, haut, place, plante, bouquet, touffe, fougere, buisson, algue, feuillage, piece, roc, troue, percer, alea, libre, bord, br, relief, toile, garde, spot, amb, contre, temps, mare, anime: f => animes.push(f) };
  if (DECORS[id]) DECORS[id](K); else if (M.salle) { /* un socle nu */ } else if (M.eau) {
    place(26, k => { const q = bord(9)(); return q && [q[0], q[1], k < 6 ? alea(5, 9) : alea(1, 3.2), .8, .6]; }, roc.geometry, roc.material);
    const ep = piece("eponge"), em = c => { const m = garde(ep.material.clone()); m.color.set(c); return troue(m, percer, "roc"); };
    place(13, () => { const q = bord(9, .1)(); return q && [q[0], q[1], alea(8, 13)]; }, ep.geometry, em(0xffffff)); place(12, () => { const q = bord(8)(); return q && [q[0], q[1], alea(4, 8)]; }, ep.geometry, em(0xff9d8a)); place(16, () => { const q = bord(7)(); return q && [q[0], q[1], alea(2, 4.5)]; }, ep.geometry, em(0xc9b6ff));
    place(70, () => { const q = bord(7)(); return q && [q[0], q[1], alea(4, 9)]; }, algue(), plante(0x3f8a5a, .16)); place(60, () => { const q = bord(6)(); return q && [q[0], q[1], alea(3, 7)]; }, algue(), plante(0xb04a55, .18));
    /* D'autres individus de Wheeler : Elrathia y est de loin l'animal le plus abondant */
    const E = [[-13, 31, .5], [3, 32, .62], [-14, 22, .45], [20, 31, .55], [23, 20, .42]], G = [[5.5, 9.5, .8], [-3.5, 9, .95], [10, 8, .6], [-6, 13.5, .7]];
    place(E.length, k => E[k], ...fige(K, "trilobite")); place(G.length, k => G[k], ...fige(K, "gogia"));
  } else {
    place(24, k => { const q = bord(3.6)(); return q && [q[0], q[1], k < 5 ? alea(.7, 1.3) : alea(.12, .4), .75, .05]; }, roc.geometry, roc.material);
    const mare = (x, z, k = 1.15) => Math.hypot((x - M.mare[0]) / M.mare[2], (z - M.mare[1]) / M.mare[3]) < k, sec = (r, a) => () => { const q = bord(r, a)(); return q && !mare(...q) ? q : null; }, im = images;
    const fr = touffe(11, 1, .3, [.7, 1.15], 1.5), fr2 = touffe(8, 1, .32, [.5, 1.2], 1.3), mf = plante(0xbac79a, .05, .7, im.fronde);
    place(120, () => { const q = sec(3)(); return q && [q[0], q[1], alea(.6, 1.35)]; }, fr, mf); place(90, () => { const q = sec(3.4, .3)(); return q && [q[0], q[1], alea(.9, 2)]; }, fr2, plante(0xa9bd8c, .05, .7, im.fronde));
    place(46, k => { const a = alea(2 * PI), d = alea(1.02, 1.3), x = M.mare[0] + cos(a) * M.mare[2] * d, z = M.mare[1] + sin(a) * M.mare[3] * d; return libre(x, z, 2.2) && z < D * .47 ? [x, z, alea(.3, .6)] : null; }, fr2, mf);
    const bu = bouquet(Array.from({ length: 26 }, () => { const a = alea(2 * PI), r = alea(.35); return { o: O(cos(a) * r, alea(.35), sin(a) * r), a, el: alea(.25, 1.35), l: alea(.65, 1.05), w: alea(.65, .95), chute: alea(.2, .8), tour: alea(-.7, .7) }; }));
    place(30, () => { const q = sec(3.8, .02)(); return q && [q[0], q[1], alea(1, 1.9)]; }, bu, plante(0x9ca688, .03, .5, im.feuilles)); place(8, () => { const q = sec(4.4, .46)(); return q && Math.abs(q[0]) > W * .3 ? [q[0], q[1], alea(.7, 1.1)] : null; }, bu, plante(0x9ca688, .03, .5, im.feuilles));
    const pa = bouquet(Array.from({ length: 13 }, (_, i) => ({ o: O(0, .15, 0), a: i * 2.4 + alea(-.2, .2), el: alea(.35, 1.35), l: alea(1.4, 1.9), w: alea(1.2, 1.6), chute: alea(.5, 1.1), tour: alea(-.3, .3) })));
    place(11, k => { const x = (k % 2 ? 1 : -1) * alea(W * .16, W * .46), z = alea(-D * .4, -D * .02); return libre(x, z, 4.2) && !mare(x, z) ? [x, z, alea(.8, 1.35)] : null; }, pa, plante(0x8d9a72, .02, .6, im.palme));
    /* Conifères : troncs à contreforts, vraie écorce, rameaux qui retombent */
    const tronc = new T.CylinderGeometry(.34, .5, 22, 40, 60, true), forme = (y, a) => 1 + .05 * sin(a * 11 + sin(y * .5)) + (.55 + .75 * Math.max(0, sin(a * 5 + 1))) * Math.exp(-y * .95) * 1.25 + .05 * br(a * 4 + 20, y * 1.4);
    { const p = tronc.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i) + 11, z = p.getZ(i), k = forme(y, Math.atan2(z, x)); p.setXYZ(i, x * k, y - .15, z * k); } tronc.computeVertexNormals(); }
    im.ecorce.wrapS = im.ecorce.wrapT = T.RepeatWrapping; im.ecorce.repeat.set(2, 9); const me = troue(new T.MeshStandardMaterial({ map: im.ecorce, bumpMap: im.ecorce, bumpScale: 6, roughness: .95 }), percer, "roc"), pieds = [];
    place(17, k => { const x = k % 3 ? alea(W * .19, W * .47) : -alea(W * .2, W * .47), z = alea(-D * .47, -D * .17); if (pieds.some(p => Math.hypot(p[0] - x, p[1] - z) < 2.1) || !libre(x, z, 3.4)) return null; const e = alea(.75, 1.5); pieds.push([x, z, e]); return [x, z, e]; }, tronc, me);
    const br2 = bouquet(Array.from({ length: 9 }, (_, i) => { const s = (i + 1) / 9; return { o: O(s * 2.3, -.25 * s * s, 0), a: (i % 2 ? 1 : -1) * alea(.5, 1.3), el: alea(-.9, -.1), l: alea(1.1, 1.7), w: alea(.6, .9), chute: alea(.3, .8), tour: alea(-.6, .6), pend: true }; }));
    { const n = pieds.length * 13, m = new T.InstancedMesh(br2, plante(0xaebd8a, .012, .75, im.rameau), n), o = new T.Object3D(); for (let i = 0; i < n; i++) { const [x, z] = pieds[i % pieds.length], y = alea(5.2, 15), a = alea(2 * PI); o.position.set(x + cos(a) * .3, haut(x, z) + y, z + sin(a) * .3); o.rotation.set(0, -a, alea(-.15, .12)); o.scale.setScalar(alea(.9, 1.7)); o.updateMatrix(); m.setMatrixAt(i, o.matrix); m.setColorAt(i, new T.Color().setHSL(0, 0, alea(.55, 1))); } m.castShadow = m.receiveShadow = true; m.frustumCulled = false; scene.add(m); }
    { const g = tronc.clone(); g.scale(1.25, .4, 1.25); const b = new T.Mesh(g, me); b.position.set(15, .42, 7.9); b.rotation.set(0, .16, 1.55); b.castShadow = b.receiveShadow = true; scene.add(b); }   // tronc couché
    mare(M.mare[0], M.mare[1], M.mare[2] * 1.25, M.mare[3] * 1.25);
    /* Lumière tachetée, comme à travers le feuillage */
    spot.map = garde(toile(512, 512, (x, w) => { x.fillStyle = "#fff"; x.fillRect(0, 0, w, w); x.filter = "blur(5px)"; for (let i = 0; i < 260; i++) { x.fillStyle = `rgba(40,46,40,${alea(.12, .4)})`; x.beginPath(); x.ellipse(alea(w), alea(w), alea(8, 34), alea(4, 15), alea(6), 0, 7); x.fill(); } }));
  }

  /* Poussière dans la lumière, ou particules de l'eau */
  const pts = M.eau ? 700 : 320, pg = new T.BufferGeometry(), pp = new Float32Array(pts * 3); for (let i = 0; i < pts; i++) pp.set([alea(-W * .5, W * .5), alea(W * (M.eau ? .55 : .3)), alea(-D * .4, D * .55)], i * 3); pg.setAttribute("position", new T.Float32BufferAttribute(pp, 3));
  const rond = garde(toile(32, 32, x => { const g = x.createRadialGradient(16, 16, 0, 16, 16, 16); g.addColorStop(0, "#fff"); g.addColorStop(1, "transparent"); x.fillStyle = g; x.fillRect(0, 0, 32, 32); }));
  const poussiere = new T.Points(pg, new T.PointsMaterial({ size: W * .0034, map: rond, transparent: true, opacity: M.eau ? .5 : .38, depthWrite: false, color: M.eau ? 0xcff7f0 : 0xffd9a0, blending: T.AdditiveBlending })); scene.add(poussiere);
  /* Rayons du projecteur */
  { const g = toile(64, 256, (x, w, h) => { const a = x.createLinearGradient(0, 0, 0, h); a.addColorStop(0, "rgba(255,255,255,.55)"); a.addColorStop(1, "rgba(255,255,255,0)"); x.fillStyle = a; x.fillRect(0, 0, w, h); x.globalCompositeOperation = "destination-in"; const b = x.createLinearGradient(0, 0, w, 0); b.addColorStop(0, "transparent"); b.addColorStop(.5, "#fff"); b.addColorStop(1, "transparent"); x.fillStyle = b; x.fillRect(0, 0, w, h); }); garde(g);
    for (let i = 0; i < (M.eau ? 9 : 5); i++) { const m = new T.Mesh(new T.PlaneGeometry(W * alea(.05, .14), W * .8), new T.MeshBasicMaterial({ map: g, transparent: true, opacity: M.eau ? .16 : .1, depthWrite: false, blending: T.AdditiveBlending, color: M.eau ? 0xa6fff0 : 0xffc88a, fog: false, side: T.DoubleSide })); m.position.set(alea(-W * .45, W * .45), W * .34, alea(-D * .4, D * .1)); m.rotation.z = M.eau ? alea(-.3, -.1) : alea(.25, .5); m.userData.o = m.material.opacity; m.userData.p = alea(6); m.name = "rayon"; scene.add(m); } }

  /* Les animaux */
  const A = {}, points = document.createElement("div"); points.className = "reperes3d"; boite.append(points);
  for (const [n, c] of Object.entries(M.animaux)) {
    const B = BETES[n], g = new T.Group(), o = lus[n], os = {}, peaux = [], percee = { ...percer, uP: { value: 0 }, uR: { value: 1 } }; o.scale.setScalar(B.taille || 1); g.add(o); scene.add(g); o.updateMatrixWorld(true);
    const q = new T.Quaternion(), b = new T.Box3().setFromObject(o), dim = b.getSize(V()), mil = b.getCenter(V());
    o.traverse(k => { if (k.isBone) { k.getWorldQuaternion(q); os[k.name] = { k, r: k.quaternion.clone(), i: q.clone().invert(), d: new T.Quaternion() }; } if (k.isMesh) { k.castShadow = k.receiveShadow = true; k.frustumCulled = false; k.userData.bete = n; k.material.envMapIntensity = 1; peaux.push(k); troue(k.material, percee, "bete"); } });
    const ax = V(), dq = new T.Quaternion(), m = (nom, axe, angle) => { const j = os[nom]; if (j) j.d.multiply(dq.setFromAxisAngle(ax.copy(axe).applyQuaternion(j.i), angle)); };
    m.forme = v => { for (const k of peaux) k.morphTargetInfluences?.fill(v); };      // deuxième forme du modèle (peau de l'aile repliée), de 0 à 1
    const appuis = (B.appui ? PATTES.filter(([h]) => B.appui !== "arriere" || h[0] === "c") : []).map(([h, m, f]) => ({ h: os[h].k, m: os[m].k, f: os[f].k, lieu: os[f].k.getWorldPosition(V()), sens: os[f].i.clone().invert() }));
    const sol = c.p[1] === 0 || !B.vit ? haut(c.p[0], c.p[2]) : 0;
    A[n] = { n, B, c, g, os, appuis, m, peaux, mil, dim, r: dim.length() / 2, clic: -99, ph: alea(9), va: c.tour ? c.tour[2] * 2.1 : 0, pos: V(...c.p).setY(c.p[1] + sol), cap: c.cap || 0, lent: 1, face: 0, percee };
    g.position.copy(A[n].pos); g.rotation.y = A[n].cap;
    const e = document.createElement("button"); e.className = "repere3d"; e.type = "button"; e.innerHTML = `<i></i><span>${noms[n]}</span>`; e.onclick = () => choisit(n); points.append(e); A[n].e = e; A[n].o = points.appendChild(document.createElement("i")); A[n].o.className = "loupe3d"; }

  /* Repère d'échelle : une maquette d'humain ou de main à la taille réelle, et sa mesure écrite au-dessus */
  let mesure = null; if (M.echelle) { const [genre, taille, texte, [x, z], clarte = M.eau ? 1 : 1.6] = M.echelle, o = lus[genre];      // clarte : plus clair en forêt pour bien ressortir, plus sombre sur du sable blanc
    o.scale.setScalar(taille / { humain: 1.75, main: 18 }[genre]); o.position.set(x, haut(x, z), z); o.rotation.y = Math.atan2(-x, M.cam.r - z) - PI / 2 + (x < 0 ? .4 : -.4); scene.add(o);      // de trois quarts, face au visiteur
    o.traverse(k => { if (k.isMesh) { k.castShadow = k.receiveShadow = true; k.frustumCulled = false; k.material.color.setScalar(clarte); troue(k.material, percer, "roc"); } });
    mesure = new T.Mesh(new T.PlaneGeometry(160 / 56, 1).translate(0, .5, 0), new T.MeshBasicMaterial({ map: garde(toile(160, 56, (c, w, h) => { c.fillStyle = "#EEF5F5"; c.strokeStyle = "#0c1c21"; c.lineWidth = 7; c.lineJoin = "round"; c.font = "600 36px Atkinson,Verdana,sans-serif"; c.textAlign = "center"; c.strokeText(texte, w / 2, 40); c.fillText(texte, w / 2, 40); })), transparent: true, depthWrite: false, fog: false, toneMapped: false }));
    mesure.position.set(x, haut(x, z) + taille * 1.03, z); scene.add(mesure); }
  const NS = "http://www.w3.org/2000/svg", svg = boite.appendChild(document.createElementNS(NS, "svg")); svg.setAttribute("class", "liens3d"); svg.innerHTML = '<defs><marker id="pointe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 10 5 0 10z"/></marker></defs>'; let liens = [];

  /* Caméra : elle tourne un peu autour de la vitrine, s'approche de l'animal choisi */
  let vise = null, az = 0, el = 0, vaz = 0, vel = 0, zoom = 1, bouge = false, dx = 0, dy = 0, dernier, vivant = true, w = 1, h = 1, sx = 0, sy = 0; const cible = V(), oeil = V(), c2 = V(), o2 = V(), S = V(); let neuf = true;
  let leger = 0, vues = 0, duree = 0, lourd = 0, depart;   // machine lente : on allège (netteté et ombres), puis encore (sans ombres), puis on prévient le jeu ; jamais de retour en arrière
  const taille = () => { w = boite.clientWidth; h = boite.clientHeight; rendu.setPixelRatio(Math.min(devicePixelRatio, w > 1600 ? 1.25 : 1.75) * [1, .7, .5, .5][leger]); rendu.setSize(w, h); cam.aspect = w / h; cam.fov = w < h ? 46 : 36; neuf ||= calme.matches; }; const ro = new ResizeObserver(taille); ro.observe(boite); taille();
  const rayon = new T.Raycaster(), souris = new T.Vector2();
  const dessous = e => { const r = boite.getBoundingClientRect(); souris.set((e.clientX - r.left) / w * 2 - 1, 1 - (e.clientY - r.top) / h * 2); rayon.setFromCamera(souris, cam); const t = rayon.intersectObjects(Object.values(A).flatMap(a => a.peaux), false)[0]; return t && t.object.userData.bete; };
  const C = rendu.domElement, doigts = new Map(); let survol = null, ecart = 0;
  C.onpointerdown = e => { C.setPointerCapture(e.pointerId); doigts.set(e.pointerId, [e.clientX, e.clientY]); bouge = false; dx = dy = vaz = vel = 0; ecart = 0; };
  C.onpointermove = e => { const p = doigts.get(e.pointerId); if (!p) { if (e.pointerType === "mouse") { survol = dessous(e) || null; C.style.cursor = survol ? "pointer" : "grab"; } return; }
    const mx = e.clientX - p[0], my = e.clientY - p[1]; doigts.set(e.pointerId, [e.clientX, e.clientY]);
    if (doigts.size === 2) { const [a, b] = [...doigts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (ecart) zoom = clamp(zoom * ecart / d, .6, 1.25); ecart = d; bouge = true; return; }
    dx += mx; dy += my; if (Math.hypot(dx, dy) > 6) bouge = true; C.style.cursor = "grabbing"; vaz = -mx * (vise ? .008 : .0026); vel = my * .004; tourne(); };
  const tourne = () => { az = vise ? az + vaz : clamp(az + vaz, -.55, .55); el = clamp(el + vel, vise ? -.16 : -.12, vise ? .78 : .5); };
  C.onpointerup = C.onpointercancel = e => { doigts.delete(e.pointerId); C.style.cursor = "grab"; if (bouge || e.type !== "pointerup") return; vaz = vel = 0; const n = dessous(e); if (n && n === vise) A[n].clic = 0; else if (n || vise) choisit(n || ""); };     // cliquer à côté : retour à la vue d'ensemble
  C.onwheel = e => { e.preventDefault(); zoom = clamp(zoom * (1 + e.deltaY * .0009), .6, 1.25); };

  function allege(brut, ms) {
    depart ??= ms; if (leger > 2 || ms - depart < 1500) return;                                     // le chargement ne compte pas
    if (brut > 2500) { vues = duree = 0; if (++lourd < 3) return; } else lourd = 0;                 // un seul grand trou : l'onglet était caché
    vues++; duree += brut; if (duree < 1200) return;
    const ips = vues * 1000 / duree; vues = duree = 0;
    if (leger < 2 && ips < 25) { leger++; spot.castShadow = leger < 2; spot.shadow.mapSize.set(1024, 1024); spot.shadow.map?.dispose(); spot.shadow.map = null; taille(); depart = ms; }   // on laisse le temps de se remettre avant de recompter
    else if (leger === 2 && ips < 8) { leger = 3; lent?.(); }                                       // même allégée, la 3D ne suit pas
  }
  function pas(ms) {
    if (!vivant) return; requestAnimationFrame(pas);
    const brut = ms - (dernier ?? ms), dt = Math.min(.05, brut / 1000); dernier = ms; if (!w || !h) return;
    allege(brut, ms);
    const fixe = calme.matches; if (!fixe) temps.value += dt; const t = temps.value, k = neuf || fixe ? 1 : 1 - Math.exp(-dt * 2.6);
    for (const a of Object.values(A)) { const { c, g, B } = a; a.clic += dt; a.lent = lerp(a.lent, vise === a.n ? 0 : 1, neuf ? 1 : 1 - Math.exp(-dt * 2));
      if (c.tour && !fixe) { a.ph += dt * a.va * a.lent; const [rx, rz] = c.tour, s = Math.sign(a.va); g.position.set(a.pos.x + rx * sin(a.ph), a.pos.y + a.r * .16 * sin(t * .7 + a.pos.x), a.pos.z + rz * cos(a.ph)); const y0 = Math.atan2(rz * sin(a.ph) * s, rx * cos(a.ph) * s), e = Math.atan2(sin(a.face - y0), cos(a.face - y0)); g.rotation.set(0, y0 + e * (1 - a.lent), 0);      // choisi, il se tourne vers le visiteur
        g.rotateX(.1 * sin(a.ph * 2) - s * .12); g.rotateZ(.06 * sin(t * .6)); }
      for (const j of Object.values(a.os)) j.d.identity(); B.bouge(a.m, fixe ? .6 : t + a.pos.x, fixe ? -1 : a.clic); for (const j of Object.values(a.os)) j.k.quaternion.copy(j.r).multiply(j.d); for (const q of a.appuis) campe(g, q);
      for (const p of a.peaux) { p.material.emissive.setHex(M.eau ? 0x2fb8b0 : 0xffb070); p.material.emissiveIntensity = lerp(p.material.emissiveIntensity, survol === a.n && !vise ? .1 : 0, .2); } }
    if (!fixe) { for (const f of animes) f(t); poussiere.position.set(sin(t * .13) * W * .012, sin(t * .09) * W * .01, cos(t * .11) * W * .012); scene.traverse(o => { if (o.name === "rayon") o.material.opacity = o.userData.o * (.65 + .35 * sin(t * .5 + o.userData.p)); }); }
    if (!doigts.size && Math.abs(vaz) + Math.abs(vel) > .0004) { tourne(); const f = fixe ? 0 : Math.exp(-dt * 4.5); vaz *= f; vel *= f; }
    /* cadrage */
    const a = vise && A[vise], etroit = w < 760; let R, th, ph;
    if (a) { a.g.updateMatrixWorld(); c2.copy(a.mil).applyMatrix4(a.g.matrixWorld); const f = cam.fov * PI / 360, demi = Math.atan(Math.tan(f) * Math.max(.3, (etroit ? w : w - 420) / h)); R = a.r * a.B.vue[2] / Math.min(sin(f), sin(demi)) * zoom * .92; th = a.capV + az; ph = a.B.vue[1] + el; c2.y += a.r * (a.B.haut || 0); }
    else { c2.set(0, M.cam.y, 0); const large = clamp(.68 / cam.aspect, 1, 1.5); R = M.cam.r * zoom * large; scene.fog.density = M.brume[1] / large; th = M.cam.az + az + (fixe ? 0 : .035 * sin(t * .16)); ph = M.cam.el + el; }
    o2.set(sin(th) * cos(ph), sin(ph), cos(th) * cos(ph)).multiplyScalar(R).add(c2); if (a) o2.y = Math.max(o2.y, haut(clamp(o2.x, -W / 2, W / 2), clamp(o2.z, -D / 2, D / 2)) + a.r * .12);
    cible.lerp(c2, k); oeil.lerp(o2, k); cam.position.copy(oeil); cam.lookAt(cible);
    sx = lerp(sx, a && !etroit ? 210 : 0, k); sy = lerp(sy, etroit ? (a ? h * .2 : 0) : a ? h * .03 : h * (M.salle ? .15 : .07), k); cam.near = Math.min(W * .004, R * .3); cam.setViewOffset(w, h, sx, sy, w, h);      // de très près, un animal minuscule ne doit pas être coupé
    percer.uA.value.copy(oeil); percer.uB.value.copy(cible); percer.uP.value = lerp(percer.uP.value, a ? 1 : 0, k); if (a) { percer.uR.value = a.r * .95; percer.uF.value = 1 - a.r * .8 / R; }
    for (const b of Object.values(A)) {      // un autre animal devant celui qu'on regarde s'efface en entier
      let devant = false; if (a && b !== a) { S.copy(b.mil).applyMatrix4(b.g.matrixWorld); const ab = o2.clone().sub(c2), u = clamp(S.clone().sub(c2).dot(ab) / ab.lengthSq(), 0, 1.2); devant = u > .12 && S.distanceTo(c2.clone().addScaledVector(ab, u)) < a.r * .9 + b.r; }
      b.percee.uR.value = 1e4; b.percee.uP.value = lerp(b.percee.uP.value, devant ? 1 : 0, k); for (const p of b.peaux) p.visible = b.percee.uP.value < .97; b.percee.uP.value < .021 && (b.percee.uP.value = 0); }
    /* projecteur : large sur toute la vitrine, serré sur l'animal choisi */
    spot.target.position.lerp(a ? c2 : S.set(0, W * .06, 0), k); spot.angle = lerp(spot.angle, a ? clamp(a.r * 2.1 / (W * .85), .07, .42) : .56, k); spot.shadow.bias = -.0006 * spot.angle / .56; spot.shadow.normalBias = W * .0009 * spot.angle / .56; spot.intensity = lerp(spot.intensity, a ? (M.eau ? 5.2 : 4.4) : 3.6, k); amb.intensity = lerp(amb.intensity, ambF * (a ? .75 : 1), k); neuf = false;
    if (mesure) { mesure.material.opacity = lerp(mesure.material.opacity, a ? .5 : 1, k); mesure.quaternion.copy(cam.quaternion); mesure.scale.setScalar(26 / h * 2 * Math.tan(cam.fov * PI / 360) * mesure.position.distanceTo(cam.position)); }      // toujours face au visiteur, et de la même taille à l'écran
    rendu.render(scene, cam);
    for (const b of Object.values(A)) { S.copy(b.mil).applyMatrix4(b.g.matrixWorld); const petit = b.r / S.distanceTo(cam.position) * h / (2 * Math.tan(cam.fov * PI / 360)) < 24; S.project(cam);      // un animal minuscule dans la vue d'ensemble est entouré
      b.o.style.display = petit ? "" : "none"; b.o.style.transform = `translate(${((S.x + 1) / 2 * w).toFixed(1)}px,${((1 - S.y) / 2 * h).toFixed(1)}px)`;
      S.copy(b.mil).applyMatrix4(b.g.matrixWorld); S.y += b.dim.y * .5; S.project(cam); b.sx = (S.x + 1) / 2 * w; b.sy = (1 - S.y) / 2 * h; b.e.style.transform = `translate(${clamp((S.x + 1) / 2 * w, Math.min(76, w / 2), w - Math.min(76, w / 2)).toFixed(1)}px,${((1 - S.y) / 2 * h).toFixed(1)}px)`; b.e.inert = !!vise; } points.classList.toggle("loin", !!vise); svg.style.display = liens.length && !vise ? "" : "none";
    for (const l of liens) { const p = A[l.de], q = A[l.vers]; l.el.setAttribute("d", `M${p.sx.toFixed(1)} ${p.sy.toFixed(1)}Q${((p.sx + q.sx) / 2).toFixed(1)} ${(Math.min(p.sy, q.sy) - 70).toFixed(1)} ${q.sx.toFixed(1)} ${q.sy.toFixed(1)}`); }
  }
  scene.updateMatrixWorld(true); requestAnimationFrame(pas);
  return {
    /* Qui mange qui : une flèche du prédateur vers sa proie, une mention sous les herbivores */
    liens(k) { svg.querySelectorAll(".l").forEach(e => e.remove()); liens = (k ? k.mange : []).map(([de, vers]) => { const el = svg.appendChild(document.createElementNS(NS, "path")); el.setAttribute("class", "l"); el.setAttribute("marker-end", "url(#pointe)"); return { de, vers, el }; });
      for (const b of Object.values(A)) k && k.plantes.includes(b.n) ? b.e.dataset.plus = "mange des plantes" : delete b.e.dataset.plus; },
    vise(n) { vise = A[n] ? n : null; az = el = vaz = vel = 0; zoom = 1; survol = null; if (vise) { const a = A[n]; a.clic = -.7; const f = PI / 2 + a.g.rotation.y, o = a.B.vue[0]; if (a.c.tour) { const s = cos(a.g.rotation.y) > 0 ? 1 : -1; a.face = (s > 0 ? 0 : PI) - s * (PI / 2 - o); a.capV = 0; } else a.capV = clamp([f - o, f + o].map(x => Math.atan2(sin(x), cos(x))).sort((x, y) => Math.abs(x) - Math.abs(y))[0], -.95, .95); } },
    ferme() { vivant = false; ro.disconnect(); scene.traverse(o => { if (o.isInstancedMesh) o.dispose(); if (o.geometry) o.geometry.dispose(); for (const m of [o.material].flat()) if (m) { m.map && m.map.dispose(); m.normalMap && m.normalMap.dispose(); m.dispose(); } }); aJeter.forEach(o => o.dispose()); rendu.dispose(); rendu.forceContextLoss(); boite.replaceChildren(); }
  };
}
