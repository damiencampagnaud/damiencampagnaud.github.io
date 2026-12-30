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
    const [c, x] = toile(42, 22), p = i / 6 * Math.PI * 2, [haut, ombre, bas] = TENUES[tenue], b = Math.round(Math.max(0, Math.sin(p)));
    trait(x, ombre, 15, 14, 9 - Math.cos(p) * 4, 18, 3); bloc(x, PEAU.S, 6 - Math.cos(p) * 4, 17, 4, 3);
    trait(x, bas, 25, 15, 34, 17, 5); trait(x, "#29303a", 26, 17, 38, 18, 3); bloc(x, PEAU.S, 37, 16, 3, 3);
    for (let j = 0; j < 13; j++) { bloc(x, haut, 14 + j, 9 + Math.round(j / 4) - b, 1, 8); bloc(x, ombre, 14 + j, 14 + Math.round(j / 4) - b, 1, 3); }
    bloc(x, PEAU.r, 21, 11 - b, 4, 2); bloc(x, PEAU.t, 22, 10 - b, 1, 3); bloc(x, PEAU.t, 24, 11 - b, 1, 3);
    grille(x, CRANE, PEAU, 6, 3 - b);
    trait(x, haut, 16, 14 - b, 12 + Math.cos(p) * 3, 17, 3); trait(x, PEAU.s, 12 + Math.cos(p) * 3, 17, 6 + Math.cos(p) * 4, 18, 3);
    return finir(c, x, [255, 176, 96], -1);
  }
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
    const voiture = (a) => { bloc(q, m.pres, a, 133, 62, 12); bloc(q, m.pres, a + 13, 124, 32, 10); trait(q, m.pres, a + 8, 133, a + 14, 125, 2); trait(q, m.pres, a + 45, 125, a + 51, 133, 2); bloc(q, m.moyen, a + 16, 127, 12, 6); bloc(q, m.moyen, a + 31, 127, 12, 6); for (const d of [9, 44]) { bloc(q, "#07090c", a + d, 141, 10, 9); bloc(q, m.bord, a + d + 3, 144, 4, 3); } bloc(q, "#8a4a35", a + 20, 136, 12, 2); bloc(q, "#8a4a35", a + 38, 140, 5, 2); };
    voiture(128); voiture(500);
    const barriere = (a) => { bloc(q, m.pres, a + 4, 130, 2, 20); bloc(q, m.pres, a + 34, 130, 2, 20); for (let k = 0; k < 40; k++) for (let j = 0; j < 6; j++) bloc(q, (k + j) % 12 < 6 ? "#7f3633" : "#8f8d84", a + k, 131 + j, 1, 1); };
    barriere(212); barriere(256); barriere(590);
    const panneau = (a) => { bloc(q, m.pres, a + 9, 122, 2, 28); bloc(q, "#0b0e12", a - 1, 103, 22, 21); bloc(q, "#a98a2c", a, 104, 20, 19); grille(q, ["....k..k....", "...k....k...", "...k....k...", "....kkkk....", ".kk..kk..kk.", "k..kkkkkk..k", "k...k..k...k", ".k..k..k..k.", "..kk....kk.."], { k: "#17191c" }, a + 4, 109); };
    panneau(302); panneau(470);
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
  return () => pret ||= { sain: poses(SAIN), mordu: poses(MORDU), zombies: TENUES.map((_, t) => [0, 1, 2, 3, 4, 5].map((i) => zombie(i, t))), rampants: TENUES.map((_, t) => [0, 1, 2, 3, 4, 5].map((i) => rampant(i, t))), sang: fiole(false), rare: fiole(true), decors: AMBIANCES.map(decor), flammes: FLAMMES, LARGE };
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
    Object.assign(j, { temps: 0, chemin: 0, v: C.depart, y: 0, vy: 0, appui: false, demande: 0, prochain: 330, zombies: [], fioles: [], eclats: [], bonus: 0, sang: 0, rares: 0, touche: null });
  }
  const metres = () => Math.floor(j.chemin / C.metre), score = () => metres() + j.bonus, alea = (a, b) => a + Math.random() * (b - a);
  const enAir = () => 2 * C.saut / C.gravite;

  function placer() {
    const m = metres(), t = Math.random(), groupe = m > 650 && t > .86 ? 3 : m > 180 && t > .64 ? 2 : 1, bas = groupe === 1 && t < .3, u = bas ? 4 : 7;
    for (let i = 0; i < groupe; i++) j.zombies.push({ x: 340 + i * 14, u, bas, tenue: (i + Math.floor(alea(0, 3))) % 3, decale: Math.floor(alea(0, 6)) });
    const centre = 340 + (groupe - 1) * 7, f = Math.random(), suite = (groupe - 1) * 14, hasard = Math.random() ** 1.6;
    let rare = Math.random() < .14, ecart = j.v * (enAir() + .24) + 46 + suite + hasard * 210;
    const poser = (x, y, u = 0) => j.fioles.push({ x, y, u, rare });
    if (f < .34) for (const k of rare ? [0] : [-1, 0, 1]) poser(centre + k * 17, 55 - Math.abs(k) * 6, u);          // au-dessus du zombie
    else if (f < .54) { const n = rare ? 1 : 2 + Math.floor(Math.random() * 2); ecart += n * 12; for (let k = 0; k < n; k++) poser(340 + ecart / 2 + (k - (n - 1) / 2) * 17, 13); } // sur la route
    else if (f < .72) { ecart = j.v * (2 * enAir() + .45) + 40 + suite + hasard * 90; for (const k of rare ? [0] : [-1, 0, 1]) poser(340 + (suite + ecart) / 2 + k * 17, 66 - Math.abs(k) * 6); } // en l'air, avec la place de sauter deux fois
    else if (f < .9 && m > 60) { // piège : en l'air juste avant le zombie suivant. Sauter tôt la rapporte ; sauter trop tard fait retomber sur le zombie
      rare = Math.random() < .35; ecart = j.v * (2 * enAir() + .22) + 46 + suite + hasard * 120;
      for (const k of rare ? [0] : [-1, 0]) poser(340 + ecart - j.v * .42 - 2000 / j.v + k * 17, 62);
    }
    j.prochain = ecart;
  }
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
    for (const z of j.zombies) z.x -= d + z.u * PAS;
    for (const f of j.fioles) f.x -= d + f.u * PAS;
    /* contact : zones un peu plus petites que les dessins, pour rester juste avec l'élève */
    for (const z of j.zombies) if (Math.abs(z.x - C.joueur) < (z.bas ? 17 : 10) && j.y < (z.bas ? 9 : 25)) { j.touche = z; j.etat = "fin"; quand("fin"); return; }
    j.fioles = j.fioles.filter((f) => {
      if (Math.abs(f.x - C.joueur) < 13 && f.y > j.y - 7 && f.y < j.y + 42) { const g = f.rare ? C.rare : C.sang; j.bonus += g; f.rare ? j.rares++ : j.sang++; j.eclats = j.eclats.filter((e) => !e.gain); j.eclats.push({ x: f.x, y: f.y + 10, vx: -20, vy: 26, t: .7, gain: g }); quand(f.rare ? "rare" : "fiole"); return false; }
      return f.x > -20;
    });
    j.zombies = j.zombies.filter((z) => z.x > -40);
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
  function dessiner(horloge) {
    /* « avance » : le petit temps écoulé depuis le dernier calcul, pour que chaque image avance d'autant */
    const avance = j.etat === "course" ? reste : 0, chemin = j.chemin + j.v * avance, y = j.y > 0 ? Math.max(0, j.y + j.vy * avance) : 0, ici = (o) => o.x - (j.v + o.u) * avance;
    const calme = reglages.calme(), m = metres(), n = Math.floor(m / 500), fondu = n ? Math.min(1, (m % 500) / 50) : 1, t = horloge / 1000;
    if (fondu < 1) paysage(D.decors[(n - 1) % 3], calme, t, chemin);
    x.globalAlpha = fondu; paysage(D.decors[n % 3], calme, t, chemin); x.globalAlpha = 1;
    const S = C.sol, marche = Math.floor(j.temps * 7);
    for (const z of j.zombies) { const i = (marche + z.decale) % 6; x.fillStyle = "#0007"; const a = fin(ici(z)); x.fillRect(a - (z.bas ? 17 : 9), S, z.bas ? 36 : 18, 2); z.bas ? x.drawImage(D.rampants[z.tenue][i], a - 21, S - 20) : x.drawImage(D.zombies[z.tenue][i], a - 18, S - 39); }
    for (const f of j.fioles) x.drawImage(f.rare ? D.rare : D.sang, fin(ici(f)) - 5, fin(S - f.y - 8 + (calme ? 0 : Math.sin(j.temps * 5 + f.x / 30) * 1.5)));
    x.fillStyle = "#0007"; const l = 16 - Math.floor(y / 9); x.fillRect(C.joueur - l / 2, S, l, 2);
    const P = j.etat === "fin" ? D.mordu : D.sain, corps = j.etat === "attente" ? P.debout : j.etat === "fin" ? (j.y > 2 ? P.chute : P.debout) : j.y > 0 ? (j.vy > 0 ? P.saut : P.chute) : P.course[Math.floor(j.chemin / 9.5) % 8];
    x.drawImage(corps, C.joueur - 16, fin(S - 39 - y));
    for (const e of j.eclats) if (e.gain) ecrire("+" + e.gain, fin(e.x) - 5, fin(S - e.y - 14), e.gain === C.rare ? "#7df3e6" : "#ffd98a"); else { x.fillStyle = "#8b8a80"; x.fillRect(fin(e.x), fin(S - e.y), 1, 1); }
  }

  let avant = 0, reste = 0, image = 0, dernier = -1;
  function boucle(h) {
    image = requestAnimationFrame(boucle);
    reste += Math.min(.05, (h - avant) / 1000 || 0); /* ordinateur qui bloque un instant : la course ralentit, elle ne saute pas en avant */ avant = h;
    if (j.etat !== "course") reste = 0;
    while (reste >= PAS && j.etat === "course") { reste -= PAS; pas(); }
    if (j.etat === "fin" && j.y > 0) j.y = Math.max(0, j.y - 2.5);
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
const BIPS = { saut: [[310, .06], [470, .07]], fiole: [[880, .06], [1320, .1]], rare: [[880, .07], [1175, .07], [1760, .16]], fin: [[220, .12], [165, .14], [110, .3]] };
