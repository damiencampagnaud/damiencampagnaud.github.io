/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/nouveaux-alleles/ */
/* BONUS « COPIE CONFORME » : l'élève est la cellule, il recopie son ADN bande par bande. Textes : contenu.js (page « copie »).
   Description validée par Damien le 2 janvier 2027. Après chaque retouche : node outils/nouveaux-alleles/essai-bonus.mjs */
"use strict";
const COPIE = (() => {
/* ========== 1. LES RÈGLES, sans écran ni son ========== */
const REGLES = {
  divisions: 8, bandes: 24,
  vitesses: [1.3, 1.55, 1.8, 2, 2.1, 2.2, 2.3, 2.4], facile: .72, // bandes par seconde ; au-delà de 2,5 un adulte ne suit plus
  tempos: [92, 96, 100, 104, 107, 110, 113, 116], tempoFacile: .8, mesures: 6, // mode en rythme : 1 mesure pour se préparer, 6 à jouer, 1 pendant la division
  sansFin: { vitesse: .1, tempo: 4 }, // après un sans-faute, ce que chaque division ajoute aux dernières valeurs, sans limite
  blessure: 20, soin: 2.5, repit: 1, // état de la cellule, sur 100 ; après une erreur, une seconde sans nouveau dégât
  ruban: { avance: 2.2, retard: .5 }, // en bandes : avance possible, retard permis
  rythme: { avance: .23, retard: .17, parfait: .07 }, // en secondes
  echauffement: 8, // premières bandes : une erreur ne compte pas
  points: 10, parfait: 15, multiple: 4,
};
/* une lettre par demi-temps : x = une bande à copier, . = une bande grise qui se copie seule */
const MOTIFS = [["x.x.x.x."], ["x.x.x.x.", "x.x.xxx."], ["x.x.xxx.", "x.xxx.x."], ["x.xxx.x.", "xxx.x.x."], ["x.xxx.x.", "xxx.x.x.", "x.x.xxx."], ["xxx.x.x.", "x.xx.xx."], ["x.xx.xx.", "x.xxx.x."], ["x.xx.xx.", "xxx.x.x.", "x.xxx.x."]];
/* les flèches ne disparaissent (fumée) qu'en difficile : choix de Damien */
const EFFETS = { facile: ["rayons"], normal: ["soleil", "rayons"], difficile: ["soleil", "rayons", "fumee"] }, MODES = ["classique", "rythme"], NIVEAUX = Object.keys(EFFETS);
const hasard = (n) => Math.floor(Math.random() * n), GRIS = 4;
const allure = (liste, n, plus) => liste[n - 1] ?? liste.at(-1) + (n - liste.length) * plus; // au-delà de la huitième division : mode sans fin
const demiTemps = (n, niveau) => 30 / (allure(REGLES.tempos, n, REGLES.sansFin.tempo) * (niveau === "facile" ? REGLES.tempoFacile : 1));

/* dire(quoi, détail) prévient l'écran : division, juste, essai, mutation, effet, copiee, detruite, fin. Couleurs et touches : 0 gauche, 1 haut, 2 bas, 3 droite */
function creerPartie(mode, niveau, dire = () => {}) {
  const p = { mode, niveau, rythme: mode === "rythme", etat: 100, score: 0, serie: 0, mieux: 0, erreurs: [], faites: 0, parfaits: 0, division: 0, sansFin: false, phase: "", t: 0, duree: 0, repit: 0, cellules: [0], moi: 0 };
  const multiple = () => Math.min(REGLES.multiple, 1 + Math.floor(p.serie / 10)), fenetre = () => p.rythme ? [REGLES.rythme.avance, REGLES.rythme.retard] : [REGLES.ruban.avance / p.v, REGLES.ruban.retard / p.v];
  const attendue = () => p.bandes.find((b) => b.lu === null), echauffe = (b) => p.division === 1 && p.bandes.indexOf(b) < REGLES.echauffement;
  function diviser() {
    const n = ++p.division, b = [], gris = [], motifs = MOTIFS[Math.min(n, MOTIFS.length) - 1]; let v;
    const bande = (t) => { const i = b.length; let c = hasard(4); if (i > 1 && c === b[i - 1].c && c === b[i - 2].c) c = (c + 1 + hasard(3)) % 4; b.push({ c, t, lu: null }); }; // jamais trois fois la même de suite
    if (p.rythme) { const e = p.e = demiTemps(n, niveau); v = 1 / e; for (let m = 1; m <= REGLES.mesures; m++) [...motifs[hasard(motifs.length)]].forEach((s, k) => { const t = (m * 8 + k) * e; s === "x" ? bande(t) : gris.push({ c: GRIS, t, lu: null }); }); }
    else { v = allure(REGLES.vitesses, n, REGLES.sansFin.vitesse) * (niveau === "facile" ? REGLES.facile : 1); for (let i = 0; i < REGLES.bandes; i++) bande(2.4 + i / v); }
    /* perturbations : aucune au début, une nouvelle par division, puis une au hasard, puis deux */
    const noms = EFFETS[niveau], liste = n === 1 ? [] : noms[n - 2] ? [noms[n - 2]] : [...noms].sort(() => Math.random() - .5).slice(0, n < 7 ? 1 : 2), deux = liste.length > 1;
    const effets = liste.map((nom, k) => { const i = deux ? 3 + k * 11 : 6 + hasard(5), g = b.slice(i, i + (deux ? 7 : 8)), E = { nom, debut: g[0].t - 2.2, fin: g.at(-1).t, dit: false }; for (const x of g) { x.effet = E; x.teinte = (x.c + 1 + hasard(3)) % 4; } return E; });
    Object.assign(p, { v, bandes: b, tout: [...b, ...gris].sort((a, c) => a.t - c.t), effets, t: 0, duree: 0, phase: "copie" }); dire("division", n);
  }
  function copier(b, c) { // c : la touche, ou null si la bande a été oubliée
    const juste = c === b.c;
    if (!juste && echauffe(b)) { if (p.rythme) { b.lu = b.c; b.quand = p.t; p.faites++; p.serie = 0; } dire("essai"); return; } // on recommence la bande, ou elle se copie seule en rythme
    b.lu = c ?? (b.c + 1 + hasard(3)) % 4; b.quand = p.t; p.faites++;
    if (juste) {
      p.serie++; p.mieux = Math.max(p.mieux, p.serie); b.parfait = p.rythme && Math.abs(b.t - p.t) < REGLES.rythme.parfait; if (b.parfait) p.parfaits++;
      p.score += (b.parfait ? REGLES.parfait : REGLES.points) * multiple(); p.etat = Math.min(100, p.etat + REGLES.soin); dire("juste", c);
    } else {
      p.serie = 0; if (p.repit <= 0) { p.etat -= REGLES.blessure; p.repit = REGLES.repit; }
      p.erreurs.push({ division: p.division, effet: b.effet?.nom || "" });
      if (p.etat <= 0) { p.phase = "detruite"; p.duree = 0; dire("detruite"); } else dire("mutation");
    }
  }
  /* dt : secondes écoulées ; ecart : correction pour rester calé sur la musique */
  function avancer(dt, ecart = 0) {
    p.t += dt + ecart; p.duree += dt; p.repit = Math.max(0, p.repit - dt);
    if (p.phase === "copie") {
      const retard = fenetre()[1], b = attendue(); if (!p.rythme && b && echauffe(b)) p.t = Math.min(p.t, b.t); // le ruban attend l'élève
      for (const g of p.tout) if (g.c === GRIS && g.lu === null && p.t >= g.t) { g.lu = GRIS; g.quand = g.t; }
      for (const o of p.bandes) if (o.lu === null && p.t > o.t + retard && p.phase === "copie") copier(o, null);
      for (const E of p.effets) if (!E.dit && p.t > E.debut && p.phase === "copie") { E.dit = true; dire("effet", E.nom); }
      if (p.phase === "copie" && !attendue() && p.t > p.bandes.at(-1).t + .5) {
        /* chaque cellule en donne deux ; la copie, avec ses mutations, va dans une seule des deux */
        if (p.sansFin) { p.cellules = p.cellules.slice(-128); p.moi = 127; } // l'image garde 256 cellules : la moitié où se trouve celle de l'élève (toujours la dernière), qui se divise
        const mutations = p.erreurs.filter((e) => e.division === p.division).length; p.cellules = p.cellules.flatMap((m, i) => [m, m + (i === p.moi ? mutations : 0)]); p.moi = p.moi * 2 + 1;
        p.phase = "division"; p.duree = 0; dire("copiee", 2 ** p.division);
      }
    } else if (p.phase === "division" && (p.rythme ? p.t >= 64 * p.e : p.duree > 2.2)) { if (p.division < REGLES.divisions || p.sansFin) diviser(); else { p.phase = "finie"; dire("fin", true); } }
    else if (p.phase === "detruite" && p.duree > 2.4) { p.phase = "perdue"; dire("fin", false); }
  }
  const aPortee = (b) => b.t - p.t < fenetre()[0];
  return Object.assign(p, { avancer, multiple, attendue, aPortee, commencer: diviser, continuer() { if (p.phase === "finie" && !p.erreurs.length) { p.sansFin = true; diviser(); } }, jouer(c) { const b = p.phase === "copie" && attendue(); if (b && aPortee(b)) copier(b, c); } }); // trop tôt : rien
}

/* ========== 2. LES SONS, composés ici : aucun fichier ========== */
let audio = null, maitre = null, souffle = null;
const NOTES = [440, 659.25, 392, 523.25], ACCORDS = [[110, [220, 261.6, 329.6]], [87.3, [174.6, 220, 261.6]], [130.8, [196, 261.6, 329.6]], [98, [196, 246.9, 293.7]]];
function ouvrirSon() { try { if (!audio) { audio = new AudioContext(); maitre = audio.createGain(); maitre.connect(audio.destination); } audio.resume().catch(() => {}); } catch { audio = null; } } // vieux navigateur : le jeu marche sans son
function son(f, d = .14, v = .14, apres = 0, type = "triangle") { if (audio?.state !== "running") return; jouerNote(maitre, audio.currentTime + apres, type, f, v, d); }
function jouerNote(sortie, t, type, f, v, d, f2) { const o = audio.createOscillator(), g = audio.createGain(); o.type = type; o.frequency.setValueAtTime(f, t); if (f2) o.frequency.exponentialRampToValueAtTime(f2, t + d * .7); g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + d); o.connect(g).connect(sortie); o.start(t); o.stop(t + d); }
function musique(debut, e, n) { // 8 mesures ; elle s'étoffe à chaque division
  const sortie = audio.createGain(); sortie.gain.value = .8; sortie.connect(maitre);
  if (!souffle) { souffle = audio.createBuffer(1, audio.sampleRate * .2, audio.sampleRate); const d = souffle.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; }
  const bruit = (t, filtre, f, v, d) => { const s = audio.createBufferSource(), b = audio.createBiquadFilter(), g = audio.createGain(); s.buffer = souffle; b.type = filtre; b.frequency.value = f; g.gain.setValueAtTime(v, t); g.gain.exponentialRampToValueAtTime(.001, t + d); s.connect(b).connect(g).connect(sortie); s.start(t); s.stop(t + d); };
  for (let m = 0; m < 8; m++) for (let k = 0; k < 8; k++) {
    const t = debut + (m * 8 + k) * e, [grave, tons] = ACCORDS[m % 4];
    if (k % 4 === 0 || (n > 5 && k === 6)) jouerNote(sortie, t, "sine", 135, .5, .18, 45);
    if (k % 2 === 0 || n > 2) bruit(t, "highpass", 7000, k % 2 ? .05 : .09, .05);
    if (k % 4 === 2 && m && n > 1) bruit(t, "bandpass", 1900, .22, .12);
    if (m === 7 && k > 3) bruit(t, "bandpass", 1500 + k * 150, .1 + k * .02, .1);
    if (m && [0, 3, 6].includes(k)) jouerNote(sortie, t, "triangle", grave, .26, e * 1.7);
    if (m && n > 3) jouerNote(sortie, t, "triangle", tons[(k + m) % 3] * 2, .035, e * .9);
  }
  return sortie;
}

/* ========== 3. LES DESSINS : 320 × 180 gros pixels ========== */
/* [clair, foncé, touche] : ni rouge ni vert, déjà pris par « mutation » et « normal » */
const COULEURS = [["#3fd0b8", "#1d7f74", "Q"], ["#ffd23f", "#b0811a", "Z"], ["#58a6ff", "#2a5cab", "S"], ["#ff86c8", "#a83f7c", "D"], ["#5b4a86", "#40336a"]], TEINTES = { soleil: "#ffe27a", fumee: "#b9b9c4", rayons: "#8fe9ff" };
const FLECHES = [["...#...", "..##...", ".######", "#######", ".######", "..##...", "...#..."], ["...#...", "..###..", ".#####.", "#######", "..###..", "..###..", "..###.."], ["..###..", "..###..", "..###..", "#######", ".#####.", "..###..", "...#..."], ["...#...", "...##..", "######.", "#######", "######.", "...##..", "...#..."]];
let x = null, p = null, calme = () => false; // la toile, la partie affichée, les animations coupées
const pas = (v) => Math.round(v * 4) / 4, borne = (v) => Math.max(0, Math.min(1, v)), TETE = 118, PAS = 15, PRETS = new Map();
/* chaque dessin est préparé une seule fois, puis recollé : tout redessiner à chaque image faisait ramer les ordinateurs modestes */
function tampon(cle, l, h, a, b, dessin) {
  let c = PRETS.get(cle);
  if (!c) { c = document.createElement("canvas"); c.width = l * 4; c.height = h * 4; const ecran = x; x = c.getContext("2d"); x.setTransform(4, 0, 0, 4, l * 2, h * 2); dessin(); x = ecran; PRETS.set(cle, c); }
  x.drawImage(c, pas(a) - l / 2, pas(b) - h / 2, l, h);
}
const bloc = (c, a, b, l, h) => { x.fillStyle = c; x.fillRect(pas(a), pas(b), l, h); }, grille = (lignes, c, a, b) => lignes.forEach((l, j) => [...l].forEach((s, i) => { if (s === "#") bloc(c, a + i, b + j, 1, 1); }));
const cadre = (c, e, a, b, l, h) => { x.strokeStyle = c; x.lineWidth = e; x.strokeRect(a, b, l, h); };
const disque = (c, a, b, r, e = 1) => tampon(`disque ${c} ${r} ${e}`, 2 * Math.ceil(r * e) + 4, 2 * r + 4, a, b, () => { for (let j = -r; j <= r; j++) { const w = Math.round(Math.sqrt(r * r - j * j) * e); bloc(c, -w, j, w * 2, 1); } });
/* une moitié de paire, avec sa flèche. voile : cachée ; nu : sans flèche ; fleche : autre que celle de la couleur ; faux : mutation */
const bande = (c, a, b, h, o = {}) => tampon(`bande ${c} ${h} ${!!o.voile} ${!!o.nu} ${o.fleche} ${!!o.faux}`, 20, 2 * h + 8, a, b, () => {
  const [clair, fonce] = COULEURS[c]; bloc("#120a1e", -6.5, -1, 13, h + 2); bloc(o.voile ? "#fff3b0" : clair, -5.5, 0, 11, h); bloc(o.voile ? "#f2d777" : fonce, -5.5, h - 2, 11, 2);
  if (!o.voile && !o.nu && c !== GRIS && h > 9) grille(FLECHES[o.fleche ?? c], "#1a0f2a", -3.5, Math.floor((h - 9) / 2)); if (o.faux) cadre("#ff4d4d", 1.5, -7, -1.5, 14, h + 3);
});
/* une paire vue dans la double hélice, plus ou moins de profil */
const barreau = (haut, bas, a, b, h, o = {}) => tampon(`barreau ${haut} ${bas} ${h} ${!!o.voile} ${!!o.faux}`, 20, 2 * h + 8, a, b, () => {
  bloc("#120a1e", -5, -h, 10, 2 * h); bloc(o.voile ? "#fff3b0" : COULEURS[haut][0], -4, -h, 8, h - .5); bloc(o.voile ? "#f2d777" : COULEURS[bas][0], -4, .5, 8, h - .5); if (o.faux) cadre("#ff4d4d", 1.5, -5.5, -h - .5, 11, 2 * h + 1);
});
const VACUOLES = Array.from({ length: 9 }, (_, i) => [i * 37 + 12, 25 + (i * 53) % 125, 5 + (i * 7) % 9, .5 + (i % 3) * .3]), FUMEE = Array.from({ length: 12 }, (_, i) => [i * 29, 30 + (i * 41) % 80, 8 + (i * 5) % 9]);
function decor(t) {
  bloc("#21143a", 0, 0, 320, 180); for (const [a, b, r, v] of VACUOLES) { const d = calme() ? 0 : Math.sin(t * v * .5 + a) * 4; disque("#2b1b4b", a + d, b, r, 1.15); disque("#36235c", a + d - 1, b - 1, Math.max(2, r - 3), 1.1); }
  bloc("#170d2a", 0, 124, 320, 56); bloc("#4b3478", 0, 123, 320, 1);
}
function aspect(b, a) { // ce que la perturbation fait à une bande pas encore copiée
  const E = b.effet; if (!E || b.lu !== null || p.t < E.debut) return null;
  if (E.nom === "soleil") return a > TETE + PAS * 1.4 ? { c: b.c, voile: true } : null;
  return E.nom === "fumee" ? { c: b.c, nu: true } : { c: b.teinte, fleche: b.c };
}
function ruban() {
  const pos = (b) => TETE + (b.t - p.t) * p.v * PAS, y = 56, yc = 73.5, R = 20, clair = "#cdbcf0", fonce = "#66549a";
  /* l'ADN est torsadé à droite, s'ouvre devant la machine, et se retorsade à gauche une fois copié */
  const angle = (a) => Math.PI / 3 * (p.t * p.v + (a - TETE) / PAS), tors = (a) => { const w = borne(a > TETE ? (a - 203) / 30 : (54 - a) / 30); return w * w * (3 - 2 * w); }, H = (a) => { const w = tors(a); return R * (1 - w + w * Math.cos(angle(a))); };
  const montants = (devant) => { for (const [de, a] of [[-2, 54], [203, 322]]) for (let k = de; k < a; k += 2) { const h = H(k), s = Math.sin(angle(k)) > 0; bloc(devant ? clair : fonce, k, yc + (s === devant ? -h : h) - 1.5, 2.25, 3.5); } };
  montants(false); bloc(clair, 54, y - 4, 149, 3);
  for (const b of p.tout) { // l'ancien brin s'écarte à l'approche de la machine
    const a = pos(b); if (a < TETE - 4 || a > 203) continue; const k = borne(1 - (a - TETE - 22) / 60), d = k * k * 34, o = aspect(b, a);
    x.globalAlpha = 1 - k * .75; bande(o?.c ?? b.c, a, y + 20 + d, 14, o || {}); bloc(clair, a - 8, y + 35 + d, 16, 2.5); x.globalAlpha = 1;
  }
  const g = p.rythme && !calme() ? Math.round(borne(1 - ((p.t / p.e / 2 + 100) % 1) * 3) * 2) : 0; // la machine qui copie bat la mesure
  disque("#6d3fa0", TETE, y + 17, 31 + g, .78); disque("#8c57c4", TETE - 1, y + 16, 28 + g, .78); disque("#432468", TETE, y + 17, 21, .62);
  for (const b of p.tout) {
    const a = pos(b); if (a < -12 || a > 335) continue; const o = aspect(b, a), copie = b.lu !== null, faux = copie && b.lu !== b.c;
    if (tors(a) > 0) { const h = H(a), n = Math.max(1, Math.round(Math.abs(h)) - 1), bas = copie ? b.lu : b.c, c = o?.c; barreau(c ?? (h > 0 ? b.c : bas), c ?? (h > 0 ? bas : b.c), a, yc, n, { voile: o?.voile, faux }); continue; }
    bande(o?.c ?? b.c, a, y, 17, o || {}); if (!copie) continue;
    const k = calme() ? 0 : (1 - Math.min(1, (p.t - b.quand) * 9)) * 12; bande(b.lu, a, y + 20 + k, 15, { faux }); bloc(clair, a - 8, y + 36 + k, 16, 2.5); if (b.parfait && p.t - b.quand < .3) bloc("#fff", a - 1.5, y - 12, 3, 3);
  }
  montants(true); const b = p.attendue(); if (!b) return;
  const a = p.rythme ? TETE : Math.min(pos(b), TETE + PAS * 2.2), c = p.aPortee(b) ? "#fff" : "#9c8bc0"; cadre(c, 1.25, pas(a - 7.5), y - 2, 15, 40); grille(["#####", ".###.", "..#.."], c, a - 2.5, y - 10);
}
/* les cellules : à chaque division, chacune en donne deux. Rouge : porte au moins une mutation. k : avancement de la division, de 0 à 1 */
function place(i, n, a, b, l, h) { for (let k = 1; k <= n; k++) { const d = (i >> (n - k)) & 1 ? 1 : -1; if (k % 2) a += d * l / 2 ** ((k + 1) / 2 + 1); else b += d * h / 2 ** (k / 2 + 1); } return [a, b]; }
function colonie(a, b, l, h, k, t) {
  const n = Math.log2(p.cellules.length), rayon = (m) => Math.max(1, Math.floor(Math.min(l / 2 ** Math.ceil(m / 2), h / 2 ** Math.floor(m / 2)) * .47)), r = rayon(n), r0 = n && k < 1 ? rayon(n - 1) : r, taille = Math.round(r0 + (r - r0) * k);
  p.cellules.forEach((m, i) => {
    let [u, v] = place(i, n, a, b, l, h); if (k < 1 && n) { const [u0, v0] = place(i >> 1, n - 1, a, b, l, h); u = u0 + (u - u0) * k; v = v0 + (v - v0) * k; }
    const moi = i === p.moi, mute = m > 0 || (moi && p.phase === "copie" && p.erreurs.some((e) => e.division === p.division)), g = moi && !calme() && taille > 3 ? Math.round(Math.sin(t * 4) * .6) : 0;
    if (moi) disque("#fff", u, v, taille + 1 + g); disque(mute ? "#c94a5c" : "#8c57c4", u, v, taille + g); if (taille > 2) disque(mute ? "#5e1524" : "#432468", u, v, Math.max(1, Math.round(taille * .45)));
  });
}
function grandes(t) { // au milieu de l'écran : la division, ou la cellule qui s'autodétruit
  if (p.phase === "detruite") { const k = Math.min(1, p.duree / 2); for (let i = 0; i < 26; i++) { const a = i * 2.4; disque(i % 2 ? "#8c57c4" : "#ff8a8a", 160 + Math.cos(a) * k * (30 + i * 3), 76 + Math.sin(a) * k * (20 + i), Math.round((1 - k) * 7) + 1); } return; }
  const k = calme() ? 1 : borne((p.duree - .25) / 1.1); colonie(160, 80, 150, 80, k * k * (3 - 2 * k), t);
}
function ambiance(t) { // une teinte en fondu derrière l'ADN, jamais de clignotement. Rend le nom de la perturbation en cours
  let actif = ""; for (const E of p.effets) {
    const k = borne((p.t - E.debut) / .6) * borne((E.fin + .5 - p.t) / .5); if (k <= 0) continue; actif = E.nom;
    x.globalAlpha = k * .18; bloc(TEINTES[E.nom], 0, 0, 320, 124);
    if (E.nom === "fumee") { x.globalAlpha = k * .16; for (const [a, b, r] of FUMEE) disque("#d9d9e2", (a + (calme() ? 0 : t * 9)) % 345 - 12, b, r, 1.3); }
    x.globalAlpha = 1;
  }
  return actif;
}

/* ========== 4. L'ÉCRAN DU JEU ========== */
/* cinq records au plus par mode et par niveau ; un pseudo n'y apparaît qu'une fois, avec son meilleur score */
const RECORDS = {
  cle: "nouveaux-alleles-copie",
  tout() { try { const t = JSON.parse(localStorage.getItem(this.cle)); return t && typeof t === "object" ? t : {}; } catch { return {}; } },
  lire(quoi) { const l = this.tout()[quoi]; return Array.isArray(l) ? l.filter((r) => typeof r?.nom === "string" && Number.isFinite(r.score)).slice(0, 5) : []; },
  ecrire(quoi, l) { try { localStorage.setItem(this.cle, JSON.stringify({ ...this.tout(), [quoi]: l })); } catch { /* stockage indisponible */ } },
  ajouter(quoi, nom, score, division) { if (!score) return; const l = this.lire(quoi), deja = l.find((r) => r.nom === nom); if (!deja) l.push({ nom, score, division }); else if (score > deja.score) Object.assign(deja, { score, division }); this.ecrire(quoi, l.sort((a, b) => b.score - a.score).slice(0, 5)); },
  renommer(avant, apres) { for (const m of MODES) for (const n of NIVEAUX) { const l = this.lire(m + "-" + n), r = l.find((k) => k.nom === avant); if (r) { r.nom = apres; this.ecrire(m + "-" + n, l); } } },
};
/* place de la touche sur le clavier : Z Q S D en français, W A S D sur un clavier anglais */
const TOUCHES = { KeyA: 0, KeyW: 1, KeyS: 2, KeyD: 3, ArrowLeft: 0, ArrowUp: 1, ArrowDown: 2, ArrowRight: 3 };
let pseudo = "", mode = "classique", niveau = "normal", enCours = null; // gardés d'une visite à l'autre, tant que la page reste ouverte

/* boite : la page ; s : ses textes ; immobile() : animations coupées ; muet() : son coupé. Rend { pause, arreter } */
function ouvrir(boite, s, { immobile, muet }) {
  const fleche = (i) => `<svg viewBox="0 0 7 7" shape-rendering="crispEdges" aria-hidden="true">${FLECHES[i].map((l, j) => [...l].map((c, k) => c === "#" ? `<rect x="${k}" y="${j}" width="1" height="1"/>` : "").join("")).join("")}</svg>`;
  boite.tabIndex = -1; boite.innerHTML = `<canvas width="1280" height="720" role="img" aria-label="${s.image}"></canvas>
    <div class="c-jeu" hidden><div class="c-haut" aria-live="off"><span class="c-division"></span><span class="c-score"></span><span class="c-serie"></span><span class="c-etat">${s.etat}<i><b></b></i></span><button type="button" class="c-bouton" data-c="pause">${s.pause}</button></div>
      <div class="c-legende"><span>${s.original}</span><span>${s.copie}</span></div><p class="c-effet" aria-live="off"><b></b><span></span></p><p class="c-annonce" role="status"><b></b><small></small></p>
      <div class="c-touches">${COULEURS.slice(0, 4).map(([c, , t], i) => `<button type="button" tabindex="-1" aria-label="${s.directions[i]}" style="--c:${c}" data-touche="${i}">${fleche(i)}${t}</button>`).join("")}</div></div>
    <section class="c-page" hidden></section>`;
  const q = (c) => boite.querySelector(c), page = q(".c-page"), jeu = q(".c-jeu"), touches = [...boite.querySelectorAll("[data-touche]")], remplir = (t, v) => t.replace(/\{(\w+)\}/g, (_, k) => v[k]), pluriel = (n, mots) => `${n} ${mots[+(n > 1)]}`;
  const ecrire = (c, t) => { const e = q(c); if (e.textContent !== t) e.textContent = t; }, nomme = () => `${s.modes[mode].nom}, ${s.niveaux[niveau].nom.toLowerCase()}`;
  let partie = null, enPause = false, tour = 0, avant = 0, horloge = 0, finAnnonce = 0, prioritaire = 0, secousse = 0, morceau = null, suite = null, sourd = 0;
  x = q("canvas").getContext("2d"); calme = immobile; p = null;
  const tirerPseudo = () => { const ancien = pseudo; do pseudo = s.pseudos[hasard(s.pseudos.length)] + " " + (10 + hasard(89)); while (pseudo === ancien); };
  if (!pseudo) tirerPseudo();

  /* ---------- déroulement ---------- */
  function annoncer(t, duree = 1.4, c = "#fff", aide = "") {
    if (!aide && horloge < prioritaire) return; // une consigne ne doit pas être effacée par « Mutation ! »
    ecrire(".c-annonce b", t); ecrire(".c-annonce small", aide); q(".c-annonce").style.color = c; finAnnonce = horloge + duree; prioritaire = aide ? finAnnonce : 0;
  }
  const preparer = (n, debut) => { const e = demiTemps(n, niveau); return { debut, e, sortie: musique(debut, e, n) }; }, silence = () => { morceau?.sortie.disconnect(); suite?.sortie.disconnect(); morceau = suite = null; };
  const quand = {
    division(n) {
      if (partie.rythme && audio) { morceau = suite || preparer(n, audio.currentTime + .15); suite = null; sourd = 0; }
      if (n === 1) annoncer(s.echauffement, 3, "#fff", s.modes[mode].depart); else if (n === REGLES.divisions + 1) annoncer(s.sansFin, 2.4, "#f0c468", s.sansFinAide); else annoncer(`${s.division} ${n}`);
    },
    juste(c) { son(NOTES[c], .16); if (partie.serie % 10 === 0) { son(NOTES[c] * 2, .25, .1, .06); annoncer(remplir(s.serieDe, { n: partie.serie }), .9, "#f0c468"); } },
    essai() { son(160, .12, .1); annoncer(s.essai, .9); },
    mutation() { secousse = calme() ? 0 : .25; for (const f of [110, 104]) son(f, .22, .07, 0, "square"); annoncer(s.mutation, .8, "#ff8a8a"); },
    effet(nom) { annoncer(s.effets[nom].nom, 2, TEINTES[nom], s.effets[nom].aide); },
    copiee(n) {
      if (!partie.rythme) [523, 659, 784].forEach((f, i) => son(f, .22, .12, i * .1));
      else if (audio && (partie.division < REGLES.divisions || partie.sansFin)) suite = preparer(partie.division + 1, (morceau?.debut ?? audio.currentTime) + 64 * partie.e);
      prioritaire = 0; annoncer(remplir(s.deux, { avant: pluriel(n / 2, s.cellules), apres: pluriel(n, s.cellules) }), 1.8);
    },
    detruite() { silence(); prioritaire = 0; annoncer(s.detruite, 2.4, "#ff8a8a"); [330, 262, 196, 131].forEach((f, i) => son(f, .3, .12, i * .18)); },
    fin: (reussi) => bilan(reussi),
  };
  function entrer() { ouvrirSon(); silence(); enPause = false; secousse = finAnnonce = prioritaire = 0; page.hidden = true; jeu.hidden = false; boite.focus({ preventScroll: true }); }
  function commencer() { entrer(); partie = p = creerPartie(mode, niveau, (quoi, detail) => quand[quoi](detail)); p.commencer(); }
  function continuer() { entrer(); p.continuer(); } // après un sans-faute : même partie, même score
  function avancer(dt) {
    let ecart = 0; if (partie.rythme && morceau && audio) { // c'est la musique qui donne l'heure ; si elle ne démarre pas, l'horloge de l'ordinateur continue seule
      if (audio.state === "running") { sourd = 0; ecart = audio.currentTime - (audio.outputLatency || audio.baseLatency || 0) - morceau.debut - partie.t - dt; if (Math.abs(ecart) < .1) ecart *= .1; }
      else if ((sourd += dt) > 1) { silence(); }
    }
    secousse = Math.max(0, secousse - dt); partie.avancer(dt, ecart);
  }
  function dessiner(t) {
    x.setTransform(4, 0, 0, 4, 0, 0); if (secousse) x.translate(pas(Math.sin(t * 70) * 1.2), 0); decor(t); if (!p || jeu.hidden) return;
    let actif = ""; if (p.phase === "copie") { actif = ambiance(t); ruban(); colonie(272, 152, 80, 46, 1, t); } else grandes(t);
    q(".c-legende").hidden = !(p.phase === "copie" && p.division === 1); const e = q(".c-effet"); e.hidden = !actif; if (actif) { ecrire(".c-effet b", s.effets[actif].nom); ecrire(".c-effet span", s.effets[actif].aide); e.style.color = TEINTES[actif]; }
    ecrire(".c-division", remplir(p.sansFin ? s.divisionSansFin : s.divisionSur, { n: p.division, total: REGLES.divisions })); ecrire(".c-score", pluriel(p.score, s.points)); ecrire(".c-serie", p.serie > 2 ? `${s.serie} ${p.serie}${p.multiple() > 1 ? ` ×${p.multiple()}` : ""}` : "");
    const j = q(".c-etat b"); j.style.width = Math.max(0, p.etat) + "%"; j.style.background = p.etat > 50 ? "#7cc454" : p.etat > 25 ? "#f0c468" : "#ff5d5d"; if (horloge > finAnnonce) { ecrire(".c-annonce b", ""); ecrire(".c-annonce small", ""); }
  }
  function boucle(ms) {
    tour = requestAnimationFrame(boucle); const dt = Math.min(.05, (ms - avant) / 1000); avant = ms; if (maitre) maitre.gain.value = muet() ? 0 : 1;
    if (enPause) return; if (!jeu.hidden) { horloge += dt; avancer(dt); } dessiner(ms / 1000);
  }

  /* ---------- les panneaux : menu, pause, bilan ---------- */
  const bouton = (quoi, t, cls = "") => `<button type="button" class="c-bouton ${cls}" data-c="${quoi}">${t}</button>`, retour = (t) => `<button type="button" class="c-bouton" data-vers="${s.precedent}">${t}</button>`;
  function panneau(html, cls = "") { jeu.hidden = true; page.className = "c-page " + cls; page.innerHTML = html; page.hidden = false; page.querySelector(".fort").focus({ preventScroll: true }); }
  function tableau() { // les pseudos sont écrits comme du texte, jamais comme du code
    const l = RECORDS.lire(mode + "-" + niveau); q(".c-records").innerHTML = `<h2>${s.records}<span>${nomme()}</span></h2>${l.length ? "<ol>" + l.map((r) => `<li${r.nom === pseudo ? ' class="moi"' : ""}><span></span><b>${r.score}</b>${r.division > REGLES.divisions ? `<small>${s.division.toLowerCase()} ${+r.division}</small>` : ""}</li>`).join("") + "</ol>" : `<p>${s.aucun}</p>`}<p class="c-pseudo">${s.pseudo} <b></b><button type="button" data-c="pseudo">${s.changer}</button></p>`;
    boite.querySelectorAll(".c-records li span").forEach((e, i) => { e.textContent = l[i].nom; }); q(".c-pseudo b").textContent = pseudo;
  }
  function choisir() { // le mode et le niveau choisis, leur aide et leurs records
    if (!q("[data-mode]")) return; boite.querySelectorAll("[data-mode],[data-niveau]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.mode === mode || b.dataset.niveau === niveau));
    ecrire(".c-aide", s.niveaux[niveau].aide); conseil(); tableau();
  }
  function conseil() { if (q(".c-sourdine")) ecrire(".c-sourdine", mode === "rythme" && muet() ? s.sansSon : s.clavier); }
  function menu() {
    silence(); partie = p = null; enPause = false;
    panneau(`<div><h1>${s.titre}</h1><p>${s.regle}</p><div class="c-rang">${MODES.map((m) => `<button type="button" class="c-choix" data-mode="${m}"><b>${s.modes[m].nom}</b>${s.modes[m].aide}</button>`).join("")}</div>
      <div class="c-rang">${NIVEAUX.map((n) => `<button type="button" class="c-bouton" data-niveau="${n}">${s.niveaux[n].nom}</button>`).join("")}</div><p class="c-aide"></p><p class="c-petit c-sourdine"></p><div class="c-rang">${bouton("commencer", s.lancer, "fort")}${retour(s.retour)}</div></div><aside class="c-records"></aside>`, "double"); choisir();
  }
  function pause() {
    if (!partie || enPause || jeu.hidden) return; enPause = true; audio?.suspend().catch(() => {}); // la musique reprendra au même endroit
    panneau(`<h1>${s.pause}</h1>${bouton("reprendre", s.reprendre, "fort")}<div class="c-rang">${bouton("menu", s.changerMode)}${retour(s.quitter)}</div>`);
  }
  function reprendre() { audio?.resume().catch(() => {}); enPause = false; page.hidden = true; jeu.hidden = false; boite.focus({ preventScroll: true }); }
  function bilan(reussi) {
    silence(); const n = p.erreurs.length, total = p.cellules.length, touchees = p.cellules.filter(Boolean).length, cle = mode + "-" + niveau, ancien = RECORDS.lire(cle)[0]?.score || 0; RECORDS.ajouter(cle, pseudo, p.score, p.sansFin ? p.division : undefined);
    const suite = reussi && !n; // un sans-faute ouvre le mode sans fin
    const lecon = !reussi ? s.lecons.perdue : n ? remplir(s.lecons.mutations, { division: p.erreurs[0].division, touchees: pluriel(touchees, s.cellules), total, heritent: s.heritent[+(touchees > 1)] }) : remplir(s.lecons.parfaite, { total });
    panneau(`<div><h1>${p.sansFin ? remplir(s.atteinte, { n: p.division }) : reussi ? s.terminee : s.perdue}</h1><p class="c-grand">${pluriel(p.score, s.points)}${ancien && p.score > ancien ? ` – ${s.nouveau}` : ""}</p><p>${remplir(s.compte, { quoi: nomme(), bandes: pluriel(p.faites, s.bandes), mutations: pluriel(n, s.mutations), serie: p.mieux })}</p>
      <p class="c-grand">${n ? remplir(s.toi, { n: Math.round(p.faites / n) }) : remplir(s.toiParfait, { n: p.faites })}<br>${s.taCellule}</p><p>${lecon}</p><p class="c-petit">${s.hasard}</p>${suite ? `<p><b>${s.invitation}</b></p>` : ""}
      <div class="c-rang">${suite ? bouton("continuer", s.continuer, "fort") : ""}${bouton("commencer", s.rejouer, suite ? "" : "fort")}${bouton("menu", s.changerMode)}${retour(s.retour)}</div></div><aside class="c-records"></aside>`, "double c-bilan"); tableau();
  }

  /* ---------- commandes ---------- */
  const enfoncer = (i) => { touches[i].classList.add("bas"); setTimeout(() => touches[i].classList.remove("bas"), 110); if (partie && !enPause) partie.jouer(i); };
  const cliquer = (e) => {
    const b = e.target.closest("button"); if (!b) return; const quoi = b.dataset.c;
    if (b.dataset.mode) { mode = b.dataset.mode; choisir(); } if (b.dataset.niveau) { niveau = b.dataset.niveau; choisir(); }
    if (quoi === "pseudo") { const ancien = pseudo; tirerPseudo(); if (p) RECORDS.renommer(ancien, pseudo); tableau(); q("[data-c=pseudo]").focus(); } else ({ commencer, continuer, menu, pause, reprendre })[quoi]?.();
  };
  const toucher = (e) => { const b = e.target.closest("[data-touche]"); if (b) { e.preventDefault(); enfoncer(+b.dataset.touche); } };
  const clavier = (e) => {
    if (e.repeat || e.metaKey || e.ctrlKey || e.altKey || document.querySelector("dialog[open]")) return;
    if (e.code === "Escape") enPause ? reprendre() : pause(); else if (e.code in TOUCHES && !jeu.hidden) { e.preventDefault(); enfoncer(TOUCHES[e.code]); }
  };
  const absent = () => { if (document.hidden) pause(); };
  boite.addEventListener("click", cliquer); boite.addEventListener("pointerdown", toucher); document.addEventListener("keydown", clavier); document.addEventListener("click", conseil); document.addEventListener("visibilitychange", absent); addEventListener("blur", pause); // « click » : le bouton « Son » peut changer l'aide du menu
  menu(); tour = requestAnimationFrame(boucle);
  return enCours = { pause, get partie() { return partie; },
    arreter() { enCours = null; cancelAnimationFrame(tour); silence(); audio?.suspend().catch(() => {}); p = null; document.removeEventListener("keydown", clavier); document.removeEventListener("click", conseil); document.removeEventListener("visibilitychange", absent); removeEventListener("blur", pause); } };
}
return { ouvrir, creerPartie, demiTemps, REGLES, EFFETS, MODES, NIVEAUX, get enCours() { return enCours; } }; // le reste sert aux essais
})();
