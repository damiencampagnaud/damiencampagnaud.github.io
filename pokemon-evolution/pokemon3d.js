/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/pokemon-evolution/ */
/* Personnages vivants : chaque image de Pokémon reçoit par-dessus son modèle 3D, et chaque dresseur sa propre image dont la tête et les bras bougent.
   L'image d'origine garde sa place et tous ses réglages (style.css, app.js) : ce fichier recopie seulement ses mouvements. Elle reste affichée
   si l'ordinateur est trop ancien, si un fichier manque ou si les animations sont coupées.
   Depuis app.js : vivant(élément, "attaque" | "touche" | "ko" | "joie"). Modèles dans modeles/, bibliothèque libre three.js (licence MIT) dans trois/. */
import * as T from "./trois/three.module.min.js";
import { GLTFLoader } from "./trois/GLTFLoader.js";
import { DRACOLoader } from "./trois/DRACOLoader.js";
const RAD = Math.PI / 180, { sin, cos, max, min, PI } = Math, borne = (x, a = 0, b = 1) => min(b, max(a, x)), doux = (t) => (t = borne(t), t * t * (3 - 2 * t));
/* forme : place de l'image fixe dans la vue 3D [gauche, bas, largeur, hauteur], écrite par outils/pokemon/portraits.py. attente : mouvement du modèle ; sinon il est fabriqué ici.
   gestes : [mouvement, début en s, fin en s, vitesse]. angle : 0 = de face. cadre : taille de la vue pour les grands gestes (bas : place gardée sous les pieds).
   ausol : deuxième pose, prise de temps en temps (Chenipan descend ramper sur ses pattes, puis reprend la pose de son image officielle). */
export const POKEMON = {
  evoli: { angle: -30, incline: 3, bord: .58, pose: [["Spine1",-.982,.125,.141,15.3],["Head",.129,.864,-.487,16.5],["LEar1",.242,-.952,-.185,33.4],["REar1",-.92,-.153,-.362,24],["LArm",-.053,0,-.999,5.2],["RArm",.999,.007,.033,25],["LForeArm",1,0,0,43.2],["RForeArm",1,0,0,6.4],["Tail3",1,0,0,16.6],["Tail1",-.965,-.245,-.088,41],["Tail2",.987,-.155,.045,32.7],["LHand",-.99,-.125,.065,28.3],["RHand",-.976,-.077,-.204,16.8]] }, carapuce: { angle: -38 }, pikachu: { angle: -38, saut: .36, base: "Impactrueno", gestes: { attaque: ["Impactrueno", .45, 3.1, 1.3] } },
  bulbizarre: { angle: -38, attente: "001aidle", gestes: { attaque: ["001fight_b", 0, 1.7, 1], ko: ["001ko", 0, 2, 1.5] } },
  mewtwo: { angle: -34, cadre: 2.9, attente: "00001_battlewait01", gestes: { attaque: ["00450_rangeattack01", 0, 2, 1], touche: ["00500_damage01", 0, .7, 1], ko: ["00520_down01_start", 0, 1.9, 1.2], joie: ["00300_roar01", 0, 2.3, 1] } },
  roucarnage: { angle: -52, vol: true, cadre: 2.9 }, chenipan: { angle: -60, incline: 6, cadre: 2.6, bas: .2, pose: [["Hips", 1, 0, 0, 45], ["Tail1", 1, 0, 0, 42], ["Tail2", 1, 0, 0, 30], ["Tail3", 1, 0, 0, 30], ["Spine1", 1, 0, 0, 20], ["Spine2", 1, 0, 0, -22], ["Spine1", 0, 1, 0, 24]], ausol: [["Hips", 1, 0, 0, 77], ["Spine1", 1, 0, 0, 85], ["Spine2", 1, 0, 0, -11], ["Head", 1, 0, 0, -71], ["Tail3", 1, 0, 0, 48], ["Spine1", 0, 1, 0, 14]] }, salameche: { angle: -19, incline: 6, pose: [["Spine1",.418,-.383,.824,16.3],["Jaw",1,0,0,13],["Head",-.584,.546,-.6,13.7],["LArm",.11,-.756,-.645,25.4],["RArm",-.008,-.998,.07,13.8],["LThigh",.851,-.084,.518,21.5],["RThigh",.011,.002,-1,24.6],["Tail1",0,-1,0,64.3],["Tail2",0,1,0,17.6],["Tail3",.291,.948,.125,48.8],["Tail4",1,0,0,8.9],["Tail5",-1,0,0,11.4],["Tail6",-1,0,0,19.5],["LFoot",-.851,.084,-.518,21.5],["RFoot",-.011,-.002,1,24.6],["TailA01",.999,.039,-.002,7]] }, rafflesia: { angle: -30, pose: [["LLeg", 0, 0, 1, -50], ["RLeg", 0, 0, 1, 50], ["LArm", 0, 0, 1, -22], ["RArm", 0, 0, 1, 22]] }, girafarig: { angle: -42 }, amonita: { angle: -38 }, relicanth: { angle: -160 }, moumouton: { angle: -36 },
};
Object.entries(window.FORMES || {}).forEach(([p, f]) => { if (POKEMON[p]) POKEMON[p].forme = f; });
/* dresseurs : tracés pour une image haute de 800. tete : [pivot, bas du cou, haut du cou, degrés] ; morceaux : [contour, pivot, bout, degrés, retard] */
export const DRESSEURS = {
  red: { tete: [[180, 240], 246, 185, 2.2], hanche: 470, morceaux: [[[[228, 250], [360, 250], [360, 375], [228, 375]], [236, 340], [320, 290], 9, .8], [[[-10, 199], [82, 199], [98, 232], [98, 266], [60, 264], [-10, 264]], [112, 262], [30, 225], -5, 1.5]] },
  blue: { tete: [[143, 272], 300, 215, 2.4], hanche: 490, morceaux: [] },
  green: { tete: [[205, 286], 300, 215, 2], hanche: 480, morceaux: [[[[-6, 400], [69, 379], [148, 296], [171, 289], [184, 314], [171, 343], [148, 357], [94, 429], [62, 464], [-6, 471]], [166, 316], [40, 430], 6, .8], [[[255, 291], [271, 307], [282, 357], [319, 386], [373, 436], [373, 457], [326, 461], [284, 421], [266, 371], [262, 336]], [266, 325], [350, 435], -5, 1.6]] },
  chen: { tete: [[154, 206], 212, 160, 1.7], hanche: 420, morceaux: [] },
};
const OU = ".heros,.voyageur,.poke,.mer,.ombre-brume,.creature,.chrono,.evoli-labo,.moumouton,.fiche-evoli,.mue,.dresseur,.essai3d", SEULS = "img.indice,img.dresseur-grand,img.dresseur-combat,img.chen,.envol";
const calme = () => document.documentElement.classList.contains("calme") || matchMedia("(prefers-reduced-motion:reduce)").matches;
const NOM = /images\/([a-z]+)\.webp$/, quelPerso = (e) => e.matches(".envol") ? "roucarnage" : e.src?.match(NOM)?.[1] || e.dataset.p;

/* ---------- le rendu : une seule carte graphique partagée, recopiée dans la toile de chaque personnage ---------- */
let R, camera, scene3d, loader, cote = 0, qualite = 1, arret = false;
function ouvrir() {
  if (R) return; const c = document.createElement("canvas");
  R = new T.WebGLRenderer({ canvas: c, alpha: true, antialias: true, failIfMajorPerformanceCaveat: !window.ESSAI3D }); R.setPixelRatio(1); R.setClearColor(0, 0); R.autoClear = false; R.setScissorTest(true);
  c.addEventListener("webglcontextlost", (e) => { e.preventDefault(); abandonner(); });
  scene3d = new T.Scene(); scene3d.add(new T.HemisphereLight(0xffffff, 0xd8cfc4, 2.35)); const l = new T.DirectionalLight(0xfff4e0, 1.55); l.position.set(-2.4, 4.4, 4.6); scene3d.add(l);
  camera = new T.OrthographicCamera(-1, 1, 1, -1, .1, 60); camera.position.set(0, 1.7, 10); camera.lookAt(0, .6, 0); camera.updateMatrixWorld();
  loader = new GLTFLoader().setDRACOLoader(new DRACOLoader().setDecoderPath("trois/"));
}
function abandonner() { arret = true; for (const f of figures.values()) f.rendre(); figures.clear(); }

/* ---------- les modèles ---------- */
const modeles = {}, charger = (p) => modeles[p] ??= preparer(p);
async function preparer(p) {
  ouvrir(); const info = POKEMON[p], g = await loader.loadAsync((window.MODELES || {})[p] || `modeles/${p}.glb`), o = g.scene, tour = new T.Group(), penche = new T.Group(); tour.add(penche); penche.add(o); tour.visible = false; scene3d.add(tour);
  const nets = new Map(), feu = { value: 0 };
  o.traverse((m) => { if (!m.isMesh) return; m.frustumCulled = false; if (!m.geometry.attributes.normal) lisser(m.geometry);
    const de = m.material; if (!nets.has(de) && de.name === "Flamme") nets.set(de, flamme(de, feu)); if (!nets.has(de)) { const n = new T.MeshLambertMaterial({ map: de.map, side: de.side, transparent: de.transparent, alphaTest: de.alphaTest, color: de.color }); if (n.map) n.map.anisotropy = 4; n.name = de.name;
      n.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace("#include <opaque_fragment>", `outgoingLight*=1.-${(info.bord || .36).toFixed(2)}*pow(1.-abs(dot(normalize(normal),normalize(vViewPosition))),1.7);\n#include <opaque_fragment>`); }; nets.set(de, n); } // bords un peu plus sombres : donne du volume
    m.material = nets.get(de); });
  const M = { p, info, feu, tour, penche, o, os: {}, noeuds: [], clips: g.animations, mix: new T.AnimationMixer(o), oeil: null, bouche: null };
  for (const n of nets.values()) { if (p === "evoli" && n.name === "material") M.oeil = n.map; if (p === "evoli" && n.name === "Mouth") M.bouche = n.map; }
  o.traverse((b) => { if (b.isBone) { const n = b.name.match(/[LR]?(?:Hips|Waist|Spine\d?|Neck\d?|Head|Jaw|Ear\d?|Tail\d|TailA01|Arm|ForeArm|Hand|Thigh|Leg|Foot|Feeler[A-F]?\d?)(?=_\d+$|$)/i); if (n) M.os[n[0][0].toUpperCase() + n[0].slice(1)] ??= b; } });
  const depart = clip(M, info.attente || info.base); if (depart) { M.mix.clipAction(depart).play(); M.mix.setTime(0); const pose = []; o.traverse((n) => pose.push([n, n.position.clone(), n.quaternion.clone(), n.scale.clone()])); M.mix.stopAllAction(); for (const [n, a, q, e] of pose) { n.position.copy(a); n.quaternion.copy(q); n.scale.copy(e); } }
  let leve = null; if (info.ausol) { const os = Object.values(M.os), avant = os.map((b) => b.quaternion.clone()); tour.updateMatrixWorld(true); for (const a of info.ausol) tourner(M, ...a); leve = os.map((b, i) => [b, null, b.quaternion.clone(), avant[i]]); for (const [b, , , a] of leve) b.quaternion.copy(a); }
  tour.updateMatrixWorld(true); for (const [n, x, y, z, d] of info.pose || []) tourner(M, n, x, y, z, d);
  tour.updateMatrixWorld(true); const b = new T.Box3().setFromObject(o, true), t = b.getSize(new T.Vector3()), c = b.getCenter(new T.Vector3()), k = 1 / max(t.y, t.z * .5, t.x * .5); o.scale.multiplyScalar(k); o.position.sub(c.setY(b.min.y)).multiplyScalar(k); M.haut = t.y * k;
  o.traverse((n) => { if (n !== o && !n.isMesh) M.noeuds.push([n, n.position.clone(), n.quaternion.clone(), n.scale.clone()]); });
  if (leve) { // à chaque étape entre les deux poses : de combien le remonter et l'avancer pour que l'arrière du corps reste posé au même endroit
    for (const l of leve) l[1] = l[0].quaternion.clone(); M.leve = leve; M.appui = []; const w = new T.Vector3();
    for (let e = 0; e <= 12; e++) { for (const [n, x, y] of leve) n.quaternion.slerpQuaternions(x, y, e / 12); tour.updateMatrixWorld(true); M.appui.push([-b.setFromObject(o, true).min.y, M.os.Tail2.getWorldPosition(w).z]); }
    const z = M.appui[0][1]; for (const a of M.appui) a[1] = z - a[1]; for (const [n, x] of leve) n.quaternion.copy(x);
  } return M;
}
function flamme(de, feu) { // elle éclaire au lieu d'être éclairée, et ondule : le pied ne bouge pas, la pointe danse ; jamais de clignotement
  const n = new T.MeshBasicMaterial({ map: de.map, side: T.DoubleSide }); n.name = de.name;
  n.onBeforeCompile = (s) => { s.uniforms.feu = feu; s.vertexShader = "uniform float feu;\n" + s.vertexShader.replace("#include <begin_vertex>", `#include <begin_vertex>
    float h=clamp(MAP_UV.y,0.,1.);h=1.-h;float w=h*h,a=feu*6.5-h*5.;transformed.x+=w*(.030*sin(a)+.012*sin(feu*10.3+position.z*40.));transformed.z+=w*.020*sin(feu*5.1-h*4.+1.3);transformed.y+=w*(.018*sin(feu*7.7+position.x*50.)+.010*sin(feu*4.3));`); };
  return n;
}
function lisser(g) { // modèle livré sans relief : la direction de chaque point est la moyenne des faces qui s'y touchent
  const P = g.attributes.position, I = g.index, n = I ? I.count : P.count, S = new Map(), a = new T.Vector3(), b = new T.Vector3(), c = new T.Vector3(), cle = (i) => `${P.getX(i).toFixed(4)},${P.getY(i).toFixed(4)},${P.getZ(i).toFixed(4)}`;
  const cles = Array.from({ length: P.count }, (_, i) => cle(i)); for (const k of cles) if (!S.has(k)) S.set(k, new T.Vector3());
  for (let t = 0; t < n; t += 3) { const [i, j, k] = [0, 1, 2].map((d) => I ? I.getX(t + d) : t + d); a.fromBufferAttribute(P, i); b.fromBufferAttribute(P, j); c.fromBufferAttribute(P, k); b.sub(a); c.sub(a); b.cross(c); for (const v of [i, j, k]) S.get(cles[v]).add(b); }
  const N = new Float32Array(P.count * 3); cles.forEach((k, i) => a.copy(S.get(k)).normalize().toArray(N, i * 3)); g.setAttribute("normal", new T.BufferAttribute(N, 3));
}
const clip = (M, n) => n && M.clips.find((c) => c.name.includes(n)), _q = new T.Quaternion(), _p = new T.Quaternion(), _v = new T.Vector3();
function tourner(M, n, x, y, z, deg) { const b = M.os[n]; if (!b || !deg) return; b.parent.updateWorldMatrix(true, false); b.parent.getWorldQuaternion(_p).invert(); _v.set(x, y, z).applyQuaternion(M.penche.getWorldQuaternion(_q)).applyQuaternion(_p).normalize(); b.quaternion.premultiply(_q.setFromAxisAngle(_v, deg * RAD)); }

/* ---------- les mouvements fabriqués ici, os par os ; t en secondes, k = de 0 à 1 dans le geste ---------- */
function descendre(M, k) { const e = k * 12, i = min(11, Math.floor(e)), [a, b] = [M.appui[i], M.appui[i + 1]]; for (const [n, x, y] of M.leve) n.quaternion.slerpQuaternions(x, y, k); M.penche.position.set(0, a[0] + (b[0] - a[0]) * (e - i), a[1] + (b[1] - a[1]) * (e - i)); M.tour.updateMatrixWorld(true); }
function attente(M, t, cache) {
  if (M.leve) { const c = t % 12; descendre(M, cache ? 0 : doux((c - 6) / 1.3) * (1 - doux((c - 9.8) / 1.5))); } // pose de son image pendant 6 s, puis il descend un moment au sol
  const p = t * 2.6, u = (...a) => tourner(M, ...a), regard = sin(t * .43) * doux((sin(t * .43 + 1.1) + .2) * 2); // il regarde un peu autour de lui, sans régularité
  for (const n of ["Spine", "Spine2"]) u(n, 1, 0, 0, 2.2 * sin(p)); for (const n of ["Neck1", "Neck2"]) { u(n, 1, 0, 0, 2.6 * sin(p)); u(n, 0, 0, 1, 2 * sin(t * 1.1)); }
  u("Head", 1, 0, 0, -2.8 * sin(p - .5)); u("Head", 0, 0, 1, 3.6 * sin(t * 1.3 + 1)); u("Head", 0, 1, 0, 9 * regard);
  for (const [c, g] of [["L", 1], ["R", -1]]) { const e = sin(p - .8) + .5 * sin(t * 1.7 + g); u(c + "Ear", 0, 0, 1, -g * 5 * e); u(c + "Ear1", 0, 0, 1, -g * 5 * e); u(c + "Ear2", 0, 0, 1, -g * 6 * sin(p - 1.4)); if (["carapuce", "salameche", "pikachu", "rafflesia"].includes(M.p)) { u(c + "Arm", 0, 0, 1, -g * 5 * sin(p - .6)); u(c + "Arm", 1, 0, 0, 4 * sin(p - .2 + g * .4)); } }
  u("Tail1", 0, 1, 0, 11 * sin(t * 2.1)); u("Tail2", 0, 1, 0, 10 * sin(t * 2.1 - .6)); u("Tail3", 0, 1, 0, 9 * sin(t * 2.1 - 1.1));
  for (const n of Object.keys(M.os)) if (/Feeler/.test(n) && M.p !== "evoli") u(n, 1, 0, 0, 5 * sin(p - n.length - n.charCodeAt(n.length - 1)));
  if (M.p === "moumouton" || M.p === "amonita" || M.p === "relicanth") { M.penche.scale.set(1 + .012 * sin(p), 1 - .02 * sin(p), 1); M.penche.rotation.z = .025 * sin(t * 1.2); }
}
function voler(M, t) {
  const c = t % 6.4, bat = min(1, doux((4.3 - c) * 1.6), doux(c * 2.5)), p = c * 2 * PI / .8, u = (...a) => tourner(M, ...a); M.penche.rotation.x = 30 * RAD; M.penche.position.y = -.05 * sin(p - .35) * bat + .02 * sin(t * 1.4); M.penche.updateMatrixWorld(true);
  for (const [k, g] of [["L", -1], ["R", 1]]) { u(k + "Arm", 0, 0, -1, g * (6 + 40 * sin(p) * bat + 2 * sin(t * 1.7) * (1 - bat))); u(k + "ForeArm", 0, 0, -1, g * (4 + 24 * sin(p - .9) * bat)); u(k + "Hand", 0, 0, -1, g * 22 * sin(p - 1.7) * bat); u(k + "Arm", 1, 0, 0, 10 * sin(p + 1.4) * bat); u(k + "Thigh", 1, 0, 0, 34); u(k + "Leg", 1, 0, 0, 14); u(k + "Foot", 1, 0, 0, 40); }
  u("Neck", 1, 0, 0, -26 - 3 * sin(p + .4) * bat); u("Tail1", 1, 0, 0, 12 + 5 * sin(p - .6) * bat);
}
function marcher(M, t) { const p = t * 13, u = (...a) => tourner(M, ...a); for (const [n, d] of [["LArm", 0], ["RArm", PI], ["LThigh", PI], ["RThigh", 0]]) u(n, 1, 0, 0, 26 * sin(p + d)); u("Head", 1, 0, 0, 3 * sin(p * 2)); u("Tail1", 0, 1, 0, 9 * sin(p)); u("LEar1", 1, 0, 0, -8 + 5 * sin(p * 2)); u("REar1", 1, 0, 0, -8 + 5 * sin(p * 2)); }
const GESTES = { // durée en s, puis le mouvement
  attaque: [.95, (M, k, u) => { const a = sin(PI * borne(k / .42)), b = sin(PI * borne((k - .22) / .6)); M.penche.rotation.x = (-9 * a + 15 * b) * RAD; u("Head", 1, 0, 0, 8 * a - 12 * b); for (const c of ["L", "R"]) { const g = c === "L" ? 1 : -1; u(c + "Ear1", 1, 0, 0, -38 * b); u(c + "Arm", 1, 0, 0, 16 * a - 44 * b); u(c + "Thigh", 1, 0, 0, -8 * a + 36 * b); u(c + "Arm", 0, 0, 1, M.os.Tail1 && !M.os.LEar1 ? g * 24 * b : 0); } u("Tail1", 1, 0, 0, -20 * a + 14 * b); if (M.bouche) M.bouche.offset.y = k > .15 && k < .8 ? -.5 : 0; }],
  touche: [.75, (M, k, u) => { const a = sin(PI * doux(k * 1.15)), s = sin(k * 26) * (1 - k); M.penche.rotation.x = -13 * a * RAD; u("Head", 1, 0, 0, 12 * a); u("Head", 0, 0, 1, 11 * s); for (const c of ["L", "R"]) u(c + "Ear1", 1, 0, 0, -34 * a); u("Tail1", 0, 1, 0, 18 * s); if (M.oeil) M.oeil.offset.y = k < .8 ? -.5 : 0; }],
  joie: [1.5, (M, k, u) => { const a = sin(PI * k), s = sin(k * 34) * a; u("Head", 1, 0, 0, -13 * a); u("Head", 0, 0, 1, 7 * sin(k * 17) * a); for (const c of ["L", "R"]) { const g = c === "L" ? 1 : -1; u(c + "Ear1", 0, 0, 1, g * 9 * a); u(c + "Arm", 0, 0, 1, M.os.LEar1 && M.p === "evoli" ? 0 : g * 30 * a); } u("Tail1", 0, 1, 0, 30 * s); u("Tail2", 0, 1, 0, 18 * s); if (M.bouche) M.bouche.offset.y = k > .08 && k < .85 ? -.5 : 0; }],
  ko: [1, (M, k, u) => { const a = doux(k * 1.6); M.penche.rotation.z = 16 * a * RAD; u("Head", 1, 0, 0, 20 * a); for (const c of ["L", "R"]) { u(c + "Ear1", 1, 0, 0, -45 * a); u(c + "Arm", 1, 0, 0, -26 * a); u(c + "Thigh", 1, 0, 0, 26 * a); } if (M.oeil) M.oeil.offset.y = -.5; }, true],
};

/* ---------- un personnage affiché ---------- */
const figures = new Map(); // élément d'origine -> Figure
class Figure {
  constructor(e, p) { this.e = e; this.p = p; this.humain = DRESSEURS[p]; this.t = p === "chenipan" ? 3 : Math.random() * 9; this.nom = null; this.clin = 1.5 + Math.random() * 3; this.c = document.createElement("canvas"); this.c.className = "vif3d"; this.c.setAttribute("aria-hidden", "true"); this.x = this.c.getContext("2d"); this.lancer(); }
  async lancer() { try { this.M = await (this.humain ? souple(this.p) : charger(this.p)); if (this.humain) return; await new Promise((f) => setTimeout(f)); } catch (x) { console.warn("Personnage 3D indisponible :", this.p, x?.message); this.perdu = true; if (!R) abandonner(); } }
  rendre() { this.c.remove(); this.e.style.visibility = this.e.style.animationName = ""; }
  jouer(n) { this.nom = n; this.k = 0; this.photo(); }
  photo() { if (this.M?.noeuds) { this.avant = this.M.noeuds.map(([n]) => this.der?.get(n) || null); this.fondu = 0; } } // pose de départ d'un enchaînement en douceur
  poser(dt) {
    const M = this.M, i = M.info; this.t += dt; for (const [n, a, q, e] of M.noeuds) { n.position.copy(a); n.quaternion.copy(q); n.scale.copy(e); } M.penche.rotation.set(0, 0, 0); M.penche.position.set(0, 0, 0); M.penche.scale.set(1, 1, 1); M.tour.rotation.set((i.incline || 0) * RAD, (this.angle ?? i.angle) * RAD, 0); M.feu.value = this.t; if (M.oeil) M.oeil.offset.y = 0; if (M.bouche) M.bouche.offset.y = 0; M.tour.updateMatrixWorld(true); M.mix.stopAllAction();
    const jouerClip = (n, t) => { const a = M.mix.clipAction(clip(M, n)); a.play(); a.time = t; M.mix.update(0); if (i.saut) for (const [n, p] of M.noeuds) n.position.lerp(p, 1 - i.saut); }; // saut : part gardée des bonds trop hauts du modèle
    let g = this.nom && i.gestes?.[this.nom], fini = false;
    if (this.nom && !g && !GESTES[this.nom]) this.nom = null;
    if (g) { this.k += dt * g[3]; const t = g[1] + this.k; fini = t >= g[2]; jouerClip(g[0], min(t, g[2] - .001)); }
    else {
      const marche = this.e.closest?.(".marche"); if (!!marche !== !!this.marche) { this.marche = !!marche; this.photo(); }
      if (this.libre) jouerClip(this.libre, this.t % clip(M, this.libre).duration); else if (this.fixe) { /* pose de départ */ } else if (this.e.matches(".envol") || this.vol) voler(M, this.t); else if (marche) marcher(M, this.t); else if (i.attente) { const d = clip(M, i.attente).duration, t = this.t % d; if (t < this.tour) this.photo(); this.tour = t; jouerClip(i.attente, t); } else attente(M, this.t, this.e.matches(".indice"));
      if (this.nom) { const G = GESTES[this.nom]; this.k += dt; fini = this.k >= G[0]; M.tour.updateMatrixWorld(true); G[1](M, min(1, this.k / G[0]), (...a) => tourner(M, ...a)); }
      else if (M.oeil && !this.fixe) { this.clin -= dt; if (this.clin < 0) { M.oeil.offset.y = -.5; if (this.clin < -.13) this.clin = 2 + Math.random() * 3.5; } }
    }
    if (fini && this.nom !== "ko") { this.nom = null; this.photo(); }
    if (this.avant && this.fondu < .28) { this.fondu += dt; const k = doux(this.fondu / .28); M.noeuds.forEach(([n], j) => { const a = this.avant[j]; if (a) { n.position.lerp(a[0], 1 - k); n.quaternion.slerp(a[1], 1 - k); n.scale.lerp(a[2], 1 - k); } }); } else this.avant = null;
    this.der ??= new Map(); for (const [n] of M.noeuds) { const d = this.der.get(n); if (d && !this.avant?.includes(d)) { d[0].copy(n.position); d[1].copy(n.quaternion); d[2].copy(n.scale); } else this.der.set(n, [n.position.clone(), n.quaternion.clone(), n.scale.clone()]); }
  }
  dessiner(dt) {
    const e = this.e, s = getComputedStyle(e); if (!this.M || this.perdu) return; if (s.display === "none" || !e.offsetParent && s.position !== "fixed" && !e.offsetWidth) { this.c.style.display = "none"; return; }
    let l = e.offsetWidth, h = e.offsetHeight, x = e.offsetLeft, y = e.offsetTop; if (!l || !h || +s.opacity === 0) { this.c.style.display = "none"; return; }
    const dansBoite = s.objectFit === "contain" && e.naturalWidth, r = dansBoite ? e.naturalWidth / e.naturalHeight : l / h; if (dansBoite) { const L = min(l, h * r), H = L / r; x += (l - L) / 2; y += h - H; l = L; h = H; }
    if (s.animationName.startsWith("respire")) e.style.animationName = "none"; // il respire déjà pour de vrai
    /* la vue : l'image fixe occupe [gauche, bas, largeur, hauteur], avec de la place autour pour bouger */
    const F = this.humain ? [0, 0, r, 1] : e.matches(".envol") ? [-.62, -.28, 1.24 * 1.12, 1.12] : this.M.info.forme || [-.6, 0, 1.2, 1.2], u = h / F[3], S = this.humain ? 1.24 : this.M.info.cadre || max(1.75 * F[3], 1.42 * F[2]), cx = F[0] + F[2] / 2, bas = this.humain ? -.12 : this.M.info.bas ? F[1] - this.M.info.bas * F[3] : this.M.info.cadre ? F[1] + F[3] / 2 - S / 2 : F[1] - .28 * F[3], cotePx = S * u;
    const px = Math.round(min(860, max(48, cotePx * min(devicePixelRatio || 1, 2) * (window.echelle3d || agrandissement(e))) * qualite)); if (this.c.width !== px) this.c.width = this.c.height = px;
    if (this.humain) this.M.regler(this.t += dt, S, cx, bas, r); else this.poser(dt);
    if (cote < px) { cote = px; R.setSize(px, px, false); } R.setViewport(0, 0, px, px); R.setScissor(0, 0, px, px); R.clear();
    if (this.humain) R.render(this.M.scene, this.M.camera);
    else { camera.left = cx - S / 2; camera.right = cx + S / 2; camera.bottom = bas - .6 * cos(6.28 * RAD) ; camera.top = camera.bottom + S; camera.updateProjectionMatrix(); this.M.tour.visible = true; R.render(scene3d, camera); this.M.tour.visible = false; }
    this.x.clearRect(0, 0, px, px); this.x.drawImage(R.domElement, 0, cote - px, px, px, 0, 0, px, px);
    if (e.closest(".relicanth") && e.closest(".poke")) { const g = this.x.createLinearGradient(0, 0, 0, px), z = (v) => borne((S - (bas === undefined ? 0 : F[1] - bas + F[3] * (1 - v))) / S); g.addColorStop(z(.66), "#000"); g.addColorStop(z(.9), "#0000"); this.x.globalCompositeOperation = "destination-in"; this.x.fillStyle = g; this.x.fillRect(0, 0, px, px); this.x.globalCompositeOperation = "source-over"; }
    const X = x + l / 2 - cotePx / 2, Y = y + h - (S + bas - F[1]) * u, [ox, oy] = s.transformOrigin.split(" ").map(parseFloat), c = this.c.style;
    Object.assign(c, { display: "block", left: X + "px", top: Y + "px", width: cotePx + "px", height: cotePx + "px", transformOrigin: `${ox + e.offsetLeft - X}px ${oy + e.offsetTop - Y}px`, transform: s.transform, scale: s.scale, rotate: s.rotate, translate: this.pourcent(s.translate, e), opacity: s.opacity, filter: s.filter, zIndex: s.zIndex });
    if (!this.c.isConnected) { e.after(this.c); e.style.visibility = "hidden"; }
  }
  pourcent(t, e) { return t.includes("%") ? t.split(" ").map((v, i) => v.endsWith("%") ? parseFloat(v) / 100 * (i ? e.offsetHeight : e.offsetWidth) + "px" : v).join(" ") : t; }
}
const agrandissement = (e) => { const s = document.getElementById("scene"); const r = s?.getBoundingClientRect(); return r ? max(r.width, r.height) / s.offsetWidth || 1 : 1; };

/* ---------- les dresseurs : leur image se plie en douceur, sans être redessinée ---------- */
const plis = {}, souple = (p) => plis[p] ??= (async () => {
  ouvrir(); const D = DRESSEURS[p], im = new Image(); im.src = (window.IMAGES || {})[p] || `images/${p}.webp`; await im.decode(); const L = im.naturalWidth, H = im.naturalHeight, K = H / 800, masque = new Uint8Array(L * H * 4);
  const dedans = (c, x, y) => { let d = false; for (let i = 0, j = c.length - 1; i < c.length; j = i++) if ((c[i][1] > y) !== (c[j][1] > y) && x < (c[j][0] - c[i][0]) * (y - c[i][1]) / (c[j][1] - c[i][1]) + c[i][0]) d = !d; return d; };
  for (let y = 0, i = 0; y < H; y++) for (let x = 0; x < L; x++, i += 4) { let pris = false; D.morceaux.forEach(([c], n) => { const e = 2.2, X = x / K, Y = y / K, ici = dedans(c, X, Y); if (ici) pris = true; if (ici || dedans(c, X + e, Y) || dedans(c, X - e, Y) || dedans(c, X, Y + e) || dedans(c, X, Y - e)) masque[i + n] = 255; }); masque[i + 2] = pris ? 0 : 255; masque[i + 3] = 255; }
  const tex = new T.Texture(im); tex.premultiplyAlpha = true; tex.flipY = false; tex.generateMipmaps = false; tex.minFilter = tex.magFilter = T.LinearFilter; tex.needsUpdate = true; const mas = new T.DataTexture(masque, L, H); mas.minFilter = mas.magFilter = T.LinearFilter; mas.needsUpdate = true;
  const vide = [[], [0, 0], [1, 0], 0, 0], m = [D.morceaux[0] || vide, D.morceaux[1] || vide], U = { image: { value: tex }, masque: { value: mas }, vue: { value: new T.Vector4() }, taille: { value: new T.Vector2(L / K, 800) }, t: { value: 0 }, cou: { value: new T.Vector4(...D.tete[0], D.tete[1], D.tete[2]) }, tete: { value: D.tete[3] * RAD }, hanche: { value: D.hanche }, axe: { value: m.map((q) => new T.Vector4(...q[1], ...q[2])) }, tours: { value: m.map((q) => new T.Vector2(q[3] * RAD, q[4])) } };
  const mat = new T.ShaderMaterial({ uniforms: U, blending: T.NoBlending, depthTest: false, vertexShader: "varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}", fragmentShader: `
    varying vec2 v;uniform sampler2D image,masque;uniform vec4 vue,cou,axe[2];uniform vec2 taille,tours[2];uniform float t,tete,hanche;
    float d(float x){x=clamp(x,0.,1.);return x*x*(3.-2.*x);}
    vec2 r(vec2 p,vec2 b,float a){float c=cos(-a),s=sin(-a);p-=b;return b+vec2(p.x*c-p.y*s,p.x*s+p.y*c);}
    vec4 lire(vec2 p,int n){vec2 q=p/taille;if(q.x<0.||q.y<0.||q.x>1.||q.y>1.)return vec4(0.);vec4 m=texture2D(masque,q);float k=n==0?m.r:n==1?m.g:m.b;return texture2D(image,q)*smoothstep(.35,.65,k);}
    vec4 bras(vec2 p,int n,vec4 a,vec2 o){vec2 e=a.zw-a.xy;float w=d((dot(p-a.xy,e)/dot(e,e)-.04)/.6);return lire(r(p,a.xy,w*o.x*sin(t*1.85-o.y)),n);}
    void main(){vec2 p=vec2(vue.x+v.x*vue.z,vue.y+(1.-v.y)*vue.z);float haut=d((hanche-p.y)/240.);p.y+=haut*3.4*sin(t*1.85+.6);p.x+=haut*3.2*sin(t*.93); // souffle et balancement
      vec4 c=bras(p,0,axe[0],tours[0]);vec4 b=bras(p,1,axe[1],tours[1]);c=b+c*(1.-b.a);
      float a=d((cou.z-p.y)/(cou.z-cou.w))*tete*(sin(t*1.4)+.35*sin(t*.61));vec4 k=lire(r(p,cou.xy,a),2);gl_FragColor=k+c*(1.-k.a);}` });
  const sc = new T.Scene(), q = new T.Mesh(new T.PlaneGeometry(2, 2), mat); q.frustumCulled = false; sc.add(q);
  return { scene: sc, camera: new T.Camera(), regler(t, S, cx, bas, r) { U.t.value = t; U.vue.value.set((cx - S / 2) * 800, (1 - bas - S) * 800, S * 800, 0); } };
})();

/* ---------- la boucle ---------- */
let avant = 0, lent = 0, compte = 0;
function chercher() { const s = document.getElementById("scene") || document.body; for (const e of [...s.querySelectorAll(SEULS), ...[...s.querySelectorAll(OU)].flatMap((o) => [...o.querySelectorAll(":scope > img")])]) { const p = quelPerso(e); if (!figures.has(e) && (POKEMON[p] || DRESSEURS[p]) && !e.closest(".trace")) figures.set(e, new Figure(e, p)); } }
function image(ms) {
  if (arret) return; requestAnimationFrame(image); const dt = min(.1, (ms - avant) / 1000), vrai = ms - avant; avant = ms; if (document.hidden) return;
  if (calme()) { if (figures.size) { for (const f of figures.values()) f.rendre(); figures.clear(); } return; }
  chercher(); let vus = 0;
  for (const [e, f] of figures) { if (!e.isConnected) { figures.delete(e); f.c.remove(); continue; } if (quelPerso(e) !== f.p) { f.rendre(); figures.delete(e); continue; } try { f.dessiner(window.pause3d ? 0 : dt * (window.vitesse3d || 1)); vus += f.c.isConnected; } catch (x) { console.warn(x); f.rendre(); f.perdu = true; } }
  if (vus && vrai < 400) { lent += vrai; if (++compte === 90) { const m = lent / 90; lent = compte = 0; if (m > 34 && !window.ESSAI3D) { if (qualite > .45) qualite *= .7; else if (m > 60) abandonner(); } } } // ordinateur lent : moins de détails, puis les images fixes
}
window.vivant = (el, geste) => { const e = el?.matches?.("img,.envol") ? el : el?.querySelector?.("img,.envol"), f = e && figures.get(e); if (f) f.jouer(geste); return !!f; };
window.figures3d = figures;
try { ouvrir(); requestAnimationFrame(image); } catch { arret = true; }
const plusTard = (p) => charger(p).catch(() => {}); if (!arret && !calme() && !window.ESSAI3D) plusTard("evoli").then(async () => { for (const p of Object.keys(POKEMON)) { if (p === "evoli") continue; await new Promise((f) => setTimeout(f, 700)); await plusTard(p); } }); // les autres se préparent pendant la lecture
/* image fixe d'un Pokémon, dans la même pose et la même lumière (outils/pokemon/portraits.py) */
export async function portrait(p, taille = 480) {
  const M = await charger(p), N = 1100, S = 3; R.render(scene3d, camera); for (const [n, a, q, e] of M.noeuds) { n.position.copy(a); n.quaternion.copy(q); n.scale.copy(e); } M.tour.rotation.set((M.info.incline || 0) * RAD, M.info.angle * RAD, 0); M.tour.updateMatrixWorld(true); if (M.info.vol) voler(M, 4.75);
  camera.left = -S / 2; camera.right = S / 2; camera.bottom = -.9 - .6 * cos(6.28 * RAD); camera.top = camera.bottom + S; camera.updateProjectionMatrix(); cote = max(cote, N); R.setSize(cote, cote, false); R.setViewport(0, 0, N, N); R.setScissor(0, 0, N, N); R.clear(); M.tour.visible = true; R.render(scene3d, camera); M.tour.visible = false;
  const c = document.createElement("canvas"); c.width = c.height = N; const x = c.getContext("2d"); x.drawImage(R.domElement, 0, cote - N, N, N, 0, 0, N, N); const D = x.getImageData(0, 0, N, N).data; let a = N, b = 0, h = N, g = 0;
  for (let i = 0; i < N * N; i++) if (D[i * 4 + 3] > 8) { const X = i % N, Y = i / N | 0; a = min(a, X); b = max(b, X); h = min(h, Y); g = max(g, Y); }
  const L = b - a + 1, H = g - h + 1, k = min(1, taille / max(L, H)), o = document.createElement("canvas"); o.width = Math.round(L * k); o.height = Math.round(H * k); const y = o.getContext("2d"); y.imageSmoothingQuality = "high"; y.drawImage(c, a, h, L, H, 0, 0, o.width, o.height);
  return { toile: o, forme: [a / N * S - S / 2, (N - g - 1) / N * S - .9, L / N * S, H / N * S].map((v) => +v.toFixed(4)) };
}
