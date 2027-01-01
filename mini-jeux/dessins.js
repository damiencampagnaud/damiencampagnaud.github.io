/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/mini-jeux/ */
/* LES DESSINS DE L'ÎLE, en pixels, façon carte de jeu vidéo des années 1990 : plateaux à falaises ocre, ponts, échelles, contours noirs.
   Tous dessinés pour ce site, sans aucune image. Validés un par un par Damien (1er janvier 2027) : ne pas les changer sans lui demander.
   Ce fichier ne sait rien des jeux ouverts : carte.js l'appelle. « carte » vaut "ordinateur" ou "telephone". */
const DESSINS = (() => {
  const NOIR = "#101018", TAILLES = { ordinateur: [427, 240], telephone: [130, 484] };
  let sol, c, W, H, g, griser = false; // sol : la toile ; c : là où l'on dessine en ce moment (la toile, ou un objet à part)
  const commencer = (ctx) => { sol = c = ctx; W = ctx.canvas.width; H = ctx.canvas.height; };
  const al = () => (g = (g * 16807) % 2147483647) / 2147483647; // hasard toujours pareil : les mêmes fenêtres restent allumées
  const px = (x, y, k, l = 1, h = 1) => { c.fillStyle = k; c.fillRect(Math.round(x), Math.round(y), l, h); };
  const disque = (x, y, r, k) => { for (let j = -r; j <= r; j++) { const l = Math.round(Math.sqrt(r * r + r * .6 - j * j)); px(x - l, y + j, k, l * 2 + 1); } };
  const image = (x, y, L, P) => L.forEach((r, j) => [...r].forEach((k, i) => P[k] && px(x + i, y + j, P[k])));

  /* ---------- lettres ---------- */
  const LETTRES = { A: "0E11111F111111", B: "1E11111E11111E", C: "0E11101010110E", D: "1E11111111111E", E: "1F10101E10101F", F: "1F10101E101010", G: "0E11101713110F", H: "1111111F111111", I: "0E04040404040E", J: "0702020202120C", K: "11121418141211", L: "1010101010101F", M: "111B1515111111", N: "11191513111111", O: "0E11111111110E", P: "1E11111E101010", Q: "0E11111115120D", R: "1E11111E141211", S: "0F10100E01011E", T: "1F040404040404", U: "1111111111110E", V: "11111111110A04", W: "11111115151B11", X: "11110A040A1111", Y: "11110A04040404", Z: "1F01020408101F",
  0: "0E11111111110E", 1: "040C040404040E", 2: "0E11010204081F", 3: "1F02040201110E", 4: "02060A121F0202", 5: "1F101E0101110E", 6: "0608101E11110E", 7: "1F010204080808", 8: "0E11110E11110E", 9: "0E11110F01020C", " ": "00000000000000", "!": "04040404040004", ",": "00000000000408", "'": "04040800000000", "-": "0000000E000000" };
  const ACC = { "É": ["E", "0204"], "À": ["A", "0804"], "Î": ["I", "040A"], "Ô": ["O", "040A"] };
  const sait = (m) => m in LETTRES || m in ACC;
  /* une ligne de texte ; taille : côté d'un pixel de lettre, en pixels de la page */
  const ecrire = (texte, couleur, taille, bord = "") => {
    const l = [...texte], n = document.createElement("canvas"); n.width = l.length * 6 + 3; n.height = 13; const q = n.getContext("2d");
    const trait = (d, x, y0, k) => { q.fillStyle = k; for (let y = 0; y < d.length / 2; y++) { const v = parseInt(d.slice(y * 2, y * 2 + 2), 16); for (let z = 0; z < 5; z++) if (v >> (4 - z) & 1) q.fillRect(x + z, y0 + y, 1, 1); } };
    const pose = (dx, dy, k) => l.forEach((m, i) => { const [b, a] = ACC[m] || [m]; trait(LETTRES[b], 1 + i * 6 + dx, 4 + dy, k); if (a) trait(a, 1 + i * 6 + dx, 1 + dy, k); });
    if (bord) for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, 1], [1, -1], [-1, -1], [1, 2], [0, 2], [2, 2], [2, 1]]) pose(a, b, bord);
    pose(0, 0, couleur); n.style.cssText = `width:${n.width * taille}px;height:${n.height * taille}px;margin-top:${-taille * (l.some((m) => ACC[m]) ? 1 : 3)}px`; return n;
  };

  /* un objet dessiné à part, puis posé avec son contour */
  const objet = (f, k = NOIR) => { const t = document.createElement("canvas"); t.width = W; t.height = H; c = t.getContext("2d"); f(); if (griser) { const d = c.getImageData(0, 0, W, H); for (let i = 0; i < d.data.length; i += 4) { const g = 30 + (d.data[i] * .3 + d.data[i + 1] * .59 + d.data[i + 2] * .11) * .82; d.data[i] = g; d.data[i + 1] = g + 3; d.data[i + 2] = g + 12; } c.putImageData(d, 0, 0); } const o = document.createElement("canvas"); o.width = W; o.height = H; const q = o.getContext("2d"); q.drawImage(t, 0, 0); q.globalCompositeOperation = "source-in"; q.fillStyle = k; q.fillRect(0, 0, W, H); c = sol; for (const [a, b] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) c.drawImage(o, a, b); c.drawImage(t, 0, 0); };
  const pan = (x, y, l, h, k, d, e = 3) => { px(x, y, k, l, h); px(x + l - e, y, d, e, h); };

  /* ---------- personnages ---------- */
  /* pas : 0 immobile, puis 1 à 3 pendant la marche ; sens : -1 vers la gauche */
  const pion = (x, y, pas = 0, sens = 1) => objet(() => image(x - 4, y - 14 - (pas & 1), ["..bbbbb..", ".bbbbbbb.", ".bbttttt.", ".bbttttt.", ".bbbbbbb.", "..bbbbb..", ".bbbbbbb.", "bbbbbbbbb", "b.bbbbb.b", "..ggggg..", "..bb.bb..", ["..gg.gg..", "..gg.....", "..gg.gg..", ".....gg.."][pas]].map((r) => sens < 0 ? [...r].reverse().join("") : r), { b: "#fffaf0", t: "#2fa7b4", g: "#b9b49c" }));
  const ruban = (x, y, l) => objet(() => { px(x, y, "#9a6a3c", 2, 8); px(x + l, y, "#9a6a3c", 2, 8); for (let i = 2; i < l; i++) px(x + i, y + 1, (i >> 2) % 2 ? "#20202c" : "#ffd23c", 1, 3); });
  const barrage = (x, y, l = 26) => objet(() => { for (let i = 0; i < l; i++) px(x + i, y, (i >> 2) % 2 ? "#d8383a" : "#ffffff", 1, 4); px(x + 2, y + 4, "#70747e", 2, 3); px(x + l - 4, y + 4, "#70747e", 2, 3); });
  /* aile : hauteur des ailes, de 2 (levées) à -2 (baissées) ; leur bout bouge plus que leur base */
  const oiseau = (x, y, aile = 0) => objet(() => ["..bb..........bb..", ".bbbbb......bbbbb.", "bbcbbbb.rr.bbbbcbb", "...bbbbbrybbbbb...", ".....bbccccbb.....", ".......cccc.......", "........bb........"].forEach((r, j) => [...r].forEach((k, i) => { const d = Math.abs(i - 8.5), P = { b: "#a86f3f", c: "#ffe9b8", r: "#d8383a", y: "#ffd23c" }; if (P[k]) px(x + i, y + j - Math.round(aile * Math.max(0, d - 3) / 5.5), P[k]); })));

  /* ---------- le zombie et les deux dinosaures : ils bougent, donc ils sont dessinés par-dessus le décor ---------- */
  const COULEURS = { zombie: { v: "#8fc46a", r: "#d8383a", n: "#33472e", b: "#5d6fa8", m: "#6b4b3a" }, stego: { v: "#d9622b", p: "#ffd23c", c: "#ffd9a0", n: "#20202c" }, dino: { v: "#3f9c86", c: "#bfe3b0", n: "#20202c" } };
  const ZOMBIE = [".vvvv..", "vvvvvv.", "vrvvrv.", "vvvvvv.", ".vnnv..", "vbbbbvv", "..bbb..", "..bbb..", "..mmm..", "..m.m..", ".mm.mm."];
  const STEGO = ["......p...p......", ".....ppp.ppp.....", "..p..ppp.ppp..p..", ".ppp.vvvvvvv.ppp.", "..p.vvvvvvvvv.p.v", "..vvvvvvvvvvvv.vv", "vvvvvvvvvvvvvvvv.", "vnvvvccccccvvv...", "vvv.vcccccvvv....", "....vv...vv......", "....vv...vv......"];
  const DINO = [".vvv.....................", "vnvvv....................", "vvvvv....................", "...vv....................", "...vvv...................", "...vvv...................", "....vvv..vvvvvv..........", "....vvvvvvvvvvvvv........", ".....vvvvvvvvvvvvvv......", ".....vvvvvvvvvvvvvvvv....", ".....vcccccccccvvv.vvvvv.", "......cccccccccvv.....vvv", "......vv.vv.vv.vv........", "......vv.vv.vv.vv........"];
  /* la tête au sol : trois pixels de plus à gauche */
  const BROUTE = ["", "", "", ".......vvv..................", ".....vvvvvv.................", "....vvvvvvvv................", "...vvv.vvv..vvvvvv..........", ".vvvv..vvvvvvvvvvvvv........", "vnvvv...vvvvvvvvvvvvvv......", "vvvvv...vvvvvvvvvvvvvvvv....", ...DINO.slice(10).map((r) => "..." + r)].map((r) => r.padEnd(28, "."));
  const changer = (L, n) => L.map((r, j) => n[j] ?? r), fermerOeil = (L) => L.map((r) => r.replace("n", "v"));
  /* avance, s'arrête, revient : a et b sont les bouts, en pixels ; rend la place, le sens (-1 gauche) et s'il marche */
  const promenade = (t, a, b, vitesse, repos, sens) => { const P = [[0, a], [a, a], [a, b], [b, b], [b, 0]].map(([u, v]) => [u, v, u === v ? repos : Math.abs(v - u) / vitesse]); t %= P.reduce((s, p) => s + p[2], 0);
    for (const [u, v, d] of P) { if (u !== v) sens = Math.sign(v - u); if (t < d) return [Math.round(u + (v - u) * t / d), sens, u !== v]; t -= d; } return [0, sens, false]; };
  /* un dessin gardé en mémoire avec son contour : plus léger que « objet » pour ce qui change souvent de place */
  const gardes = {}, poser = (L, P, x, y, retourne) => { const l = L[0].length, h = L.length, t = gardes[L.join() + retourne] ||= (() => { const t = document.createElement("canvas"); t.width = l + 2; t.height = h + 2; const q = t.getContext("2d");
    for (const contour of [1, 0]) L.forEach((r, j) => [...r].forEach((k, i) => { if (!P[k]) return; const X = (retourne ? l - 1 - i : i) + 1, Y = j + 1; q.fillStyle = contour ? NOIR : P[k]; if (contour) { q.fillRect(X - 1, Y, 3, 1); q.fillRect(X, Y - 1, 1, 3); } else q.fillRect(X, Y, 1, 1); })); return t; })(); c.drawImage(t, x - 1, y - 1); };
  /* t en secondes ; 0 : la pose du dessin validé */
  const zombie = ([x, y, a, b], t) => { if (!t) return poser(ZOMBIE, COULEURS.zombie, x, y, false); const [d, s, va] = promenade(t, a, b, 2.5, 2.5, 1), boite = Math.floor(t * 3) % 2; let L = ZOMBIE;
    if (va && boite) L = changer(L, { 0: "..vvvv.", 1: ".vvvvvv", 2: ".vrvvrv", 3: ".vvvvvv", 4: "..vnnv.", 9: "...mm..", 10: "..mmmm." }); // il boite : la tête penche, une jambe traîne
    if (!va && Math.floor(t * 1.5) % 2) L = changer(L, { 4: ".vnnvvv", 5: "vbbbbv." }); // arrêté, il lève le bras
    poser(L, COULEURS.zombie, x + d, y, s < 0); };
  const stego = ([x, y, a, b], t) => { if (!t) return poser(STEGO, COULEURS.stego, x, y, false); const [d, s, va] = promenade(t, a, b, 4, 4, -1); let L = STEGO;
    if (va && Math.floor(t * 4) % 2) L = changer(L, { 9: "...vv.....vv.....", 10: "...vv.....vv....." });
    if (Math.floor(t * 2) % 4 === 1) L = changer(L, { 3: ".ppp.vvvvvvv.pppv", 4: "..p.vvvvvvvvv.pvv", 5: "..vvvvvvvvvvvvvv." }); // la queue se lève
    if (t % 5 < .25) L = fermerOeil(L); poser(L, COULEURS.stego, x + d, y, s > 0); };
  /* il baisse la tête jusqu'au sol, mâche, puis la relève ; sa queue balance */
  const dino = ([x, y], t) => { if (!t) return poser(DINO, COULEURS.dino, x, y, false); const p = t % 9, pose = p < 4 ? 0 : p < 4.25 || p > 8.75 ? 1 : p < 4.5 || p > 8.5 ? 2 : 3;
    if (pose === 3) return poser(Math.floor(p * 2) % 2 ? BROUTE : changer(BROUTE, { 9: ".vvvv" + BROUTE[9].slice(5) }), COULEURS.dino, x - 3, y, false);
    let L = pose ? DINO.map((r, j) => j < pose ? ".".repeat(25) : j < pose + 3 ? DINO[j - pose] : r) : DINO;
    if (!pose && Math.floor(t * 1.5) % 3 === 1) L = changer(L, { 9: ".....vvvvvvvvvvvvvvvv.vv.", 10: ".....vcccccccccvvv.vvvvvv", 11: "......cccccccccvv........" });
    if (t % 3 < .25) L = fermerOeil(L); poser(L, COULEURS.dino, x, y, false); };
  const nuage = (x, y, l) => { px(x, y, "#ffffff", l, 5); px(x + 3, y - 2, "#ffffff", l - 8, 2); px(x + 5, y + 5, "#dfe8ff", l - 7, 1); };

  /* ---------- terrain ---------- */
  const V = { h: "#62cf4c", o: "#3f9f38", f: "#2b7a2c", t: "#4db840" }, GRIS = { h: "#d8c8a4", o: "#b09a76", f: "#8a7656", t: "#c3b08a" };
  const plateau = (poly, h, T = V, mer = 1) => { const t = document.createElement("canvas"); t.width = W; t.height = H; const q = t.getContext("2d"); q.beginPath(); poly.forEach(([x, y]) => q.lineTo(x, y)); q.fill(); const d = q.getImageData(0, 0, W, H).data, m = (x, y) => x >= 0 && y >= 0 && x < W && y < H && d[(y * W + x) * 4 + 3] > 127, bas = (x) => { for (let y = H; y--;) if (m(x, y)) return y; return -1; }, colonne = (x) => bas(x) >= 0;
  /* falaise : un angle se voit au changement d'ocre, jamais à un trait noir ; seul le contour de l'île est noir (demande de Damien) */
  for (let x = 0; x < W; x++) for (let y = 0; y < H; y++) if (m(x, y) && !m(x, y + 1)) { const K = [1, 2, 3, 4, 5], pente = K.some((k) => m(x - k, y + 1) || m(x + k, y + 1)), bout = [-1, 1].some((k) => !colonne(x + k));
    for (let i = 1; i <= h; i++) px(x, y + i, bout ? NOIR : pente ? "#bf8350" : "#dba067");
    for (const k of [-1, 1]) for (let j = y + h; j > y && colonne(x + k) && j > bas(x + k) + h; j--) px(x, j, NOIR);
    px(x, y + h + 1, NOIR); if (mer) { px(x, y + h + 2, "#ffffff"); px(x, y + h + 3, "#8fe0c0"); } }
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) if (m(x, y)) { let e = 9; for (let k = 1; k < 5; k++) if (!m(x - k, y) || !m(x + k, y) || !m(x, y - k) || !m(x, y + k)) { e = k; break; } const s = [0, 1, 1, 1, 0][(x + y) % 5]; px(x, y, e === 1 ? NOIR : e <= 2 + s ? T.f : e === 3 + s ? T.o : T.h); if (e > 6 && x % 17 < 3 && (y + (x / 17 | 0) * 5) % 13 < 2) px(x, y, T.t); }
    for (let x = 0; x < W; x++) for (let y = 0; y < H; y++) if (m(x, y) && !m(x, y + 1)) { const s = [0, 2, 3, 3, 2, 0][x % 6]; for (let i = 0; i < s; i++) px(x, y + i, T.f); px(x, y + s, NOIR); } };
  const chemin = (L) => { for (let i = 1; i < L.length; i++) { const [a, b] = L[i - 1], [x, y] = L[i], n = Math.max(Math.abs(x - a), Math.abs(y - b)); for (let k = 0; k <= n; k++) disque(Math.round(a + (x - a) * k / n), Math.round(b + (y - b) * k / n), 3, "#fbeebc"); } };
  const pont = (x0, x1, y) => { px(x0, y + 7, "#16306f", x1 - x0, 4); for (let x = x0; x < x1; x += 8) objet(() => { px(x + 1, y - 6, "#b9b29a", 6, 13); px(x, y - 4, "#b9b29a", 8, 9); px(x + 1, y - 5, "#e6dfc4", 5, 3); px(x + 1, y + 4, "#8c856e", 6, 2); }); };
  const echelle = (x, y, h) => { objet(() => { for (let i = 2; i < h; i += 5) px(x - 4, y + i, "#c98a4e", 9, 2); px(x - 6, y, "#fbeebc", 2, h); px(x + 5, y, "#fbeebc", 2, h); }); };
  const dome = (x, y, l, h, a, b, d) => objet(() => { for (let i = 0; i < h; i++) { const m = i < l / 2 ? Math.round(Math.sqrt((l / 2) ** 2 - (l / 2 - i - .5) ** 2)) : l / 2 | 0; for (let k = -m; k <= m; k++) px(x + k, y - h + i, k > m * .45 ? b : a); } px(x - l * .25, y - h + 2, d, 2, 2); });
  const arbre = (x, y) => { objet(() => px(x - 2, y - 4, "#e0a86e", 5, 4)); dome(x, y - 3, 13, 11, "#3f9f38", "#2b7a2c", "#8be06a"); }, buisson = (x, y) => dome(x, y, 7, 6, "#4db840", "#2b7a2c", "#a5ee86");

  /* ---------- volcan : cône trapu, large cratère où l'on voit le lac de lave, une coulée jusqu'à la mer ---------- */
  const fumee = (x, y) => { for (const [a, b, L] of [[0, 0, [[0, 0, 3], [4, -2, 3]]], [7, -9, [[0, 0, 4], [6, -1, 4], [3, -4, 4]]]]) objet(() => { for (const [i, j, q] of L) disque(x + a + i, y + b + j, q, "#dfe8ff"); for (const [i, j, q] of L) disque(x + a + i - 1, y + b + j - 1, q - 1, "#ffffff"); }); };
  const LAVE = "#6a1710", lave = (P) => { const f = (e, k) => { for (let i = 1; i < P.length; i++) { const [a, b, l] = P[i - 1], [d, h, m] = P[i], n = Math.max(1, Math.abs(h - b), Math.abs(d - a)); for (let s = 0; s <= n; s++) { const X = a + (d - a) * s / n, w = Math.max(1, Math.round(l + (m - l) * s / n) - e); px(Math.round(X - w / 2), b + (h - b) * s / n, k, w, 1); } } }; objet(() => f(0, "#f2521b"), LAVE); f(2, "#ff8f24"); f(4, "#ffdf4a"); };
  const large = (x, y, [a, b, H]) => { const A = 14, l = 58, h = 29; const m = (i) => Math.round(A + (l / 2 - A) * Math.pow(i / h, 1.5) + [0, 1, 1, 0][(i >> 1) % 4]), ell = (b, k, a) => Math.round(b * Math.sqrt(Math.max(0, 1 - (k / a) ** 2)));
  objet(() => { for (let i = 0; i < h + 3; i++) { const M = m(Math.min(i, h)); for (let k = -M; k <= M; k++) { if (i >= h && Math.abs(k) > M - (i - h + 1) * 4) continue; const z = k / M, q = z < -.45 ? 0 : z < .35 ? 1 : 2, T = ["#c0785a", "#9a5648", "#6e3a3c", "#50282f"], u = ((k + 60 + ((i / 6 | 0) % 2) * 5) % 10 + 10) % 10, e = i > 7 && (i % 6 === 0 && u > 1 && u < 7 || i % 6 === 1 && (u === 1 || u === 7)); px(x + k, y - h + i, T[q + (e ? 1 : 0)]); } }
    for (let k = -A - 1; k <= A + 1; k++) { const d = ell(5, k, A + 1.5); px(x + k, y - h - d, k < 0 ? "#d8947a" : "#9a5648", 1, d * 2 + 1); } });
    for (let k = -A + 2; k <= A - 2; k++) { const d = ell(3, k, A - 1.5); px(x + k, y - h - d, "#50282f", 1, d * 2 + 1); px(x + k, y - h - d + 2, "#f2521b", 1, Math.max(0, d * 2 - 1)); } px(x - 7, y - h + 1, "#ffdf4a", 9); px(x + 1, y - h, "#ff8f24", 7);
    lave([[x - 3, y - h + 2, 8], [x - 4, y - h + 9, 6], [x - 1, y - h + 16, 8], [x - 3, y - 1, 10], [x - 4, y + 2, 11], [a, b - 4, 9], [a, b, 10], [a, b + H, 10]]); lave([[x + 8, y - h + 3, 4], [x + 11, y - h + 13, 5]]); };
  /* la coulée tombe dans la mer et fait de la vapeur */
  const volcan = (x, y, [a, b, h]) => { large(x, y, [a, b, h]); objet(() => { for (const [i, j, q] of [[-8, 1, 3], [-3, 0, 3], [3, 0, 4], [8, 1, 3]]) disque(a + i, b + h + j, q, "#ffffff"); }); };

  /* ---------- bâtiments ---------- */
  const hutte = (x, y, a, b) => objet(() => { pan(x - 7, y - 8, 15, 8, "#fff0cc", "#dcb98a"); for (let i = 0; i < 7; i++) { const m = [4, 7, 8, 9, 10, 10, 10][i]; px(x - m, y - 15 + i, a, m * 2 + 1); px(x + m - 4, y - 15 + i, b, 5); } for (let i = -10; i < 10; i += 5) px(x + i, y - 8, a, 3, 1); px(x - 2, y - 5, NOIR, 4, 5); });
  const immeuble = (x, y, l, h, k, d, casse) => objet(() => { pan(x, y - h, l, h, k, d); if (casse) for (let i = 0; i < l; i++) c.clearRect(x + i, y - h, 1, [0, 2, 4, 2, 5, 3, 1, 0, 2, 4, 1, 3][i % 12]); for (let j = 7; j < h - 4; j += 6) for (let i = 2; i < l - 4; i += 4) px(x + i, y - h + j, al() > .6 ? "#ffd23c" : NOIR, 2, 3); });
  /* école des héros : de la même famille que les maisons du village, avec un drapeau étoilé */
  const academie = (x, y) => objet(() => { const TO = "#f2b21c", TD = "#cf8212"; pan(x - 11, y - 9, 23, 9, "#fff0cc", "#dcb98a"); for (let i = 0; i < 6; i++) { const m = [9, 11, 12, 13, 14, 14][i]; px(x - m, y - 15 + i, TO, m * 2 + 1); px(x + m - 5, y - 15 + i, TD, 6); } for (let i = -14; i < 14; i += 5) px(x + i, y - 9, i > 6 ? TD : TO, 3, 1);
    pan(x - 4, y - 21, 9, 7, "#fff0cc", "#dcb98a"); for (let i = 0; i < 6; i++) { const m = [1, 3, 5, 6, 6, 7][i]; px(x - m, y - 27 + i, TO, m * 2 + 1); px(x + m - 2, y - 27 + i, TD, 3); } px(x - 1, y - 19, "#3f8cf0", 3, 4);
    px(x, y - 36, "#b9bcc8", 1, 9); px(x + 1, y - 36, "#2c62b8", 11, 8); image(x + 3, y - 35, ["...e...", "..eee..", "eeeeeee", ".eeeee.", ".ee.ee.", ".e...e."], { e: "#ffdf4a" }); px(x - 2, y - 6, NOIR, 5, 6); px(x - 8, y - 6, "#3f8cf0", 3, 3); px(x + 5, y - 6, "#3f8cf0", 3, 3); });

  /* ---------- les points du chemin : un rond par jeu, symbole centré ; fermé : gris, avec un cadenas ---------- */
  const point = (quoi, x, y, ouvert) => { disque(x, y, 8, "#fbeebc"); griser = !ouvert; const rond = (a, b) => { disque(x, y, 6, b); disque(x - 1, y - 1, 5, a); };
    if (quoi === "ball") { objet(() => { rond("#ffffff", "#c3cbe0"); const p = c.getImageData(x - 7, y - 7, 15, 7).data; for (let j = 0; j < 7; j++) for (let k = 0; k < 15; k++) { const n = (j * 15 + k) * 4; if (p[n + 3]) px(x - 7 + k, y - 7 + j, p[n] > 240 ? "#d8383a" : "#a3242e"); } px(x - 6, y, "#20202c", 13, 1); px(x - 1, y - 2, "#20202c", 3, 5); px(x - 2, y - 1, "#20202c", 5, 3); px(x - 1, y - 1, "#ffffff", 3, 3); px(x - 4, y - 4, "#ff9a8c", 2, 2); }); }
    if (quoi === "heros") objet(() => { rond("#3f8cf0", "#2c62b8"); image(x - 4, y - 4, ["....e....", "...eee...", "...eee...", "eeeeeeeee", ".eeeeeee.", "..eeeee..", ".eee.eee.", ".ee...ee."], { e: "#ffdf4a" }); });
    /* contour brun : en noir, il se mélange au symbole */
    if (quoi === "danger") objet(() => { rond("#ffd23c", "#dd9a1c"); image(x - 5, y - 5, ["...b...b...", "..b.....b..", "..bb...bb..", "...bb.bb...", ".bbbbbbbbb.", "b...b.b...b", "b...bbb...b", "b....b....b", "....b.b....", "..bb...bb.."], { b: "#101018" }); }, ouvert ? "#a8650f" : "#6a6c78");
    if (quoi === "lapin") objet(() => { rond("#9a6fe0", "#7a4fc0"); image(x - 4, y - 5, [".bb...bb.", ".br...rb.", ".br...rb.", ".bb...bb.", ".bbbbbbb.", "bbbbbbbbb", "bbnbbbnbb", "bbbbrbbbb", ".bbbbbbb.", "..bbbbb.."], { b: "#ffffff", r: "#f08fa0", n: "#20202c" }); });
    if (quoi === "ammonite") objet(() => { rond("#35a3ad", "#24808c"); image(x - 5, y - 5, ["...ococ....", ".cocococo..", ".oosssssoc.", "cosooooosoo", "oosoossosoc", "cososososoo", "oosooososss", "coosssoo...", ".cocooc....", "...oo......"], { o: "#ffd993", c: "#d08c48", s: "#6b3319" }); });
    griser = false; if (!ouvert) objet(() => { px(x + 5, y + 2, "#ffd23c", 5, 1); px(x + 5, y + 3, "#ffd23c"); px(x + 9, y + 3, "#ffd23c"); px(x + 4, y + 5, "#ffd23c", 7, 4); px(x + 7, y + 6, "#101018", 1, 2); }); };

  /* ---------- les deux cartes ---------- */
  const FONDS = {
    ordinateur() {
      plateau([[74, 126], [84, 108], [236, 108], [262, 134], [262, 158], [244, 176], [96, 176], [74, 160]], 14);
      plateau([[280, 146], [288, 138], [356, 138], [364, 146], [364, 172], [354, 180], [290, 180], [280, 170]], 12, GRIS);
      plateau([[78, 54], [88, 44], [204, 44], [214, 54], [214, 84], [204, 94], [90, 94], [78, 84]], 20, V, 0);
      plateau([[256, 60], [268, 46], [346, 46], [356, 58], [356, 88], [344, 98], [270, 98], [256, 86]], 20, GRIS);
      for (const [x, y] of [[238, 214], [376, 210], [72, 212], [228, 62]]) plateau([[x - 7, y - 5], [x + 7, y - 5], [x + 9, y], [x + 6, y + 4], [x - 6, y + 4], [x - 9, y]], 7);
      pont(214, 256, 86); pont(262, 282, 160); echelle(140, 93, 24);
      chemin([[206, 88], [140, 88], [140, 80], [134, 74], [130, 74]]); chemin([[264, 86], [282, 90]]); chemin([[140, 120], [140, 152], [148, 160], [252, 160]]); chemin([[140, 152], [132, 160], [124, 160]]); chemin([[288, 160], [296, 170]]);
      academie(103, 79); for (const [x, y] of [[152, 64], [166, 73], [190, 64]]) arbre(x, y); for (const [x, y] of [[152, 78], [180, 78], [201, 76]]) buisson(x, y); volcan(322, 84, [303, 98, 21]);
      objet(() => { px(162, 124, "#fbeebc", 34, 22); px(159, 128, "#fbeebc", 40, 14); }); px(164, 126, "#3f8cf0", 30, 18); px(161, 129, "#3f8cf0", 36, 12); px(168, 131, "#a9ccff", 6); px(182, 137, "#a9ccff", 6);
      for (const [x, y] of [[88, 128], [102, 128], [116, 128], [95, 138], [109, 138], [88, 148], [102, 148], [116, 148], [95, 158], [109, 158], [102, 168]]) arbre(x, y);
      hutte(216, 136, "#e03c3c", "#a82830"); hutte(238, 140, "#3f8cf0", "#2c62b8"); ruban(214, 142, 26);
      immeuble(300, 166, 12, 36, "#9aa4bc", "#6a748c"); immeuble(314, 164, 13, 46, "#b9c2d4", "#8690a8", 1); immeuble(329, 164, 12, 34, "#8a94ae", "#5e6882"); immeuble(343, 166, 13, 42, "#a8b2c8", "#767f98", 1); barrage(311, 169, 28);
      for (const [x, y] of [[156, 174], [165, 174], [212, 174], [221, 174], [204, 118], [176, 116]]) buisson(x, y);
    },
    /* des terrasses en zigzag, de haut en bas, reliées par des échelles ; la plus basse se dessine d'abord */
    telephone() {
      plateau([[4, 376], [78, 376], [78, 392], [72, 400], [72, 446], [64, 454], [10, 454], [2, 446], [2, 384]], 14, GRIS);
      plateau([[52, 300], [122, 300], [128, 306], [128, 358], [120, 366], [70, 366], [62, 358], [62, 322], [52, 314]], 14, GRIS);
      plateau([[4, 212], [78, 212], [78, 226], [68, 232], [68, 284], [60, 292], [10, 292], [2, 284], [2, 220]], 14);
      plateau([[52, 138], [122, 138], [128, 144], [128, 196], [120, 204], [70, 204], [62, 196], [62, 158], [52, 150]], 14);
      plateau([[8, 62], [60, 62], [67, 69], [67, 122], [60, 130], [10, 130], [2, 122], [2, 69]], 14);
      plateau([[103, 458], [117, 458], [119, 463], [116, 467], [104, 467], [101, 463]], 6);
      echelle(58, 129, 18); echelle(71, 203, 18); echelle(58, 291, 18); echelle(71, 365, 18);
      chemin([[58, 126], [58, 112], [52, 106], [48, 106]]); chemin([[58, 150], [70, 162], [70, 200]]); chemin([[71, 224], [58, 236], [58, 288]]); chemin([[58, 312], [70, 324], [70, 360]]); chemin([[71, 386], [62, 398], [62, 420]]);
      academie(21, 112); arbre(44, 78); arbre(55, 87); buisson(12, 74); buisson(42, 88);
      for (const [x, y] of [[90, 158], [104, 158], [118, 158], [97, 168], [111, 168], [90, 178], [104, 178], [118, 178], [97, 188], [111, 188]]) arbre(x, y);
      hutte(16, 240, "#e03c3c", "#a82830"); hutte(39, 236, "#3f8cf0", "#2c62b8"); ruban(12, 247, 30);
      px(12, 266, "#fbeebc", 34, 20); px(9, 269, "#fbeebc", 40, 14); px(14, 268, "#3f8cf0", 30, 16); px(11, 271, "#3f8cf0", 36, 10); px(17, 272, "#a9ccff", 6); px(30, 277, "#a9ccff", 6);
      immeuble(79, 344, 11, 26, "#9aa4bc", "#6a748c"); immeuble(91, 342, 12, 36, "#b9c2d4", "#8690a8", 1); immeuble(104, 342, 11, 25, "#8a94ae", "#5e6882"); immeuble(116, 344, 11, 32, "#a8b2c8", "#767f98", 1); barrage(85, 348, 26);
      volcan(32, 428, [22, 454, 15]); buisson(76, 148);
    },
  };
  /* ce qui bouge, à part du décor. stego, zombie : place, puis jusqu'où ils se promènent à gauche et à droite.
     nuages : place, largeur, vitesse en pixels par seconde, puis, s'il ne traverse pas tout l'écran, de combien il va et vient : aucun ne doit cacher un point */
  const VIE = { ordinateur: { fumee: [324, 45], oiseau: [92, 133], lave: [284, 50, 346, 116], mer: [303, 119], dino: [266, 66], stego: [279, 51, -9, 5], zombie: [345, 167, -3, 4], nuages: [[372, 34, 26, 4], [392, 39, 30, 5.5], [226, 32, 24, 4.5], [4, 204, 30, 3.5], [30, 106, 26, 3], [330, 222, 24, 5]] }, telephone: { fumee: [34, 389], oiseau: [95, 164], lave: [3, 394, 61, 466], mer: [22, 469], dino: [34, 435], stego: [53, 440, -14, 0], zombie: [117, 347, -3, 2], nuages: [[84, 48, 30, 4], [96, 384, 28, 2, 9], [100, 436, 24, 2.5, 8], [10, 172, 26, 2, 9], [88, 250, 28, 2.5, 9]] } };
  /* des bandes claires descendent dans la lave : on ne repeint que ses pixels, relevés une fois dans le décor */
  const laves = {}, COULEE = { "#f2521b": "#ff8f24", "#ff8f24": "#ffdf4a", "#ffdf4a": "#fff6b0" };
  const couler = (v, t) => {
    const [x0, y0, x1, y1] = v.lave, l = laves[v.lave] ||= (() => { const f = document.createElement("canvas"); f.width = W; f.height = H; const q = f.getContext("2d"), s = [sol, W, H]; commencer(q); g = 5; FONDS[v === VIE.telephone ? "telephone" : "ordinateur"](); commencer(s[0]);
      const d = q.getImageData(0, 0, W, H).data, r = []; for (let y = y0; y < y1; y++) for (let x = x0; x < x1; x++) { const i = (y * W + x) * 4, k = COULEE["#" + [0, 1, 2].map((n) => d[i + n].toString(16).padStart(2, "0")).join("")]; if (k) r.push([x, y, k]); } return r; })();
    for (const [x, y, k] of l) if (((y + [0, 1, 1, 2, 1][x % 5] - Math.floor(t * 8)) % 17 + 17) % 17 < 4) px(x, y, k);
  };
  /* la lave tombe dans la mer : des bouffées de vapeur montent et rétrécissent */
  const vapeur = ({ mer: [x, y] }, t) => objet(() => { for (let i = 0; i < 3; i++) { const p = (t / 2 + i / 3) % 1; if (p < .8) disque(x + [-7, 1, 7][i], y - Math.round(p * 7), Math.round(3 - p * 2.5), "#ffffff"); } });
  /* la fumée monte vers la droite : chaque bouffée grossit, puis s'efface */
  const bouffees = (x, y, t) => { for (let i = 0; i < 3; i++) { const p = (t / 6 + i / 3) % 1, r = Math.round(1 + Math.sin(Math.PI * Math.min(1, p * 1.1)) * 4), X = x + Math.round(p * 15), Y = y + 1 - Math.round(p * 20); if (r > 1) objet(() => { disque(X, Y, r, "#dfe8ff"); disque(X + r, Y - 1, r - 1, "#dfe8ff"); disque(X - 1, Y - 1, r - 1, "#ffffff"); disque(X + r - 1, Y - 2, Math.max(1, r - 2), "#ffffff"); }); } };
  /* ox : mer visible de chaque côté de la carte ; un nuage sort d'un bord et revient par l'autre */
  const nuages = (carte, t, ox) => { const W = TAILLES[carte][0]; for (const [x, y, l, v, va] of VIE[carte].nuages) { const debut = -ox - l, tour = W + 2 * ox + l; nuage(Math.round(va ? x + va * Math.sin(t * v / va) : debut + (x - debut + t * v) % tour), y, l); } };
  return {
    TAILLES, LETTRES, sait, ecrire,
    /* la mer et ses vagues ; ox : place de la carte sur une toile plus large */
    mer(ctx, ox, t = 0) { commencer(ctx); px(0, 0, "#2b5fe2", W, H); const d = ox % 14 - 14; for (let y = 26, r = 0; y < H; y += 7, r++) for (let x = d + (r % 2) * 7 + [0, 1, 2, 1][(Math.floor(t * 2) + r) % 4] * (t ? 1 : 0); x < W; x += 14) { px(x, y + 1, "#6f9dff"); px(x + 1, y, "#6f9dff", 2); px(x + 3, y + 1, "#6f9dff"); } },
    fond(ctx, carte) { commencer(ctx); g = 5; FONDS[carte](); },
    /* eclaire : sous la souris, un anneau jaune */
    point(ctx, quoi, x, y, ouvert, eclaire) { commencer(ctx); if (eclaire) { disque(x, y, 11, NOIR); disque(x, y, 10, "#ffdf4a"); } point(quoi, x, y, ouvert); },
    nuages(ctx, carte, t, ox = 0) { commencer(ctx); nuages(carte, t, ox); },
    /* ce qui bouge ; t en secondes, 0 : image fixe (animations réduites) */
    vie(ctx, carte, t = 0, ox = 0) {
      commencer(ctx); const v = VIE[carte];
      if (t) { couler(v, t); vapeur(v, t); bouffees(...v.fumee, t); } else fumee(...v.fumee);
      dino(v.dino, t); stego(v.stego, t); zombie(v.zombie, t); nuages(carte, t, ox);
      oiseau(...v.oiseau, t && [0, 2, 0, -2][Math.floor(t * 4) % 4]);
    },
    pion(ctx, x, y, pas, sens) { commencer(ctx); pion(x, y, pas, sens); },
  };
})();
