/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/apocalypse/ */
"use strict";
/* Bonus de fin : une course infinie en pixel art. Tout est dessiné ici, sans aucune image.
   Les textes sont dans contenu.js (page « course »). Les records restent dans le navigateur (clé « apocalypse-course ») : rien n'est envoyé.
   Le jeu se compte en 320 × 180 gros pixels, dessinés 4 fois plus grands : les images avancent par quart de gros pixel, sinon le défilement saccade. */
const COURSE = {
  sol: 150, joueur: 54,            // hauteur du sol, place du scientifique
  gravite: 950, saut: 322,         // relâcher tôt = petit saut
  depart: 138, rapide: 265, maximum: 345, // vitesse, en pixels par seconde
  montee: 1.35, montee2: .45,      // vitesse gagnée à chaque seconde, avant puis après « rapide »
  metre: 12,                       // pixels par mètre
  sang: 10, rare: 50,              // points d'une fiole
  /* montée progressive. Pour chaque nouveauté : à partir de quel mètre, fréquence au début, fréquence 1 500 m plus loin. « duo » : deux obstacles à la suite */
  etapes: { plonge: [150, .1, .2], trou: [350, .07, .13], cable: [600, .07, .12], coureur: [1000, .07, .12], duo: [1500, .08, .16] },
  haut: 62,                        // hauteur à laquelle passe le zombie qui plonge
  trou: .42,                       // largeur d'une crevasse, en secondes de course : un petit saut ne suffit pas
  cable: 48,                       // au-dessus de cette hauteur de saut, on touche le câble : un grand saut monte à 54
};
const PSEUDOS = ["Rat de labo", "Microbe", "Globule", "Virus", "Bactérie", "Cobaye", "Survivant", "Éprouvette", "Microscope", "Antiseptique", "Morsure", "Scientifique"];

/* ---------- dessins ---------- */
const DESSIN = (() => {
  const toile = (l, h) => { const c = document.createElement("canvas"); c.width = l; c.height = h; const x = c.getContext("2d", { willReadFrequently: true }); return [c, x]; };
  /* copie propre, sans les bandes vides du haut et du bas : l'affichage est plus rapide */
  const copie = (c, haut = 0, h = c.height) => { const n = document.createElement("canvas"); n.width = c.width; n.height = h; n.getContext("2d").drawImage(c, 0, -haut); return n; };
  const bloc = (x, c, a, b, l, h) => { x.fillStyle = c; x.fillRect(Math.round(a), Math.round(b), l, h); };
  /* trait épais, posé pixel par pixel : un bras, une jambe */
  const trait = (x, c, x1, y1, x2, y2, e) => { const n = Math.ceil(Math.max(Math.abs(x2 - x1), Math.abs(y2 - y1), 1)); for (let i = 0; i <= n; i++) bloc(x, c, x1 + (x2 - x1) * i / n - e / 2, y1 + (y2 - y1) * i / n - e / 2, e, e); };
  const grille = (x, lignes, couleurs, a, b) => lignes.forEach((l, j) => [...l].forEach((p, i) => { if (couleurs[p]) bloc(x, couleurs[p], a + i, b + j, 1, 1); }));
  /* contour sombre, et liseré de lumière sur le bord tourné vers « cote » */
  function finir(c, x, lumiere, cote) {
    const l = c.width, h = c.height, d = x.getImageData(0, 0, l, h), s = new Uint8Array(l * h), p = d.data;
    for (let i = 0; i < l * h; i++) s[i] = p[i * 4 + 3] > 0;
    const plein = (a, b) => a >= 0 && a < l && b >= 0 && b < h && s[b * l + a];
    for (let b = 0; b < h; b++) for (let a = 0; a < l; a++) {
      const i = (b * l + a) * 4;
      if (plein(a, b)) { if (lumiere && !plein(a + cote, b) && p[i] + p[i + 1] + p[i + 2] > 210) for (let k = 0; k < 3; k++) p[i + k] = p[i + k] * .45 + lumiere[k] * .55; }
      else if (plein(a - 1, b) || plein(a + 1, b) || plein(a, b - 1) || plein(a, b + 1)) { p[i] = 9; p[i + 1] = 12; p[i + 2] = 17; p[i + 3] = 255; }
    }
    x.putImageData(d, 0, 0); return copie(c);
  }

  const TETE = [
    "...ccccc.....", "..cccccccc...", ".ccccccckkk..", "Ccccccckkkkk.", "Cccccckkvvkvv", "Cccccckkvvkvv", "CCccccckkkkkk",
    "CCcccccgggkgg", "CCCccccgegkge", ".CCccccgggkgg", ".CCCccckkkkk.", "..CCCCccc...."];
  const SAIN = { c: "#e4dec9", C: "#aca58d", k: "#1c1f25", v: "#7df3e6", g: "#83877a", e: "#565b51", botte: "#30343b", gant: "#3c424b" };
  const MORDU = { ...SAIN, c: "#a7ba86", C: "#74875b", v: "#ff5a4a" };
  /* scientifique de profil. pose : 0 à 7 = course, "saut", "chute", "debout" */
  function scientifique(pose, t) {
    const [c, x] = toile(36, 42), course = typeof pose === "number", p = course ? pose / 8 * Math.PI * 2 : 0;
    const by = course ? Math.round(Math.abs(Math.cos(p)) * 1.6) : 0, hx = 15, hy = 26 - by;
    const jambe = (phase, teinte, botte) => {
      let a = Math.sin(phase) * .95, b = .25 + 1.25 * Math.max(0, Math.cos(phase));
      if (pose === "saut") [a, b] = teinte === t.c ? [1.15, 1.7] : [.1, 1.25];
      if (pose === "chute") [a, b] = teinte === t.c ? [.75, .55] : [-.35, .5];
      if (pose === "debout") [a, b] = teinte === t.c ? [.18, .1] : [-.2, .05];
      const gx = hx + Math.sin(a) * 6, gy = hy + Math.cos(a) * 6, px = gx + Math.sin(a - b) * 6, py = gy + Math.cos(a - b) * 6;
      trait(x, teinte, hx, hy, gx, gy, 5); trait(x, teinte, gx, gy, px, py, 4);
      bloc(x, botte, px - 2, Math.min(py, 36), 6, 3);
    };
    const bras = (phase, teinte, gant) => {
      let a = Math.sin(phase) * .95, b = 1.25;
      if (pose === "saut") [a, b] = [teinte === t.c ? .9 : -.9, 1.1];
      if (pose === "chute") [a, b] = [teinte === t.c ? 1.5 : -1.3, .5];
      if (pose === "debout") [a, b] = [.05, .35];
      const sx = hx + 1, sy = hy - 10, cx = sx + Math.sin(a) * 5, cy = sy + Math.cos(a) * 5, mx = cx + Math.sin(a + b) * 5, my = cy + Math.cos(a + b) * 5;
      trait(x, teinte, sx, sy, cx, cy, 4); trait(x, teinte, cx, cy, mx, my, 3); bloc(x, gant, mx - 1, my - 1, 3, 3);
    };
    bras(p, t.C, "#262a31"); jambe(p + Math.PI, t.C, "#22252b");
    for (let i = 0; i < 13; i++) { const d = course || pose === "saut" ? Math.round((12 - i) / 6) : 0; bloc(x, t.c, hx - 5 + d, hy - 11 + i, 10, 1); bloc(x, t.C, hx - 5 + d, hy - 11 + i, 3, 1); }
    jambe(p, t.c, t.botte);
    bloc(x, t.C, hx - 4, hy - 1, 9, 1);                                   // pli de la taille
    grille(x, ["yyy", "yky", "yyy"], { y: "#f3c433", k: "#1c1f25" }, hx + 2, hy - 8);
    bloc(x, "#7c2a26", hx + 1, hy - 3, 2, 1); bloc(x, "#7c2a26", hx + 3, hy - 2, 1, 1);
    grille(x, TETE, t, hx - 5 + (course ? 2 : 1), hy - 22);
    bras(p + Math.PI, t.c, t.gant);
    return finir(c, x, t === SAIN ? [125, 243, 230] : [255, 120, 90], 1);
  }

  const CRANE = ["..sssss..", ".sssssss.", "sssssssSS", "sSSsssssS", "wwSssshSS", "wkSsssSSS", "sssssSSSS", "mmmmssSS.", "tmrmmsSS.", ".mrmSSS..", ".ssSSS..."];
  const TENUES = [["#7b3f39", "#552a28", "#39424f"], ["#4f6072", "#364453", "#4a4136"], ["#8a7748", "#5f5231", "#2f3845"]];
  const PEAU = { s: "#93a878", S: "#65785a", h: "#4b3a34", w: "#ffe28a", k: "#201a1a", m: "#2a1214", r: "#a3262a", t: "#d8d2b4" };
  /* zombie debout, tourné vers la gauche */
  function zombie(i, tenue) {
    const [c, x] = toile(34, 42), p = i / 6 * Math.PI * 2, [haut, ombre, bas] = TENUES[tenue], b = Math.round(Math.abs(Math.sin(p)));
    const jambe = (ph, coul, traine) => { const a = Math.sin(ph) * .42, kx = 19 - Math.sin(a) * 6, ky = 26 + 6, fx = kx - Math.sin(a - (traine ? .5 : .1)) * 6; trait(x, coul, 19, 26, kx, ky, 5); trait(x, coul, kx, ky, fx, 36, 4); bloc(x, traine ? PEAU.S : "#25211f", fx - 4, 36, 6, 3); };
    const bras = (dy, coul, main) => { trait(x, coul, 16, 16 + b, 11, 16 + dy + b, 4); trait(x, main, 11, 16 + dy + b, 5, 14 + dy + b, 3); bloc(x, main, 2, 13 + dy + b, 3, 2); bloc(x, main, 2, 15 + dy + b, 1, 2); bloc(x, main, 4, 15 + dy + b, 1, 2); };
    bras(Math.round(Math.sin(p) * 1.5) - 1, ombre, PEAU.S); jambe(p + Math.PI, ombre === "#552a28" ? "#29303a" : "#2b2a2c", true);
    for (let j = 0; j < 14; j++) { const d = Math.round((13 - j) / 4); bloc(x, haut, 14 - d + 1, 14 + j + b, 10, 1); bloc(x, ombre, 21 - d + 1, 14 + j + b, 3, 1); }
    bloc(x, PEAU.s, 15, 25 + b, 2, 2); bloc(x, PEAU.S, 19, 24 + b, 2, 3); bloc(x, PEAU.r, 14, 17 + b, 3, 2); bloc(x, PEAU.r, 15, 19 + b, 1, 3); bloc(x, ombre, 17, 22 + b, 3, 1);
    jambe(p, bas, false);
    grille(x, CRANE, PEAU, 8, 4 + b);
    bras(Math.round(Math.cos(p) * 1.5) + 2, haut, PEAU.s);
    return finir(c, x, [255, 176, 96], -1);
  }
  /* zombie qui rampe */
  function rampant(i, tenue) {
    const [c, x] = toile(42, 22), p = i / 6 * Math.PI * 2, [haut, ombre, bas] = [...TENUES, ROUGE][tenue], b = Math.round(Math.max(0, Math.sin(p)));
    trait(x, ombre, 15, 14, 9 - Math.cos(p) * 4, 18, 3); bloc(x, PEAU.S, 6 - Math.cos(p) * 4, 17, 4, 3);
    trait(x, bas, 25, 15, 34, 17, 5); trait(x, "#29303a", 26, 17, 38, 18, 3); bloc(x, PEAU.S, 37, 16, 3, 3);
    for (let j = 0; j < 13; j++) { bloc(x, haut, 14 + j, 9 + Math.round(j / 4) - b, 1, 8); bloc(x, ombre, 14 + j, 14 + Math.round(j / 4) - b, 1, 3); }
    bloc(x, PEAU.r, 21, 11 - b, 4, 2); bloc(x, PEAU.t, 22, 10 - b, 1, 3); bloc(x, PEAU.t, 24, 11 - b, 1, 3);
    grille(x, CRANE, PEAU, 6, 3 - b);
    trait(x, haut, 16, 14 - b, 12 + Math.cos(p) * 3, 17, 3); trait(x, PEAU.s, 12 + Math.cos(p) * 3, 17, 6 + Math.cos(p) * 4, 18, 3);
    return finir(c, x, [255, 176, 96], -1);
  }
  /* zombie qui plonge : il guette accroupi, puis saute par-dessus le scientifique, bras en avant */
  const ROUGE = ["#cf3f36", "#8d2420", "#39424f"];
  function guetteur(i) {
    const [c, x] = toile(36, 42), [haut, ombre, bas] = ROUGE, b = [0, 0, 1, 1, 1, 0][i];
    trait(x, "#29303a", 24, 29 + b, 29, 32, 4); trait(x, "#29303a", 29, 32, 26, 37, 4); bloc(x, PEAU.S, 22, 36, 7, 3);
    trait(x, ombre, 15, 22 + b, 20, 29 + b, 3); trait(x, PEAU.S, 20, 29 + b, 24, 27 + b, 3);
    for (let k = 0; k < 13; k++) { bloc(x, haut, 12 + k, 18 + Math.round(k * .55) + b, 1, 9); bloc(x, ombre, 12 + k, 24 + Math.round(k * .55) + b, 1, 3); }
    bloc(x, PEAU.s, 18, 21 + b, 3, 2); bloc(x, PEAU.t, 19, 20 + b, 1, 3);
    trait(x, bas, 23, 29 + b, 16, 31, 5); trait(x, bas, 16, 31, 18, 36, 4); bloc(x, "#25211f", 12, 36, 7, 3);
    grille(x, CRANE, PEAU, 4, 11 + b);
    trait(x, haut, 15, 24 + b, 12, 30 + b, 3); trait(x, PEAU.s, 12, 30 + b, 7, 34, 3); bloc(x, PEAU.s, 4, 35, 4, 2);
    return finir(c, x, [255, 176, 96], -1);
  }
  function plongeur(angle) { // angle négatif : il monte ; positif : il retombe
    const [c, x] = toile(56, 44), [haut, ombre, bas] = ROUGE, P = (n, e = 0) => [27 - Math.cos(angle) * n + Math.sin(angle) * e, 22 + Math.sin(angle) * n + Math.cos(angle) * e];
    const membre = (k, n1, e1, n2, e2, l) => trait(x, k, ...P(n1, e1), ...P(n2, e2), l);
    membre("#29303a", -7, 1, -15, 5, 4); membre("#29303a", -15, 5, -21, 3, 3); membre(PEAU.S, -21, 3, -23, 2, 3);
    membre(ombre, 7, 2, 13, 5, 3); membre(PEAU.S, 13, 5, 21, 5, 3);
    membre(haut, 7, 0, -7, 0, 9); membre(ombre, 5, 3, -7, 3, 3); membre(PEAU.s, -1, -2, -3, -2, 2); membre(PEAU.r, 3, -1, 1, -1, 2);
    membre(bas, -7, 0, -15, -1, 5); membre(bas, -15, -1, -21, -3, 4); membre("#25211f", -21, -3, -23, -4, 4);
    const [a, b] = P(12, -3); grille(x, CRANE, PEAU, Math.round(a) - 4, Math.round(b) - 6);
    membre(haut, 6, 2, 12, 4, 4); membre(PEAU.s, 12, 4, 22, 2, 3); membre(PEAU.s, 22, 1, 25, 0, 2); membre(PEAU.s, 22, 4, 24, 5, 1);
    return finir(c, x, [255, 176, 96], -1);
  }
  /* zombie coureur, en survêtement bleu : penché en avant, grandes foulées */
  function coureur(i) {
    const [c, x] = toile(46, 42), p = i / 8 * Math.PI * 2, by = Math.round(Math.abs(Math.cos(p)) * 2), hx = 25, hy = 26 - by, H = "#2f78e0", O = "#1c4a96", W = "#e8ecf2";
    const jambe = (ph, k, pied) => { const a = Math.sin(ph) * 1.1, b = .3 + 1.35 * Math.max(0, Math.cos(ph)), gx = hx - Math.sin(a) * 6.5, gy = hy + Math.cos(a) * 6.5, px = gx - Math.sin(a - b) * 6.5, py = gy + Math.cos(a - b) * 6.5; trait(x, k, hx, hy, gx, gy, 5); trait(x, k, gx, gy, px, py, 4); if (k === H) trait(x, W, hx, hy, gx, gy, 1); bloc(x, pied, px - 4, Math.min(py, 36), 6, 3); };
    const bras = (ph, k, main) => { const sx = 18, sy = 17 - by, cx = sx - 5, cy = sy + 1 + Math.sin(ph) * 4, mx = cx - 6, my = cy - 2 + Math.sin(ph) * 3; trait(x, k, sx, sy, cx, cy, 4); trait(x, main, cx, cy, mx, my, 3); bloc(x, main, mx - 3, my - 2, 3, 1); bloc(x, main, mx - 3, my + 1, 3, 1); };
    bras(p + Math.PI, O, PEAU.S); jambe(p + Math.PI, O, PEAU.S);
    for (let k = 0; k < 14; k++) { const d = Math.round((13 - k) * .6); bloc(x, H, 20 - d, 13 + k - by, 10, 1); bloc(x, O, 27 - d, 13 + k - by, 3, 1); bloc(x, W, 25 - d, 13 + k - by, 1, 1); }
    bloc(x, PEAU.s, 20, 22 - by, 3, 2); bloc(x, PEAU.r, 15, 16 - by, 3, 2); bloc(x, PEAU.r, 16, 18 - by, 1, 3);
    jambe(p, H, "#d8dbe0"); grille(x, CRANE, PEAU, 7, 3 - by + 1); bras(p, H, PEAU.s);
    return finir(c, x, [255, 176, 96], -1);
  }
  /* crevasse : les deux bords de la route effondrée, avec les couches de terre dessous ; le vide est peint entre les deux */
  const PROFIL = [0, 1, 1, 3, 2, 2, 4, 5, 4, 4, 6, 7, 6, 6, 5, 7, 8, 8, 7, 9, 9, 8, 10, 10, 9, 11, 11, 10, 12, 12];
  const bords = (m) => [-1, 1].map((cote) => {
    const [c, x] = toile(20, 32), r = hasard(cote > 0 ? 31 : 57), P = (a, b, l, k) => bloc(x, k, cote < 0 ? a : 20 - a - l, b, l, 1); // a : distance au bord de la route
    for (let b = 0; b < 30; b++) { const d = PROFIL[b], n = b < 2 ? "#a3a08c" : b < 6 ? "#5d6063" : b < 8 ? "#2c2f33" : b < 15 ? "#8a5a36" : b < 22 ? "#643f29" : "#3f291e";
      P(0, b, 3 + d, b < 2 ? n : m.route); P(3, b, Math.max(1, d - 1), n); P(2 + d, b, 4, n); P(5 + d, b, 2, b < 6 ? "#2c2f33" : b < 15 ? "#5b3924" : b < 22 ? "#3d2619" : "#1f1510"); if (b > 8 && r() > .6) P(3 + d, b, 2, b < 15 ? "#b07a4c" : "#7d553b"); }
    P(7, 9, 8, "#7d8587"); P(7, 10, 8, "#3a3f44"); P(13, 9, 2, "#aeb6b8"); // tuyau cassé
    return copie(c, 0, 30);
  });
  /* poteau électrique penché, câble arraché qui pend : son bout est en (16, 68) */
  function poteau() {
    const [c, x] = toile(66, 150), B = "#5b4534", O = "#3a2b21", K = "#8d949b";
    trait(x, O, 50, 6, 44, 150, 5); trait(x, B, 49, 6, 43, 150, 3); for (let b = 20; b < 146; b += 9) bloc(x, O, 48 - b / 25, b, 2, 3);
    trait(x, O, 16, 14, 62, 22, 4); trait(x, B, 16, 13, 62, 21, 2); trait(x, "#4d5256", 47, 34, 32, 17, 1);
    for (const [a, b] of [[17, 9], [30, 11], [58, 16]]) { bloc(x, "#b9c4c4", a, b, 3, 2); bloc(x, "#7f8f90", a, b + 2, 3, 2); }
    bloc(x, "#4d5256", 51, 30, 9, 13); bloc(x, "#7d8587", 51, 30, 9, 2); bloc(x, "#7d8587", 51, 30, 2, 13); bloc(x, "#ffd23c", 55, 35, 3, 4);
    let p = [18, 14]; for (const q of [[13, 24], [12, 34], [16, 44], [18, 52], [16, 62]]) { trait(x, K, ...p, ...q, 2); p = q; }
    trait(x, "#d98a4a", 16, 62, 13, 67, 1); trait(x, "#d98a4a", 16, 62, 16, 68, 1); trait(x, "#d98a4a", 17, 62, 19, 67, 1);
    return finir(c, x);
  }
  const ETINCELLES = [["....w....", "..y.w.y..", "...www...", "w.wwwww.w", "...www...", "..y.w.y..", "....y...."], ["..w...y..", "...w.w...", ".y.www.w.", "..wwwww..", "y..www.y.", "..w..w...", ".w....y.."], [".y..w....", "...ww..y.", "..wwwww..", ".w.www.w.", "..w.ww...", ".y...w.w.", "...y....."]]
    .map((g) => { const [c, x] = toile(9, 7); grille(x, g, { w: "#eafffb", y: "#7df3e6" }, 0, 0); return copie(c); });
  function fiole(rare) {
    const [c, x] = toile(11, 15), l = rare ? "#43e0d0" : "#c62f33", o = rare ? "#1c8f8a" : "#7d1a20";
    bloc(x, "#c9a26b", 3, 1, 5, 2); bloc(x, "#8d6c40", 6, 1, 2, 2); bloc(x, "#dfeef0", 2, 3, 7, 1); bloc(x, "#8fa9b3", 3, 4, 5, 2); bloc(x, l, 3, 6, 5, 7); bloc(x, o, 6, 6, 2, 7); bloc(x, "#ffffff", 3, 5, 1, 6);
    if (rare) { bloc(x, "#eafffb", 5, 8, 2, 2); bloc(x, "#eafffb", 5, 11, 1, 1); }
    return finir(c, x);
  }

  /* ---------- décor : trois ambiances, trois plans qui défilent à des vitesses différentes ---------- */
  const AMBIANCES = [ // ciel (haut → horizon), ville, plan moyen, plan proche, route, trait de route, astre
    { ciel: ["#18222f", "#1d2a39", "#253545", "#2f4152", "#3b4f60"], ville: "#1f2b38", moyen: "#17202a", pres: "#10171f", route: "#262b31", bord: "#363c42", trait: "#6b6a55", astre: "#c9d6db" },
    { ciel: ["#2b2438", "#4a3145", "#74424a", "#a45d4b", "#cf8250"], ville: "#3e2c3b", moyen: "#2a1f2b", pres: "#1b151e", route: "#332c30", bord: "#4a3d3c", trait: "#93805a", astre: "#ffd08a" },
    { ciel: ["#12201f", "#183029", "#224334", "#305a41", "#437350"], ville: "#1b3029", moyen: "#14241f", pres: "#0d1815", route: "#232a27", bord: "#343d37", trait: "#66705a", astre: "#d5e6b8" },
  ];
  const LARGE = 640;
  const hasard = (g) => () => (g = (g * 16807) % 2147483647) / 2147483647; // toujours le même décor
  function decor(m) {
    const r = hasard(77), [fond, f] = toile(320, 180), [ville, v] = toile(LARGE, 180), [moyen, y] = toile(LARGE, 180), [pres, q] = toile(LARGE, 180), [route, o] = toile(LARGE, 32);
    m.ciel.forEach((c, i) => { bloc(f, c, 0, i * 28, 320, 180); if (i) for (let a = 0; a < 320; a += 2) { bloc(f, c, a, i * 28 - 1, 1, 1); if (a % 4) bloc(f, c, a, i * 28 - 3, 1, 1); } });
    for (let j = -11; j <= 11; j++) { const l = Math.floor(Math.sqrt(121 - j * j)); bloc(f, m.astre, 246 - l, 36 + j, l * 2, 1); }
    f.globalAlpha = .22; for (const [a, b, l] of [[241, 32, 3], [249, 40, 2.5], [250, 30, 1.5], [243, 42, 1.5]]) for (let j = -3; j <= 3; j++) { const k = Math.sqrt(Math.max(0, l * l - j * j)); if (k) bloc(f, "#000", a - k, b + j, Math.round(k * 2), 1); } f.globalAlpha = 1;
    const boucle = (x, dessine, a, l) => { x.save(); dessine(a); if (a + l > LARGE) dessine(a - LARGE); x.restore(); };
    /* la ville morte et ses fumées */
    for (let a = 0; a < LARGE - 20;) { const l = 16 + Math.floor(r() * 24), h = 24 + Math.floor(r() * (r() > .55 ? 62 : 28)), s = 138 - h; bloc(v, m.ville, a, s, l, 180); if (r() > .5) bloc(v, m.ville, a + 4, s - 5, l - 10, 5); if (r() > .6) bloc(v, m.ville, a + l / 2, s - 14, 1, 14);
      if (r() > .6) for (let k = 0; k < 4; k++) bloc(v, m.ville, a + l - 2 - k * 2, s - k - 1, 3, k + 2);
      for (let b = s + 4; b < 126; b += 5) for (let k = a + 3; k < a + l - 3; k += 4) if (r() > .55) bloc(v, r() > .965 ? "#f0a24a" : m.ciel[1], k, b, 2, 2);
      a += l + Math.floor(r() * 7) - 2; }
    /* pylônes et arbres morts */
    bloc(y, m.moyen, 0, 138, LARGE, 60);
    const branche = (x, c, a, b, ang, l, e) => { const a2 = a + Math.sin(ang) * l, b2 = b - Math.cos(ang) * l; trait(x, c, a, b, a2, b2, e); if (l > 4) { branche(x, c, a2, b2, ang - .35 - r() * .4, l * .68, Math.max(1, e - 1)); branche(x, c, a2, b2, ang + .3 + r() * .4, l * .7, Math.max(1, e - 1)); } };
    for (const a of [70, 390]) { for (const s of [-1, 1]) trait(y, m.moyen, a + s * 9, 140, a + s * 2, 62, 1); for (let k = 0; k < 6; k++) { const h1 = 140 - k * 13, w1 = 9 - k * 1.2; trait(y, m.moyen, a - w1, h1, a + w1 - 1, h1 - 13, 1); trait(y, m.moyen, a + w1, h1, a - w1 + 1, h1 - 13, 1); } for (const [h1, w1] of [[66, 17], [76, 21], [87, 17]]) { trait(y, m.moyen, a - w1, h1, a + w1, h1, 1); bloc(y, m.moyen, a - w1, h1, 1, 4); bloc(y, m.moyen, a + w1, h1, 1, 4); } }
    for (let k = 0; k < 320; k++) for (const [d, h1] of [[-17, 70], [17, 70]]) { const t = k / 320, a = (70 + d + k) % LARGE, a2 = (390 + d + k) % LARGE, h2 = h1 + Math.sin(t * Math.PI) * 22; bloc(y, m.moyen, a, h2, 1, 1); bloc(y, m.moyen, a2, h2, 1, 1); }
    for (const a of [20, 140, 175, 262, 330, 470, 540, 600]) branche(y, m.moyen, a, 142, (r() - .5) * .3, 13 + r() * 6, 3);
    /* barrage de quarantaine : grillage, voitures, barrières rouges et blanches, panneaux */
    const grillage = (a, l) => { for (let k = a; k <= a + l; k += 26) bloc(q, m.pres, k, 112, 2, 38); trait(q, m.pres, a, 113, a + l, 113, 1); for (let k = a; k < a + l; k++) { if (k % 6 < 1) for (let j = 0; j < 34; j++) if (k + j < a + l) { bloc(q, m.pres, k + j, 115 + j, 1, 1); bloc(q, m.pres, k + 34 - j, 115 + j, 1, 1); } if (k % 5 === 0) bloc(q, m.pres, k, 109 + k % 2, 2, 2); } };
    grillage(0, 104); grillage(330, 130);
    const forme = (c, pts) => { const h = pts.map((p) => p[1]); for (let b = Math.min(...h); b <= Math.max(...h); b++) { const k = []; pts.forEach(([x1, y1], n) => { const [x2, y2] = pts[(n + 1) % pts.length]; if (y1 === y2) { if (y1 === b) k.push(x1, x2); } else if (b >= Math.min(y1, y2) && b <= Math.max(y1, y2)) k.push(x1 + (x2 - x1) * (b - y1) / (y2 - y1)); }); if (k.length) { const g = Math.round(Math.min(...k)); bloc(q, c, g, b, Math.round(Math.max(...k)) - g + 1, 1); } } };
    const rond = (c, a, b, n) => { for (let k = -n; k <= n; k++) { const l = Math.floor(Math.sqrt((n + .4) ** 2 - k * k)); bloc(q, c, a - l, b + k, l * 2 + 1, 1); } };
    const roue = (a, plat) => { rond("#07090c", a, 144, 7); rond("#14171b", a, 145, 4); if (plat) bloc(q, "#14171b", a - 6, 148, 13, 2); rond("#4d5256", a, 145, 2); bloc(q, "#22262a", a, 145, 1, 1); };
    const taches = (c, l) => l.forEach(([a, b, n, h = 1]) => bloc(q, c, a, b, n, h));
    /* berline abandonnée, capot ouvert, vitre brisée, pneu à plat */
    const berline = (a) => { const P = (l) => l.map(([b, c]) => [a + b, c]), T = (c, l) => taches(c, l.map(([b, ...k]) => [a + b, ...k])), CO = "#4a5d55", CL = "#6b8075", OM = "#33423d", RO = "#8a4e31", VI = "#1b2833";
      trait(q, OM, a + 20, 131, a + 7, 122, 2); trait(q, CL, a + 19, 130, a + 7, 121, 1); trait(q, "#22262a", a + 11, 132, a + 11, 126, 1);
      forme(CO, P([[0, 142], [1, 135], [4, 133], [20, 131], [27, 122], [30, 120], [46, 120], [50, 122], [57, 130], [68, 131], [71, 134], [71, 143], [68, 145], [3, 145]]));
      T(OM, [[1, 140, 71, 5], [22, 131, 1, 13], [38, 121, 2, 23], [55, 131, 1, 10]]); T(CL, [[30, 120, 17], [4, 133, 16], [23, 131, 15], [40, 131, 15], [57, 131, 11]]); T("#15191c", [[4, 134, 15, 2], [6, 136, 10]]);
      forme(VI, P([[24, 129], [29, 122], [37, 122], [37, 129]])); forme(VI, P([[40, 129], [40, 122], [47, 122], [53, 129]]));
      T("#47606e", [[30, 123, 2], [29, 124, 2], [28, 125, 2], [27, 126, 2]]); T("#6f8894", [[40, 129, 3], [41, 128], [45, 129, 2], [50, 129, 3], [51, 128, 1], [46, 122, 2], [41, 122, 1, 2]].map((t) => t.length < 3 ? [...t, 1] : t));
      T(RO, [[25, 137, 6, 2], [27, 139, 3], [43, 134, 4], [44, 135, 7, 2], [47, 137, 3], [60, 136, 5, 2], [62, 138, 2, 3], [33, 121, 5], [64, 132, 4], [3, 141, 4, 2]]); T("#5e3323", [[28, 138, 2], [47, 136, 2], [62, 137, 2]]);
      T("#a9a083", [[35, 134, 2], [52, 134, 2]]); T("#c9bd8c", [[1, 136, 3, 2]]); T("#8d2f2b", [[69, 134, 2, 4]]); T("#7d8587", [[-1, 142, 7, 2], [65, 142, 7, 2]]);
      roue(a + 13, true); roue(a + 58); };
    /* camionnette cabossée, porte arrière ouverte, un appel à l'aide peint sur le côté */
    const camionnette = (a) => { const P = (l) => l.map(([b, c]) => [a + b, c]), T = (c, l) => taches(c, l.map(([b, ...k]) => [a + b, ...k])), CO = "#8b887c", CL = "#aaa798", OM = "#625f57", RO = "#8a4e31";
      T(OM, [[72, 113, 5, 30]]); T("#3f3d39", [[76, 113, 1, 30], [73, 117, 3, 8]]);
      forme(CO, P([[0, 142], [1, 132], [4, 129], [13, 127], [20, 114], [23, 111], [70, 111], [72, 113], [72, 143], [69, 145], [3, 145]]));
      T(OM, [[1, 139, 72, 6], [33, 112, 1, 31], [15, 128, 1, 11]]); T(CL, [[23, 111, 47], [4, 129, 9], [34, 129, 38], [17, 129, 16]]);
      forme("#1b2833", P([[16, 126], [21, 115], [31, 115], [31, 126]])); T("#47606e", [[23, 117, 2], [22, 118, 2], [21, 119, 2], [20, 120, 2], [28, 123, 2], [27, 124, 2]]); T("#9fb3ba", [[26, 116], [26, 117], [25, 118, 3], [24, 119], [26, 119], [28, 119, 2], [23, 120], [26, 120], [27, 121], [27, 122]].map((t) => t.length < 3 ? [...t, 1] : t));
      grille(q, ["rrr.rrr.rrr", "r...r.r.r..", "rrr.r.r.rrr", "..r.r.r...r", "rrr.rrr.rrr", ".r.......r.", ".r........."], { r: "#a3332f" }, a + 46, 117);
      T(RO, [[36, 133, 8, 2], [38, 135, 4, 2], [60, 131, 7, 2], [63, 133, 3, 4], [3, 134, 5, 2], [25, 134, 5], [26, 135, 2, 3], [40, 112, 7], [68, 140, 4, 3]]); T("#5e3323", [[39, 134, 3], [63, 132, 2], [4, 135, 2]]);
      T("#34322e", [[29, 131, 3], [35, 126, 2, 2]]); T("#c9bd8c", [[1, 133, 2, 3]]); T("#8d2f2b", [[70, 134, 2, 4]]); T("#55585a", [[-1, 142, 9, 2], [65, 142, 8, 2]]);
      roue(a + 15); roue(a + 59, true); };
    /* dans l'ombre du décor, pour ne pas gêner la lecture des zombies */
    const ombrer = (a, l, force = .42) => { q.save(); q.globalCompositeOperation = "source-atop"; q.globalAlpha = force; bloc(q, m.pres, a, 100, l, 50); q.restore(); };
    berline(128); ombrer(124, 80); camionnette(499); ombrer(496, 82);
    const barriere = (a) => { bloc(q, m.pres, a + 4, 130, 2, 20); bloc(q, m.pres, a + 34, 130, 2, 20); for (let k = 0; k < 40; k++) for (let j = 0; j < 6; j++) bloc(q, (k + j) % 12 < 6 ? "#7f3633" : "#8f8d84", a + k, 131 + j, 1, 1); };
    barriere(212); barriere(256); barriere(590);
    /* panneau de tôle usé, même symbole que sur l'île des mini-jeux ; penche : de combien de pixels il descend d'un bord à l'autre */
    const panneau = (a, penche, abime) => { const [t, w] = toile(24, 24), T = (c, l) => l.forEach(([b, h, n = 1, k = 1]) => bloc(w, c, b, h, n, k));
      T("#0b0e12", [[1, 0, 22, 23], [0, 1, 24, 21]]); T("#b8942c", [[1, 1, 22, 21]]); T("#dcbc52", [[2, 1, 20], [1, 2, 1, 18]]); T("#7f631f", [[2, 21, 20], [22, 2, 1, 19], [18, 19, 4, 2], [3, 20, 6]]); T("#a07f26", [[16, 2, 6, 3], [2, 15, 2, 4], [19, 13, 3, 5]]);
      T("#8a4e31", abime ? [[2, 2, 5, 2], [2, 4, 3, 2], [3, 6, 1, 4], [17, 19, 5, 2], [20, 16, 2, 3], [19, 3, 2, 2], [20, 5, 1, 4]] : [[18, 2, 4, 2], [20, 4, 2, 3], [21, 7, 1, 3], [2, 18, 4, 3], [2, 16, 2, 2], [3, 3, 2, 2], [3, 5, 1, 3], [12, 20, 4]]); T("#5e3323", abime ? [[2, 2, 2, 2], [20, 19, 2, 2], [20, 4, 1, 2]] : [[20, 2, 2, 2], [2, 19, 2, 2], [3, 4, 1, 2]]);
      T("#4d5256", [[11, 2, 2, 1], [11, 20, 2, 1]]); // boulons
      grille(w, ["...b...b...", "..b.....b..", "..bb...bb..", "...bb.bb...", ".bbbbbbbbb.", "b...b.b...b", "b...bbb...b", "b....b....b", "....b.b....", "..bb...bb.."], { b: "#101218" }, 6, 6);
      T("#14171b", abime ? [[2, 13, 2, 2], [19, 7, 2, 2]] : [[18, 15, 2, 2]]); T("#e6cf7c", abime ? [[2, 12], [4, 13], [18, 7], [19, 6]] : [[17, 15], [18, 14]]); // impacts de balles
      if (abime) for (const [b, h, n] of [[21, 0, 3], [22, 1, 2], [23, 2, 1]]) w.clearRect(b, h, n, 1); // coin arraché
      bloc(q, "#22262a", a + 9, 121, 3, 29); bloc(q, "#4d5256", a + 9, 121, 1, 29); for (let b = 124; b < 146; b += 5) bloc(q, "#0b0e12", a + 10, b, 1, 2); bloc(q, "#8a4e31", a + 9, 138, 2, 4); bloc(q, "#5e3323", a + 10, 141, 2, 3);
      forme("#3f4347", [[a + 5, 149], [a + 7, 146], [a + 13, 146], [a + 15, 149]]); bloc(q, "#5b6064", a + 7, 146, 6, 1);
      for (let k = 0; k < 24; k++) q.drawImage(t, k, 0, 1, 24, a - 2 + k, 101 + Math.round(penche * k / 23), 1, 24); ombrer(a - 3, 27, .26); };
    panneau(302, 0, false); panneau(470, 3, true);
    /* bidon en feu : la flamme est dessinée à part, pour bouger */
    for (const a of [112, 580]) { bloc(q, "#2a1c17", a, 134, 12, 16); bloc(q, "#4a2c1d", a + 1, 134, 4, 16); bloc(q, "#120d0b", a, 139, 12, 1); bloc(q, "#120d0b", a, 145, 12, 1); bloc(q, "#ff9a3c", a + 1, 133, 10, 1); }
    /* route fissurée */
    bloc(o, m.route, 0, 0, LARGE, 32); bloc(o, m.bord, 0, 0, LARGE, 2); bloc(o, "#0c0f13", 0, 2, LARGE, 1);
    for (let k = 0; k < LARGE; k += 64) bloc(o, m.trait, k + 8, 15, 30, 2);
    for (let k = 0; k < 150; k++) bloc(o, r() > .5 ? m.bord : "#171b20", r() * LARGE, 4 + r() * 26, 1 + r() * 4, 1);
    for (let k = 0; k < 12; k++) { let a = r() * LARGE, b = 4; for (let j = 0; j < 14; j++) { bloc(o, "#14181c", a, b, 2, 1); a += r() * 4 - 1.4; b += r() * 2; } }
    return { fond: copie(fond, 0, 150), plans: [[copie(ville, 36, 104), .07, 36], [copie(moyen, 58, 92), .22, 58], [copie(pres, 100, 50), .5, 100]], route: copie(route) }; // image, vitesse, hauteur
  }
  const FLAMMES = [0, 1, 2].map((i) => { const [c, x] = toile(14, 16), g = [["......r.......", ".....rr..r....", "..r.rror.r....", "..rrroorrr....", "..roooyoorr...", ".rrooyyyoor...", ".roooyyyyor...", ".rooyywyyoor..", ".rooyywwyoor..", "..ooyywwyoo..."], [".........r....", "...r....rr....", "...rr.rror....", "..rroorrorr...", "..roooyooor...", ".rroyyyooorr..", ".rooyyyyooor..", ".rooywwyyoor..", ".rooywwyyoor..", "..ooywwyyoo..."], ["....r.........", "....rr....r...", "...rorr..rr...", "..rroorrror...", "..rooyooroor..", ".rrooyyyooor..", ".roooyyyyoor..", ".rooyywyyoor..", ".rooyywwyoor..", "..ooyywwyoo..."]][i]; grille(x, g, { r: "#b8391d", o: "#ee7a22", y: "#ffc44d", w: "#fff3c0" }, 0, 6); return copie(c); });
  const poses = (t) => ({ course: [0, 1, 2, 3, 4, 5, 6, 7].map((i) => scientifique(i, t)), saut: scientifique("saut", t), chute: scientifique("chute", t), debout: scientifique("debout", t) });
  let pret = null;
  return () => pret ||= { sain: poses(SAIN), mordu: poses(MORDU), zombies: TENUES.map((_, t) => [0, 1, 2, 3, 4, 5].map((i) => zombie(i, t))), rampants: [...TENUES, ROUGE].map((_, t) => [0, 1, 2, 3, 4, 5].map((i) => rampant(i, t))), guetteurs: [0, 1, 2, 3, 4, 5].map(guetteur), coureurs: [0, 1, 2, 3, 4, 5, 6, 7].map(coureur), plongeurs: [-.5, -.25, 0, .25, .5].map(plongeur), poteau: poteau(), etincelles: ETINCELLES, bords: AMBIANCES.map(bords), sang: fiole(false), rare: fiole(true), decors: AMBIANCES.map(decor), flammes: FLAMMES, LARGE };
})();

/* ---------- le jeu ---------- */
let pseudo = "";
const tirerPseudo = () => { const avant = pseudo; do pseudo = PSEUDOS[Math.floor(Math.random() * PSEUDOS.length)] + " " + (10 + Math.floor(Math.random() * 59)); while (pseudo === avant); return pseudo; };
const RECORDS = {
  cle: "apocalypse-course",
  lire() { try { const l = JSON.parse(localStorage.getItem(this.cle)); return Array.isArray(l) ? l.filter((r) => typeof r?.nom === "string" && Number.isFinite(r.score)).slice(0, 5) : []; } catch { return []; } },
  ecrire(l) { try { localStorage.setItem(this.cle, JSON.stringify(l)); } catch { /* stockage indisponible */ } },
  /* un pseudo n'apparaît qu'une fois, avec son meilleur score */
  ajouter(nom, score) { const l = this.lire(), deja = l.find((r) => r.nom === nom); if (deja) deja.score = Math.max(deja.score, score); else l.push({ nom, score }); this.ecrire(l.sort((a, b) => b.score - a.score).slice(0, 5)); },
  renommer(avant, apres) { const l = this.lire(), r = l.find((x) => x.nom === avant); if (r) { r.nom = apres; this.ecrire(l); } },
};

/* canvas : l'écran du jeu ; quand() prévient la page : "score", "fin", "pause" */
function creerCourse(canvas, quand, reglages) {
  const x = canvas.getContext("2d"), D = DESSIN(), C = COURSE, PAS = 1 / 120, fin = (v) => Math.round(v * 4) / 4;
  canvas.width = 1280; canvas.height = 720; x.scale(4, 4); x.imageSmoothingEnabled = false;
  const j = { etat: "attente" };
  function neuf() {
    Object.assign(j, { temps: 0, chemin: 0, v: C.depart, y: 0, vy: 0, appui: false, demande: 0, prochain: 330, zombies: [], trous: [], cables: [], vus: {}, fioles: [], eclats: [], bonus: 0, sang: 0, rares: 0, touche: null });
  }
  const metres = () => Math.floor(j.chemin / C.metre), score = () => metres() + j.bonus, alea = (a, b) => a + Math.random() * (b - a);
  const enAir = () => 2 * C.saut / C.gravite;

  /* hauteur du plongeur selon sa distance : il décolle environ 0,4 s avant d'arriver, et passe toujours au-dessus d'un joueur resté au sol */
  const elan = () => Math.max(58, j.v * .42), vol = (d) => Math.max(0, C.haut * (1 - (d / elan()) ** 2));

  /* chance de chaque obstacle : elle monte pendant 1 500 m à partir de sa première apparition */
  const chance = (q) => { const [debut, a, b] = C.etapes[q], m = metres(); return m < debut ? 0 : a + (b - a) * Math.min(1, (m - debut) / 1500); };
  /* pose un obstacle dont le bord gauche est en x ; rend sa largeur */
  function mettre(quoi, x, i = 0, bas = false) {
    if (quoi === "trou") { const l = Math.round(j.v * C.trou); j.trous.push({ x: x + l / 2, l, u: 0, trou: true }); return l; }
    /* coureur : il part de plus loin, pour arriver au même moment qu'un zombie ordinaire ; on est donc prévenu aussi longtemps */
    if (quoi === "coureur") { const u = Math.min(j.v * .8, 520 - j.v); j.zombies.push({ x: x + (x - C.joueur) * u / j.v, u, coureur: true, h: 0, tenue: 0, decale: 0 }); quand("coureur"); return 0; }
    if (quoi === "cable") j.cables.push({ x, u: 0, cable: true });
    j.zombies.push({ x, u: quoi === "cable" ? 0 : bas ? 4 : 7, bas: bas || quoi === "cable", sous: quoi === "cable", plonge: quoi === "plonge", h: 0, tenue: (i + Math.floor(alea(0, 3))) % 3, decale: Math.floor(alea(0, 6)) });
    return 0;
  }
  function placer() {
    const m = metres(), nouveau = ["plonge", "trou", "cable", "coureur"].find((q) => m >= C.etapes[q][0] && !j.vus[q]);
    let r = Math.random(); const quoi = nouveau || ["duo", "plonge", "trou", "cable", "coureur"].find((q) => (r -= chance(q)) < 0) || "zombie";
    const poser = (x, y, u = 0) => j.fioles.push({ x, y, u, rare });
    let rare = Math.random() < .14;
    /* première fois, ou deux obstacles à la suite : ensuite, un moment calme avec des fioles sur la route */
    if (nouveau || quoi === "duo") {
      let x = 340 + (nouveau ? j.v * .5 : 0);
      if (nouveau) { j.vus[nouveau] = true; x += mettre(nouveau, x); }
      else {
        const premier = ["trou", "cable", "zombie", "plonge"][Math.floor(Math.random() * 4)], l = mettre(premier, x);
        if (premier === "plonge") { x += j.v * .41 + 30; x += mettre("trou", x); } else { x += l / 2 + j.v * .75 + 20; mettre(Math.random() < .5 ? "plonge" : "coureur", x); } // rouge : rester au sol ; bleu : sauter
      }
      for (let k = 0; k < (rare ? 1 : 4); k++) poser(x + j.v * .8 + k * 17, 13);
      j.prochain = x - 340 + j.v * 1.7 + 60; return;
    }
    const t = quoi === "zombie" ? Math.random() : .5, groupe = m > 650 && t > .86 ? 3 : m > 180 && t > .64 ? 2 : 1, bas = groupe === 1 && t < .3, u = bas ? 4 : 7;
    let suite = (groupe - 1) * 14;
    if (quoi === "zombie") for (let i = 0; i < groupe; i++) mettre("zombie", 340 + i * 14, i, bas); else suite = mettre(quoi, 340);
    const centre = 340 + suite / 2, f = Math.random(), hasard = Math.random() ** 1.6;
    let ecart = j.v * (enAir() + .24) + 46 + suite + hasard * 210;
    if (f < .34 && quoi === "plonge") for (const k of rare ? [0] : [-1, 0, 1]) poser(centre + k * 17, 13, u);          // sous le plongeur : pour qui reste au sol
    else if (f < .34) { if (quoi !== "cable") for (const k of rare ? [0] : [-1, 0, 1]) poser(centre + k * 17, 55 - Math.abs(k) * 6, quoi === "zombie" ? u : 0); } // au-dessus du zombie ou de la crevasse ; jamais près du câble
    else if (f < .54) { const n = rare ? 1 : 2 + Math.floor(Math.random() * 2); ecart += n * 12; for (let k = 0; k < n; k++) poser(340 + (suite + ecart) / 2 + (k - (n - 1) / 2) * 17, 13); } // sur la route
    else if (f < .72) { ecart = j.v * (2 * enAir() + .45) + 40 + suite + hasard * 90; for (const k of rare ? [0] : [-1, 0, 1]) poser(340 + (suite + ecart) / 2 + k * 17, 66 - Math.abs(k) * 6); } // en l'air, avec la place de sauter deux fois
    else if (f < .9 && m > 60) { // piège : en l'air juste avant le zombie suivant. Sauter tôt la rapporte ; sauter trop tard fait retomber sur le zombie
      rare = Math.random() < .35; ecart = j.v * (2 * enAir() + .22) + 46 + suite + hasard * 120;
      for (const k of rare ? [0] : [-1, 0]) poser(340 + ecart - j.v * .42 - 2000 / j.v + k * 17, 62);
    }
    j.prochain = ecart;
  }
  const perdre = (o) => { j.touche = o; j.etat = "fin"; quand("fin"); };
  function pas() {
    j.temps += PAS; j.v = Math.min(C.maximum, j.v + (j.v < C.rapide ? C.montee : C.montee2) * PAS);
    const d = j.v * PAS; j.chemin += d; j.demande = Math.max(0, j.demande - PAS);
    if (j.demande && j.y === 0) { j.vy = C.saut; j.demande = 0; quand("saut"); }
    if (j.vy || j.y) {
      if (!j.appui && j.vy > 165) j.vy = 165;
      j.vy -= C.gravite * PAS; j.y += j.vy * PAS;
      if (j.y <= 0) { j.y = j.vy = 0; for (let i = 0; i < 5; i++) j.eclats.push({ x: C.joueur + alea(-7, 7), y: 1, vx: alea(-70, -20), vy: alea(10, 45), t: .3 }); }
    }
    if ((j.prochain -= d) <= 0) placer();
    for (const z of j.zombies) { z.x -= d + z.u * PAS; if (z.plonge) { const h = vol(z.x - C.joueur); if (h && !z.h && z.x > C.joueur) quand("plonge"); z.h = h; } }
    for (const f of [...j.fioles, ...j.trous, ...j.cables]) f.x -= d + f.u * PAS;
    /* contact : zones un peu plus petites que les dessins, pour rester juste avec l'élève */
    for (const z of j.zombies) if (z.plonge ? Math.abs(z.x - C.joueur) < 18 && j.y > z.h - 31 && j.y < z.h + 10 : Math.abs(z.x - C.joueur) < (z.bas ? 17 : 10) && j.y < (z.bas ? 9 : 25)) return perdre(z);
    for (const o of j.trous) if (!j.y && Math.abs(o.x - C.joueur) < o.l / 2 - 3) return perdre(o);
    for (const o of j.cables) if (j.y > C.cable && Math.abs(o.x - C.joueur) < 9) return perdre(o);
    j.fioles = j.fioles.filter((f) => {
      if (Math.abs(f.x - C.joueur) < 13 && f.y > j.y - 7 && f.y < j.y + 42) { const g = f.rare ? C.rare : C.sang; j.bonus += g; f.rare ? j.rares++ : j.sang++; j.eclats = j.eclats.filter((e) => !e.gain); j.eclats.push({ x: f.x, y: f.y + 10, vx: -20, vy: 26, t: .7, gain: g }); quand(f.rare ? "rare" : "fiole"); return false; }
      return f.x > -20;
    });
    j.zombies = j.zombies.filter((z) => z.x > -40); j.trous = j.trous.filter((o) => o.x > -o.l); j.cables = j.cables.filter((o) => o.x > -60);
    j.eclats = j.eclats.filter((e) => { e.t -= PAS; e.x += e.vx * PAS; e.y += e.vy * PAS; if (!e.gain) e.vy -= 160 * PAS; return e.t > 0; });
  }

  const CHIFFRES = { "+": ["...", ".#.", "###", ".#.", "..."], 1: [".#.", "##.", ".#.", ".#.", "###"], 5: ["###", "#..", "##.", "..#", "##."], 0: ["###", "#.#", "#.#", "#.#", "###"] };
  const ecrire = (t, a, b, c) => { for (const [dx, dy, coul] of [[1, 1, "#090c11"], [0, 0, c]]) { x.fillStyle = coul; [...t].forEach((l, i) => CHIFFRES[l].forEach((g, k) => [...g].forEach((p, q) => { if (p === "#") x.fillRect(a + i * 4 + q + dx, b + k + dy, 1, 1); }))); } };
  function paysage(m, calme, t, chemin) {
    x.drawImage(m.fond, 0, 0);
    for (const [p, vitesse, haut] of m.plans) {
      const a = calme ? 0 : fin(chemin * vitesse) % D.LARGE; x.drawImage(p, -a, haut); if (a > D.LARGE - 320) x.drawImage(p, D.LARGE - a, haut);
      if (vitesse === .5) for (const b of [111, 579]) { const f = ((b - a + D.LARGE) % D.LARGE); if (f < 320 || f > D.LARGE - 20) x.drawImage(D.flammes[calme ? 0 : Math.floor(t * 7) % 3], f > 320 ? f - D.LARGE : f, 119); }
    }
    const a = fin(chemin) % D.LARGE; x.drawImage(m.route, -a, C.sol); if (a > D.LARGE - 320) x.drawImage(m.route, D.LARGE - a, C.sol);
  }
  function plongeon(z, a, i) {
    const d = a - C.joueur, S = C.sol, h = j.etat === "fin" ? z.h : vol(d), l = 30 - Math.floor(h / 5); x.fillRect(a - l / 2, S, l, 2);
    if (h > 3) x.drawImage(D.plongeurs[Math.max(0, Math.min(4, Math.round(2 - d / elan() * 2)))], a - 27, fin(S - h - 28));
    else if (d < 0 || j.etat === "fin") x.drawImage(D.rampants[3][i], a - 21, S - 20); // retombé à plat ventre
    else { x.drawImage(D.guetteurs[i], a - 17, S - 39); if (d < elan() + j.v * .6) alerte(a - 10); } // « ! » : il va plonger
  }
  const alerte = (a) => { const S = C.sol; x.fillStyle = "#090c11"; x.fillRect(a, S - 45, 4, 12); x.fillStyle = "#ffd23c"; x.fillRect(a + 1, S - 44, 2, 6); x.fillRect(a + 1, S - 36, 2, 2); };
  function sprint(z, a, calme) {
    const S = C.sol, i = Math.floor(j.temps * 17) % 8; if (a > 322) return alerte(312); // pas encore à l'écran : « ! » au bord
    x.fillRect(a - 10, S, 22, 2); x.fillStyle = "#8b8a80"; if (!calme && j.etat === "course") for (let k = 0; k < 4; k++) x.fillRect(a + 14 + (k * 7 + i * 3) % 20, S - 1 - (k * 3 + i) % 6, k % 2 + 1, 1); // poussière
    x.drawImage(D.coureurs[i], a - 20, S - 39);
  }
  function dessiner(horloge) {
    /* « avance » : le petit temps écoulé depuis le dernier calcul, pour que chaque image avance d'autant */
    const avance = j.etat === "course" ? reste : 0, chemin = j.chemin + j.v * avance, y = j.y > 0 ? Math.max(0, j.y + j.vy * avance) : j.y, ici = (o) => o.x - (j.v + o.u) * avance;
    const calme = reglages.calme(), m = metres(), n = Math.floor(m / 500), fondu = n ? Math.min(1, (m % 500) / 50) : 1, t = horloge / 1000;
    if (fondu < 1) paysage(D.decors[(n - 1) % 3], calme, t, chemin);
    x.globalAlpha = fondu; paysage(D.decors[n % 3], calme, t, chemin); x.globalAlpha = 1;
    const S = C.sol, marche = Math.floor(j.temps * 7);
    for (const o of j.trous) { const a = fin(ici(o) - o.l / 2), [g, d] = D.bords[n % 3]; x.fillStyle = "#05070a"; x.fillRect(a + 6, S, o.l - 12, 30); x.drawImage(g, a - 3, S); x.drawImage(d, a + o.l - 17, S); }
    for (const o of j.cables) x.drawImage(D.poteau, fin(ici(o)) - 16, S - 150);
    for (const z of j.zombies) { const i = (marche + z.decale) % 6; x.fillStyle = "#0007"; const a = fin(ici(z)); if (z.plonge) { plongeon(z, a, i); continue; } if (z.coureur) { sprint(z, a, calme); continue; } x.fillRect(a - (z.bas ? 17 : 9), S, z.bas ? 36 : 18, 2); z.bas ? x.drawImage(D.rampants[z.tenue][i], a - 21, S - 20) : x.drawImage(D.zombies[z.tenue][i], a - 18, S - 39); }
    for (const f of j.fioles) x.drawImage(f.rare ? D.rare : D.sang, fin(ici(f)) - 5, fin(S - f.y - 8 + (calme ? 0 : Math.sin(j.temps * 5 + f.x / 30) * 1.5)));
    for (const o of j.cables) x.drawImage(D.etincelles[calme ? 0 : Math.floor(t * 3) % 3], fin(ici(o)) - 4, S - 150 + 65);
    x.fillStyle = "#0007"; const l = 16 - Math.floor(y / 9); if (!j.trous.some((o) => Math.abs(ici(o) - C.joueur) < o.l / 2)) x.fillRect(C.joueur - l / 2, S, l, 2);
    const chute = j.etat === "fin" && j.touche.trou, P = j.etat === "fin" && !chute && !j.touche.cable ? D.mordu : D.sain, corps = j.etat === "attente" ? P.debout : j.etat === "fin" ? (j.y > 2 || chute ? P.chute : P.debout) : j.y > 0 ? (j.vy > 0 ? P.saut : P.chute) : P.course[Math.floor(j.chemin / 9.5) % 8];
    if (chute) { const o = j.touche; x.save(); x.beginPath(); x.rect(0, 0, 320, S); x.rect(o.x - o.l / 2 + 4, S, o.l - 8, 30); x.clip(); } // il disparaît dans la crevasse
    x.drawImage(corps, C.joueur - 16 + (chute ? fin(Math.min(24, -y * .8)) : 0), fin(S - 39 - y)); if (chute) x.restore();
    if (j.etat === "fin" && j.touche.cable) for (const [a, b] of [[-9, 30], [3, 16], [-5, 4]]) x.drawImage(D.etincelles[1], C.joueur + a, fin(S - y - b - 6));
    for (const e of j.eclats) if (e.gain) ecrire("+" + e.gain, fin(e.x) - 5, fin(S - e.y - 14), e.gain === C.rare ? "#7df3e6" : "#ffd98a"); else { x.fillStyle = "#8b8a80"; x.fillRect(fin(e.x), fin(S - e.y), 1, 1); }
  }

  let avant = 0, reste = 0, image = 0, dernier = -1;
  function boucle(h) {
    image = requestAnimationFrame(boucle);
    reste += Math.min(.05, (h - avant) / 1000 || 0); /* ordinateur qui bloque un instant : la course ralentit, elle ne saute pas en avant */ avant = h;
    if (j.etat !== "course") reste = 0;
    while (reste >= PAS && j.etat === "course") { reste -= PAS; pas(); }
    if (j.etat === "fin") { j.y = Math.max(j.touche.trou ? -80 : 0, j.y - 2.5); for (const z of j.zombies) if (z.plonge) z.h = Math.max(0, z.h - 2.5); }
    if (score() !== dernier) quand("score", dernier = score());
    dessiner(h);
  }
  neuf(); image = requestAnimationFrame(boucle);
  return {
    j, pas, neuf, score, metres,
    demarrer() { neuf(); j.etat = "course"; },
    appuyer() { if (j.etat !== "course") return; j.appui = true; j.demande = .13; },
    relacher() { j.appui = false; },
    pause() { if (j.etat === "course") { j.etat = "pause"; j.appui = false; quand("pause"); } },
    reprendre() { if (j.etat === "pause") j.etat = "course"; },
    arreter() { cancelAnimationFrame(image); },
  };
}

/* petits sons de console, fabriqués sur place */
let console8 = null;
function bip(notes, genre = "square", force = .035) {
  try {
    console8 ||= new AudioContext(); if (console8.state === "suspended") console8.resume();
    let t = console8.currentTime; for (const [hz, duree] of notes) { const o = console8.createOscillator(), g = console8.createGain(); o.type = genre; o.frequency.setValueAtTime(hz, t); g.gain.setValueAtTime(force, t); g.gain.exponentialRampToValueAtTime(.0005, t + duree); o.connect(g).connect(console8.destination); o.start(t); o.stop(t + duree); t += duree * .75; }
  } catch { /* pas de son sur ce navigateur */ }
}
const BIPS = { coureur: [[180, .05], [240, .05], [180, .05], [240, .05]], plonge: [[520, .06], [330, .1]], saut: [[310, .06], [470, .07]], fiole: [[880, .06], [1320, .1]], rare: [[880, .07], [1175, .07], [1760, .16]], fin: [[220, .12], [165, .14], [110, .3]] };
