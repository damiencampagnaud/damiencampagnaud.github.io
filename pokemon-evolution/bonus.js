/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/pokemon-evolution/ */
/* Bonus de Pokémon Évolution, « À table, Roucarnage ! » : l'élève est le prédateur, et c'est lui qui fait évoluer les Chenipan.
   Quatre parties : les règles (sans toucher à la page), les forêts en pixels, la courbe de fin, l'écran du jeu.
   Les textes sont dans contenu.js (page « bonus »). Trois petites images : les sprites de Pokémon Émeraude (images/bonus-*.png).
   Les records restent dans le navigateur (clé « pokemon-evolution-bonus ») : rien n'est envoyé.
   Essais automatiques : outils/pokemon/essai-bonus.mjs, à relancer après chaque retouche. */
"use strict";
const BONUS = (() => {
const alea = (a, b) => a + Math.random() * (b - a), ent = (n) => Math.floor(Math.random() * n), parmi = (l) => l[ent(l.length)];
const melange = (l) => { l = [...l]; for (let i = l.length; i-- > 1;) { const j = ent(i + 1); [l[i], l[j]] = [l[j], l[i]]; } return l; };

/* ========== 1. LES RÈGLES ==========
   Une couleur s'écrit 1 (vert) ou 0 (brun). Réglages mis au point avec Damien : voir a-valider/pokemon-bonus-conception.md.
   places : Chenipan à chaque génération ; faim : à attraper ; cycle : générations avant que la forêt change, puis autant après ;
   temps : secondes au départ selon le mode, une de moins à chaque génération, jamais moins que « plancher » ; vide : secondes perdues par clic à côté ;
   risque, rescapes : la tempête, en 2nde ; feuilles : posées sur chaque Chenipan, selon le mode. */
const REGLES = { places: 24, faim: 12, coeurs: 3, cycle: 5, temps: { normal: 18, facile: 28 }, plancher: { normal: 10, facile: 20 }, vide: 2, risque: .25, rescapes: 4, feuilles: { normal: 3, facile: 2 },
  points: { chenipan: 10, seconde: 10, coeur: 100 }, // mêmes points pour tous les Chenipan : sinon le score ferait choisir une couleur
  rangs: [[0, "Roucool"], [1000, "Roucoups"], [1800, "Roucarnage"]] };
const TAILLES = [.62, .8, 1, 1.25];
const duree = (gen, mode) => Math.max(REGLES.plancher[mode], REGLES.temps[mode] - (gen - 1));

/* chaque survivant a le même nombre de petits de sa couleur ; il n'y a que 24 places ; un petit, tiré au sort, change par mutation */
function pondre(couleurs) {
  const n = Math.ceil(REGLES.places / couleurs.length), petits = melange(couleurs.flatMap((c) => Array(n).fill(c))).slice(0, REGLES.places);
  petits[ent(petits.length)] ^= 1; return petits;
}

/* etat : « chasse », puis « ponte » entre deux générations, et à la fin « finie » (10 générations) ou « perdue » (trois repas manqués).
   histoire : une ligne par génération, pour la courbe ; manges et emportes : [bruns, verts]. */
function creerPartie(mode, orages) {
  const departVert = Math.random() < .5, milieu = (gen) => (gen <= REGLES.cycle) === departVert;
  const p = { mode, gen: 0, derniere: REGLES.cycle * 2, coeurs: REGLES.coeurs, prises: 0, secondes: 0, histoire: [], betes: [], etat: "ponte", rate: false, orage: false,
    get change() { return milieu(p.gen + 1) !== p.vert; }, // la forêt change-t-elle à la génération suivante ?
    get score() { return p.prises * REGLES.points.chenipan + p.secondes * REGLES.points.seconde + (p.etat === "finie" ? p.coeurs * REGLES.points.coeur : 0); },
    naitre() { // la génération suivante
      const couleurs = p.gen ? pondre(p.betes.map((b) => b.c)) : melange([...Array(REGLES.places).keys()].map((i) => i % 2)); p.gen++;
      p.vert = milieu(p.gen); p.betes = couleurs.map((c) => ({ c, t: parmi(TAILLES) })); p.total = p.reste = duree(p.gen, mode); p.manges = 0; p.orage = false; p.etat = "chasse";
      p.histoire.push({ verts: couleurs.filter(Boolean).length, vert: p.vert, manges: [0, 0], emportes: [0, 0], tempete: false });
    },
    manger(b) { p.betes.splice(p.betes.indexOf(b), 1); p.manges++; p.prises++; p.histoire.at(-1).manges[b.c]++; if (p.manges === REGLES.faim) clore(); },
    rater() { p.tic(REGLES.vide); },
    tic(s) { p.reste = Math.max(0, p.reste - s); if (!p.reste) clore(); },
    emporter() { // la tempête ne regarde pas la couleur
      const reste = melange(p.betes).slice(0, REGLES.rescapes), h = p.histoire.at(-1); for (const b of p.betes) if (!reste.includes(b)) h.emportes[b.c]++; p.betes = reste; h.tempete = true; } };
  function clore() {
    p.rate = p.manges < REGLES.faim; if (p.rate) p.coeurs--; else p.secondes += Math.ceil(p.reste);
    p.etat = !p.coeurs ? "perdue" : p.gen === p.derniere ? "finie" : "ponte";
    p.orage = orages && p.etat === "ponte" && p.gen > 1 && !p.change && Math.random() < REGLES.risque;
  }
  p.naitre(); return p;
}

/* ========== 2. LES FORÊTS ==========
   Décor calculé en 640 × 360 gros pixels, redessiné à chaque génération. HAUT : la place de la barre, en haut. */
const L = 640, H = 360, HAUT = 58;
/* Forêts vertes (1) et brunes (0). Chaque forêt garde des teintes proches du Chenipan qui s'y cache (les premières de « feuilles »), plus les siennes.
   Mises au point avec Damien, mesures à l'appui : ne pas changer les brunes, ni assombrir les vertes (les bruns s'y fondraient). */
const FORETS = {
  1: [
    { ombre: 30, touffe: .4, trait: .2, clair: "#eeee7b", sol: ["#6ca436", "#72ac3a"], feuilles: ["#73ac31", "#9cd54a", "#92ca43", "#79af40", "#aadc5b"], autres: ["#d5cd62", "#7c9c3c"], bois: ["#a8a488", "#c2bc9c"], fleurs: ["#ee7b31", "#f8f0a0", "#d84c40"] },      // clairière
    { ombre: 30, touffe: .4, trait: .2, clair: "#e4ea88", sol: ["#60a64c", "#67b050"], feuilles: ["#73ac31", "#7cbf54", "#70b965", "#9cd54a", "#8fce55"], autres: ["#6cbc9c", "#b4d484"], bois: ["#7c9078", "#98a88c"], fleurs: ["#ee7b31", "#e4f0cc", "#c084d0"] },      // sous-bois
    { ombre: 30, touffe: .4, trait: .2, clair: "#eeee7b", sol: ["#8aa037", "#94aa3b"], feuilles: ["#73ac31", "#9cd54a", "#b2c749", "#c0ce55", "#9cbf43"], autres: ["#eeee7b", "#a0a040"], bois: ["#b4a880", "#cabf98"], fleurs: ["#f0c040", "#ee7b31", "#f8f0a0"] }],     // fougères au soleil
  0: [
    { ombre: 95, touffe: .6, trait: .36, clair: "#a6873d", sol: ["#3a281c", "#483222"], feuilles: ["#815534", "#624128", "#af7347", "#734c2e", "#9a6840"], autres: ["#a6873d", "#6a5040"], bois: ["#4a3a32", "#66503f"], fleurs: ["#c54141", "#e8d8a0", "#ee7b31"] },      // feuilles mortes
    { ombre: 95, touffe: .6, trait: .36, clair: "#c7823d", sol: ["#4a2618", "#5a301c"], feuilles: ["#815534", "#a8552c", "#c06c30", "#624128", "#c7823d"], autres: ["#e0a848", "#8a3a24"], bois: ["#3e302a", "#5a4638"], fleurs: ["#d84830", "#f0c860", "#ee7b31"] },      // automne roux
    { ombre: 95, touffe: .6, trait: .3, clair: "#a6873d", sol: ["#4f4434", "#5e5240"], feuilles: ["#815534", "#624128", "#94805c", "#a8946c", "#734c2e"], autres: ["#a6873d", "#57564a"], bois: ["#46403a", "#686054"], fleurs: ["#c54141", "#ee7b31", "#d8c890"] }] };   // bois sec
const teinte = (h, a = 255) => (a << 24 | parseInt(h.slice(5, 7), 16) << 16 | parseInt(h.slice(3, 5), 16) << 8 | parseInt(h.slice(1, 3), 16)) >>> 0;
const sombre = (h, f) => "#" + [1, 3, 5].map((i) => Math.round(parseInt(h.slice(i, i + 2), 16) * f).toString(16).padStart(2, "0")).join("");
/* une couche : des points écrits directement, bien plus vite que des rectangles */
function couche() {
  const c = document.createElement("canvas"); c.width = L; c.height = H; const x = c.getContext("2d"), d = x.createImageData(L, H), p = new Uint32Array(d.data.buffer);
  return { c, p, mettre(a, b, t) { a |= 0; b |= 0; if (a >= 0 && a < L && b >= 0 && b < H) p[b * L + a] = t; }, finir() { x.putImageData(d, 0, 0); return c; } };
}
/* une forme pleine avec son bord : bord(u) donne la demi-largeur le long de la feuille, de u = -1 à 1 */
function forme(k, x, y, long, large, angle, bord, coul, lisere, nervure) {
  const co = Math.cos(angle), si = Math.sin(angle), r = Math.ceil(Math.max(long, large)) + 1, f = teinte(coul), s = teinte(lisere), n = nervure && teinte(nervure), cl = teinte(sombre(coul, .86));
  for (let j = -r; j <= r; j++) for (let i = -r; i <= r; i++) {
    const u = (i * co + j * si) / long, v = (j * co - i * si) / large; if (u < -1 || u > 1) continue;
    const e = bord(u) - Math.abs(v); if (e < 0) continue;
    k.mettre(x + i, y + j, e < 1.1 / large || Math.abs(u) > 1 - .8 / long ? s : n && Math.abs(v) < .55 / large ? n : v > 0 ? cl : f);
  }
}
const OVALE = (u) => 1 - u * u, LANCE = (u) => (1 - Math.abs(u)) * 1.05, ROND = (u) => Math.sqrt(1 - u * u), CHENE = (u) => (1 - u * u) * (.72 + .28 * Math.cos(u * 11)), TRONC = () => 1;
const feuille = (k, m, x, y, g = 1) => { const h = Math.random(), c = h < .76 ? parmi(m.feuilles) : h < .9 ? parmi(m.autres) : m.clair, t = parmi([[10, 4.5, OVALE], [14, 4, LANCE], [7, 6, ROND], [13, 7, CHENE], [17, 2.6, LANCE]]), z = g * alea(.75, 1.25); forme(k, x, y, t[0] * z, t[1] * z, alea(0, 6.3), t[2], c, sombre(c, m.trait), sombre(c, .6)); };
function fougere(k, m, x, y) { let a = alea(0, 6.3); const c = parmi(m.feuilles), tour = alea(-.05, .05); for (let i = 0; i < 17; i++) { const l = (17 - i) * .62 + 2; for (const s of [-1, 1]) forme(k, x + Math.cos(a + s * 1.15) * l, y + Math.sin(a + s * 1.15) * l, l, 1.9, a + s * 1.15, OVALE, c, sombre(c, m.trait + .06)); k.mettre(x, y, teinte(sombre(c, .5))); x += Math.cos(a) * 3.6; y += Math.sin(a) * 3.6; a += tour; } }
function branche(k, m, x, y) { const a = alea(-.6, .6) + (Math.random() < .25 ? 1.5 : 0), l = alea(45, 110), e = alea(5, 11), c = parmi(m.bois); forme(k, x, y, l, e, a, TRONC, c, sombre(c, .45)); for (let i = 0; i < l * 1.3; i++) { const u = alea(-l, l) * .94, v = alea(-e, e) * .7, n = ent(7); for (let q = 0; q < n; q++) k.mettre(x + Math.cos(a) * (u + q) - Math.sin(a) * v, y + Math.sin(a) * (u + q) + Math.cos(a) * v, teinte(sombre(c, .7))); } }
/* crosse de fougère : tige segmentée au ventre clair, tête ronde, parfois une touffe rousse : l'allure d'un Chenipan dressé */
function crosse(k, m, x, y) {
  const c = parmi(m.feuilles.slice(0, 3)), b = sombre(c, m.trait), s = parmi([-1, 1]), z = alea(.7, 1.15);
  for (let i = 0; i < 5; i++) { const a = x + s * Math.sin(i * .6) * 3 * z, e = y + (14 - i * 5) * z; forme(k, a, e, 4.6 * z, 4 * z, 0, ROND, c, b); forme(k, a + s * 1.6 * z, e, 2.2 * z, 1.8 * z, 0, ROND, m.clair, sombre(m.clair, .6)); }
  forme(k, x - s * 3 * z, y - 12 * z, 7.5 * z, 7.5 * z, 0, ROND, c, b); forme(k, x - s * 3.5 * z, y - 12 * z, 3 * z, 3 * z, 0, ROND, sombre(c, .4), b);
  if (Math.random() < m.touffe) for (const q of [-1, 1]) forme(k, x + (q * 3.5 - s * 3) * z, y - 20 * z, 4.5 * z, 1.8 * z, q * .7, OVALE, "#ee7b31", "#7a2c1c");
}
const fleur = (k, m, x, y) => { const c = parmi(m.fleurs), z = alea(.8, 1.3); for (let i = 0; i < 5; i++) forme(k, x + Math.cos(i * 1.26) * 3.4 * z, y + Math.sin(i * 1.26) * 3.4 * z, 2.9 * z, 2.3 * z, i * 1.26, ROND, c, sombre(c, .5)); forme(k, x, y, 2 * z, 2 * z, 0, ROND, "#f8e890", "#705020"); };
const baies = (k, m, x, y) => { for (let i = 0; i < 4; i++) { const a = x + alea(-7, 7), b = y + alea(-6, 6), c = Math.random() < .5 ? "#282430" : "#c84838"; forme(k, a, b, 3.2, 3.2, 0, ROND, c, "#181418"); k.mettre(a - 1, b - 1, teinte("#fff6e0")); } };
const champignon = (k, m, x, y) => { const c = parmi(m.fleurs), z = alea(.8, 1.4); forme(k, x, y + 5 * z, 5 * z, 2.5 * z, 1.57, TRONC, "#e8dcb4", "#5a4a34"); forme(k, x, y, 8 * z, 5 * z, 0, ROND, c, sombre(c, .4)); for (const q of [-4, 0, 4]) forme(k, x + q * z, y - 1, 1.5, 1.5, 0, ROND, "#fff6e0", "#fff6e0"); };
const pierre = (k, m, x, y) => { const c = parmi(["#7c7c74", "#94907e", "#62665e"]); forme(k, x, y, alea(8, 18), alea(6, 11), alea(-.3, .3), ROND, c, sombre(c, .5)); };
const fois = (n, f) => { for (let i = 0; i < n; i++) f(alea(-8, L + 8), alea(HAUT - 8, H + 8)); };

function fond(m) {
  const k = couche(), vagues = Array.from({ length: 4 }, () => [alea(.008, .03), alea(.01, .035), alea(0, 6)]), s = m.sol.map((c) => teinte(c));
  for (let b = 0; b < H; b++) for (let a = 0; a < L; a++) k.p[b * L + a] = s[vagues.reduce((t, [p, q, r]) => t + Math.sin(a * p + b * q + r), 0) + ((a + b) % 2) * .35 > 0 ? 0 : 1];
  const f = (x, y) => feuille(k, m, x, y);
  fois(620, f); fois(5, (x, y) => branche(k, m, x, y)); fois(9, (x, y) => pierre(k, m, x, y)); fois(26, (x, y) => fougere(k, m, x, y)); fois(520, f);
  fois(4, (x, y) => branche(k, m, x, y)); fois(34, (x, y) => crosse(k, m, x, y)); fois(20, (x, y) => fleur(k, m, x, y)); fois(12, (x, y) => champignon(k, m, x, y)); fois(18, (x, y) => baies(k, m, x, y)); fois(230, f);
  return k.finir();
}
/* par-dessus les Chenipan : feuilles qui en cachent un morceau, et taches d'ombre */
function dessus(m, betes, camo) {
  const k = couche(), v = [alea(.02, .03), alea(.025, .035), alea(.035, .05), alea(0, 6), alea(0, 6)];
  for (let b = HAUT; b < H; b++) for (let a = 0; a < L; a++) { const t = Math.sin(a * v[0] + b * .018 + v[3]) + Math.sin(b * v[1] - a * .012 + v[4]) + Math.sin(a * v[2] + b * v[2]) * .7; if (t > .9) k.p[b * L + a] = teinte("#0c1410", t > 1.6 ? m.ombre : m.ombre * .63); }
  for (const z of betes) for (let i = 0; i < camo; i++) feuille(k, m, z.x + alea(-15, 15) * z.t, z.y + alea(-4, 18) * z.t, .9);
  fois(40, (x, y) => feuille(k, m, x, y, .9)); return k.finir();
}

/* ---------- les sprites ---------- */
const image1 = (nom) => new Promise((ok, non) => { const i = new Image(); i.onload = () => ok(i); i.onerror = non; i.src = `images/bonus-${nom}.png`; });
/* enlève le vide autour du sprite ; « brun » refait les teintes vertes en brun foncé, la clarté change aussi (élèves daltoniens) */
function sprite(img, brun) {
  const c = document.createElement("canvas"); c.width = img.width; c.height = img.height; const x = c.getContext("2d", { willReadFrequently: true }); x.drawImage(img, 0, 0);
  const d = x.getImageData(0, 0, c.width, c.height), p = d.data; let g = 99, h = 99, r = 0, b = 0;
  for (let i = 0; i < p.length; i += 4) { if (!p[i + 3]) continue; const a = i / 4 % c.width, e = Math.floor(i / 4 / c.width); g = Math.min(g, a); r = Math.max(r, a); h = Math.min(h, e); b = Math.max(b, e);
    if (brun) { const [R, V, B] = [p[i], p[i + 1], p[i + 2]], l = (R + V + B) / 765; if (V >= R) { p[i] = 235 * l * .95; p[i + 1] = 155 * l * .95; p[i + 2] = 95 * l * .95; } else if (R - B > 25 && V > R * .7) { p[i] = R * .78; p[i + 1] = V * .66; p[i + 2] = B * .62; } } }
  x.putImageData(d, 0, 0); const n = document.createElement("canvas"); n.width = r - g + 1; n.height = b - h + 1; n.getContext("2d").drawImage(c, -g, -h); return n;
}
let S = null;
const charger = async () => { if (S) return; const [c, p, r] = await Promise.all(["chenipan", "papilusion", "roucarnage"].map(image1)); S = { chenipan: [sprite(c, true), sprite(c)], papilusion: sprite(p), roucarnage: sprite(r) }; };

/* ========== 3. LA COURBE DE FIN ==========
   Deux vues sur les mêmes axes : le nombre de verts et de bruns, ou chaque Chenipan
   (rond = vert, carré = brun ; plein = survivant, barré = mangé, vide = emporté par la tempête). */
const C = { l: 720, h: 210, g: 34, d: 76, b: 28, haut: 24, vert: "#8fce55", brun: "#c98550", encre: "#f4f1e6" };
const pasDe = (n) => (C.l - C.g - C.d - 36) / Math.max(1, n - 1), abscisse = (i, n) => C.g + 18 + i * pasDe(n);
function individus(p, cx) {
  const pas = (C.h - C.b - C.haut) / (REGLES.places / 2), suite = (c, n) => [...Array(n - p.manges[c] - p.emportes[c]).fill("vit"), ...Array(p.emportes[c]).fill("emporte"), ...Array(p.manges[c]).fill("mange")].map((e) => [c, e]);
  return [...suite(1, p.verts), ...suite(0, REGLES.places - p.verts).reverse()].map(([c, e], i) => {
    const x = cx + (i % 2 ? 7 : -7), y = C.h - C.b - pas * (Math.floor(i / 2) + .5), t = c ? C.vert : C.brun, q = `fill="${e === "vit" ? t : "#14181c"}" stroke="${t}" stroke-width="1.5"`;
    return (c ? `<circle cx="${x}" cy="${y}" r="4.6" ${q}/>` : `<rect x="${x - 4.3}" y="${y - 4.3}" width="8.6" height="8.6" ${q}/>`) + (e === "mange" ? `<path d="M${x - 3} ${y - 3}l6 6m0 -6l-6 6" stroke="${t}" stroke-width="1.5"/>` : "");
  }).join("");
}
function courbe(G, detail, s) {
  const { l, h, g, d, b, haut } = C, N = REGLES.places, fin = G.length - 1, pas = pasDe(G.length), X = (i) => abscisse(i, G.length), Y = (n) => haut + (h - b - haut) * (1 - n / N);
  const ligne = (f) => G.map((p, i) => `${i ? "L" : "M"}${X(i).toFixed(1)} ${Y(f(p)).toFixed(1)}`).join("");
  const bandes = G.map((p, i) => { const a = i ? X(i) - pas / 2 : g, z = i < fin ? X(i) + pas / 2 : l - d; return `<rect x="${a}" y="${haut}" width="${z - a + .5}" height="${h - b - haut}" fill="${p.vert ? "#223a1c" : "#3d2a1d"}"/>`; }).join("");
  const debuts = [...G.keys()].filter((i) => !i || G[i - 1].vert !== G[i].vert), noms = debuts.map((i, k) => ((debuts[k + 1] ?? fin) - i) * pas > 95 ? `<text x="${i ? X(i) - pas / 2 : g}" y="15">${G[i].vert ? s.foretVerte : s.foretBrune}</text>` : "").join("");
  let yv = Y(G[fin].verts), yb = Y(N - G[fin].verts); if (Math.abs(yv - yb) < 18) { const m = (yv + yb) / 2, e = yv <= yb ? -9 : 9; yv = m + e; yb = m - e; } // les deux noms ne se touchent jamais
  if (detail) { yv = h - b - 12; yb = haut + 10; } // les verts sont empilés en bas, les bruns en haut
  return `<svg viewBox="0 0 ${l} ${h}" font-family="Roboto" font-size="14" fill="#cfd3d0" role="img" aria-label="${s.legende}">${bandes}
  ${[0, N / 2, N].map((n) => `<line x1="${g}" x2="${l - d}" y1="${Y(n)}" y2="${Y(n)}" stroke="#ffffff22"/><text x="${g - 7}" y="${Y(n) + 5}" text-anchor="end">${n}</text>`).join("")}${noms}
  ${G.map((p, i) => `<text x="${X(i)}" y="${h - 11}" text-anchor="middle">${i + 1}</text>`).join("")}
  ${G.map((p, i) => p.tempete ? `<line x1="${X(i) + pas / 2}" x2="${X(i) + pas / 2}" y1="${haut}" y2="${h - b}" stroke="${C.encre}" stroke-dasharray="2 4"/>${detail ? "" : `<text x="${X(i) + pas / 2}" y="${h - b - 6}" text-anchor="middle" fill="${C.encre}">${s.orage}</text>`}` : "").join("")}
  ${detail ? G.map((p, i) => individus(p, X(i))).join("") : `<path d="${ligne((p) => N - p.verts)}" fill="none" stroke="${C.brun}" stroke-width="3" stroke-dasharray="8 4"/><path d="${ligne((p) => p.verts)}" fill="none" stroke="${C.vert}" stroke-width="3"/>`}
  <text x="${l - d + 8}" y="${yv + 5}" fill="${C.encre}" font-weight="700">${s.verts}</text><text x="${l - d + 8}" y="${yb + 5}" fill="${C.encre}" font-weight="700">${s.bruns}</text>
  <line class="b-repere" y1="${haut}" y2="${h - b}" stroke="${C.encre}" visibility="hidden"/></svg>`;
}

/* ========== 4. L'ÉCRAN DU JEU ========== */
/* cinq records au plus par mode ; un pseudo n'y apparaît qu'une fois, avec son meilleur score */
const RECORDS = {
  cle: "pokemon-evolution-bonus",
  tout() { try { const t = JSON.parse(localStorage.getItem(this.cle)); return t && typeof t === "object" ? t : {}; } catch { return {}; } },
  lire(mode) { const l = this.tout()[mode]; return Array.isArray(l) ? l.filter((r) => typeof r?.nom === "string" && Number.isFinite(r.score)).slice(0, 5) : []; },
  ecrire(mode, l) { try { localStorage.setItem(this.cle, JSON.stringify({ ...this.tout(), [mode]: l })); } catch { /* stockage indisponible */ } },
  ajouter(mode, nom, score) { if (!score) return; const l = this.lire(mode), deja = l.find((r) => r.nom === nom); if (deja) deja.score = Math.max(deja.score, score); else l.push({ nom, score }); this.ecrire(mode, l.sort((a, b) => b.score - a.score).slice(0, 5)); },
  renommer(avant, apres) { for (const mode of ["normal", "facile"]) { const l = this.lire(mode), r = l.find((x) => x.nom === avant); if (r) { r.nom = apres; this.ecrire(mode, l); } } },
};
let pseudo = "", mode = "normal", enCours = null; // gardés d'une visite à l'autre, tant que la page reste ouverte

/* boite : la page ; s : ses textes ; orages : vrai en 2nde ; calme() : animations coupées ; son(nom) : voir SONS dans app.js. Rend { pause, arreter } */
function ouvrir(boite, s, { orages, calme, son }) {
  boite.innerHTML = `<canvas width="1280" height="720" role="img" aria-label="${s.image}"></canvas><div class="b-barre" hidden><span class="b-gen"></span><span class="b-coeurs"></span><span class="b-faim"></span><span class="b-points"></span><span class="b-temps"></span><button type="button" class="bouton" data-b="pause">${s.pause}</button><i class="b-jauge"></i></div><p class="b-annonce" role="status" hidden></p><section class="b-menu" hidden></section>`;
  const q = (c) => boite.querySelector(c), canvas = q("canvas"), x = canvas.getContext("2d"), menu = q(".b-menu"), ecris = (t, v) => t.replace(/\{(\w+)\}/g, (_, k) => v[k]), pluriel = (n, mots) => `${n} ${mots[+(n > 1)]}`;
  let p = null, foret = null, fond1 = null, avant = null, fondu = 1, voile = null, papillons = null, oiseau = null, croix = [], gains = [], etapes = [], attente = 0, tour = 0, heure = 0, enPause = false, detail = false;
  const tirerPseudo = () => { const ancien = pseudo; do pseudo = parmi(s.pseudos) + " " + (10 + ent(89)); while (pseudo === ancien); };
  if (!pseudo) tirerPseudo();

  /* ---------- le décor et les Chenipan ---------- */
  function planter(vert) { avant = fond1; foret = parmi(FORETS[+vert].filter((f) => f !== foret)); fond1 = fond(foret); voile = null; }
  function placer() { // une grille de 8 × 4 cases, avec du jeu
    const places = melange([...Array(32).keys()]);
    p.betes.forEach((b, i) => Object.assign(b, { a: alea(-.6, .6), x: 40 + (places[i] % 8) * 80 + alea(-17, 17), y: HAUT + 40 + Math.floor(places[i] / 8) * 72 + alea(-10, 10), dos: Math.random() < .5, bouge: alea(3, 11) }));
    voile = dessus(foret, p.betes, REGLES.feuilles[p.mode]);
  }

  /* ---------- déroulement ---------- */
  const dire = (t) => { const a = q(".b-annonce"); a.hidden = !t; a.innerHTML = t; };
  const ecrire = (c, t) => { const e = q(c); if (e.textContent !== t) e.textContent = t; };
  function barre() {
    ecrire(".b-gen", `${s.generation} ${p.gen}/${p.derniere}`); ecrire(".b-coeurs", "♥".repeat(p.coeurs) + "♡".repeat(REGLES.coeurs - p.coeurs)); ecrire(".b-faim", `${s.manges} ${p.manges}/${REGLES.faim}`);
    ecrire(".b-points", `${s.score} ${p.score}`); ecrire(".b-temps", Math.ceil(p.reste) + " s"); const j = q(".b-jauge"); j.style.transform = `scaleX(${p.reste / p.total})`; j.classList.toggle("urgent", p.reste < 5);
  }
  function commencer() {
    p = creerPartie(mode, orages); oiseau = papillons = null; croix = []; gains = []; etapes = []; fondu = 1; planter(p.vert); placer();
    menu.hidden = true; q(".b-barre").hidden = false; dire(""); barre(); son("depart"); tourner();
  }
  const suivant = () => { const [ms, f] = etapes.shift(); attente = ms; f(); };
  function apresRepas() { // ce qui s'enchaîne entre deux générations : [secondes, action]
    barre(); son(p.rate ? "manque" : p.etat === "finie" ? "fin" : "repas"); const fini = [0, bilan];
    if (p.etat === "perdue") etapes = [[2.4, () => dire(s.perdue)], fini];
    else if (p.etat === "finie") etapes = [[2, () => dire(p.rate ? s.dernierManque : s.repu)], fini];
    else {
      const change = p.change, vert = change ? !p.vert : p.vert; etapes = [];
      if (p.rate) etapes.push([1.8, () => dire(ecris(s.manque, { n: p.manges, faim: REGLES.faim }))]);
      if (p.orage) etapes.push([2.6, () => { p.emporter(); son("tempete"); dire(s.tempete); }]);
      etapes.push([2.4, () => { papillons = 0; dire(s.ponte); }]);
      etapes.push([change ? 3 : .9, () => { papillons = null; fondu = calme() ? 1 : 0; planter(vert); if (change) son("foret"); dire(!change ? "" : vert ? s.pluie : s.secheresse); p.naitre(); p.etat = "ponte"; }]); // les petits sont là, mais on ne chasse pas encore
      etapes.push([0, () => { dire(""); placer(); p.etat = "chasse"; barre(); }]);
    }
    suivant();
  }
  function viser(e) {
    if (e.button || !p || p.etat !== "chasse" || enPause) return;
    const r = PIVOT.boite(canvas), [px, py] = PIVOT.point(e), a = (px - r.left) / r.width * L, b = (py - r.top) / r.height * H; if (b < HAUT) return; // la barre n'est pas la forêt
    const marge = e.pointerType === "touch" ? 9 : 3, loin = (z) => Math.hypot(z.x - a, z.y - b), proie = p.betes.filter((z) => loin(z) < 17 * z.t + marge).sort((u, v) => loin(u) - loin(v))[0];
    oiseau = { x: a, y: b, t: 0, proie, dos: a < L / 2 };
    if (proie) { p.manger(proie); gains.push({ x: a, y: b - 14, t: 0 }); son("prise"); } else { p.rater(); croix.push({ x: a, y: b, t: 0 }); son("vide"); }
    if (p.etat === "chasse") barre(); else apresRepas();
  }

  /* ---------- image par image ---------- */
  function sprite1(im, a, b, t, angle = 0, dos = false, lx = 1, ly = 1) { x.save(); x.translate(a, b); x.rotate(angle); x.scale((dos ? -1 : 1) * t * lx, t * ly); x.drawImage(im, -im.width / 2, -im.height / 2); x.restore(); }
  function peindre(dt) {
    const fixe = calme(), vol = papillons !== null; x.setTransform(2, 0, 0, 2, 0, 0); x.imageSmoothingEnabled = false; x.drawImage(fond1, 0, 0);
    if (fondu < 1) { fondu += dt / (attente > 1 ? 1.6 : .6); if (avant && fondu < 1) { x.globalAlpha = 1 - fondu; x.drawImage(avant, 0, 0); x.globalAlpha = 1; } }
    if (voile && p) {
      if (!vol) for (const b of p.betes) { b.bouge -= dt; if (b.bouge < -.8) b.bouge = alea(5, 13); const o = b.bouge < 0 && !fixe ? Math.abs(Math.sin(b.bouge * 7.85)) : 0; sprite1(S.chenipan[b.c], b.x, b.y, b.t, b.a, b.dos, 1 + o * .07, 1 - o * .09); } // il se tasse et se redresse
      x.drawImage(voile, 0, 0);
      if (vol) { papillons += dt; for (const b of p.betes) { const t = fixe ? 0 : Math.max(0, papillons - .5); sprite1(S.papilusion, b.x + (Math.sin(t * 4 + b.x) - Math.sin(b.x)) * 12, b.y - t * t * 110, .85, 0, b.dos, fixe ? 1 : .62 + .38 * Math.cos(papillons * 22 + b.x)); } }
    }
    x.strokeStyle = "#ff6a5a"; x.lineWidth = 4; for (const e of croix) { e.t += dt; x.beginPath(); x.moveTo(e.x - 8, e.y - 8); x.lineTo(e.x + 8, e.y + 8); x.moveTo(e.x + 8, e.y - 8); x.lineTo(e.x - 8, e.y + 8); x.stroke(); } croix = croix.filter((e) => e.t < .45);
    if (oiseau && (oiseau.t += dt) < .5) { const o = oiseau, h = fixe ? 0 : Math.max(0, o.t - .1), a = o.x + (o.dos ? 1 : -1) * h * 300, b = o.y - h * 700; if (o.proie) sprite1(S.chenipan[o.proie.c], a, b + 8, o.proie.t, 0, o.dos); sprite1(S.roucarnage, a, b - 22, 1.25, 0, o.dos, 1, fixe ? 1 : 1 + .12 * Math.sin(o.t * 30)); }
    x.font = "700 15px Roboto"; x.textAlign = "center"; x.strokeStyle = "#14181c"; x.fillStyle = "#ffd34d";
    for (const g of gains) { g.t += dt; const y = g.y - (fixe ? 0 : g.t * 26), t = "+" + REGLES.points.chenipan; x.strokeText(t, g.x, y); x.fillText(t, g.x, y); } gains = gains.filter((g) => g.t < .6);
  }
  const tourner = () => { cancelAnimationFrame(tour); heure = performance.now(); tour = requestAnimationFrame(image); };
  function image(h) {
    const dt = Math.max(0, Math.min(.1, (h - heure) / 1000)); heure = h;
    if (p.etat === "chasse" && !etapes.length) { p.tic(dt); if (p.etat === "chasse") barre(); else apresRepas(); }
    else if ((attente -= dt) <= 0) while (etapes.length && attente <= 0) suivant();
    if (!menu.hidden) return; // la partie vient de finir
    peindre(dt); tour = requestAnimationFrame(image);
  }

  /* ---------- les panneaux : accueil, pause, bilan ---------- */
  const retour = `<button type="button" class="bouton" data-vers="${s.precedent}">${s.retour}</button>`;
  const etiquette = () => `<span class="b-mode ${mode}">${s.modes[mode]}</span>`; // le mode est toujours écrit à côté d'un score
  const tableau = () => { const l = RECORDS.lire(mode); return `<h2>${s.records}${etiquette()}</h2>${l.length ? "<ol>" + l.map((r) => `<li${r.nom === pseudo ? ' class="moi"' : ""}><span></span><b>${r.score}</b></li>`).join("") + "</ol>" : `<p>${s.aucun}</p>`}<p class="b-pseudo">${s.pseudo} <b></b><button type="button" data-b="pseudo">${s.changer}</button></p>`; };
  function nommer() { const l = RECORDS.lire(mode); q(".b-records").innerHTML = tableau(); boite.querySelectorAll(".b-records li span").forEach((e, i) => { e.textContent = l[i].nom; }); q(".b-pseudo b").textContent = pseudo; } // les pseudos sont écrits comme du texte, jamais comme du code
  function panneau(html, cls, cible) { cancelAnimationFrame(tour); menu.className = "b-menu " + cls; menu.innerHTML = html; menu.hidden = false; menu.querySelector(cible).focus({ preventScroll: true }); }
  const choixMode = () => menu.querySelectorAll("[data-mode]").forEach((b) => b.setAttribute("aria-pressed", b.dataset.mode === mode));
  function accueil() {
    p = null; voile = null; fondu = 1; enPause = false; planter(true); peindre(0); q(".b-barre").hidden = true; dire("");
    panneau(`<div><h1>${s.titre}</h1><p>${s.regle}</p><div class="b-rang">${["normal", "facile"].map((m) => `<button type="button" class="bouton" data-mode="${m}">${s.boutons[m]}</button>`).join("")}</div><button type="button" class="bouton fort b-grand" data-b="commencer">${s.lancer}</button>${retour}</div><aside class="b-records"></aside>`, "double", "[data-b=commencer]");
    choixMode(); nommer();
  }
  function pause() { // le temps s'arrête, et le panneau cache la forêt
    if (!p || enPause || !menu.hidden) return; enPause = true;
    panneau(`<h1>${s.pause}</h1><p>${s.attend}</p><button type="button" class="bouton fort b-grand" data-b="reprendre">${s.reprendre}</button><div class="b-rang"><button type="button" class="bouton" data-b="accueil">${s.debut}</button><button type="button" class="bouton" data-vers="${s.precedent}">${s.quitter}</button></div>`, "b-pause", "[data-b=reprendre]");
  }
  function bilan() {
    dire(""); q(".b-barre").hidden = true; const n = p.score, G = p.histoire, gagne = p.etat === "finie", ancien = RECORDS.lire(mode)[0]?.score || 0, rang = REGLES.rangs.filter(([m]) => n >= m).pop()[1], prochain = REGLES.rangs.find(([m]) => n < m), P = REGLES.points, orage = G.some((g) => g.tempete);
    RECORDS.ajouter(mode, pseudo, n); detail = false;
    panneau(`<div><h1>${gagne ? (p.rate ? s.chasseFinie : s.repu) : ecris(s.arretee, { n: p.gen })}</h1><p class="b-total"><b>${n}</b> ${s.points} ${etiquette()} ${s.niveauAtteint} ${rang}</p>
      <p class="b-compte">${p.prises} Chenipan (${p.prises * P.chenipan}) + ${pluriel(p.secondes, s.secondes)} (${p.secondes * P.seconde})${gagne ? ` + ${pluriel(p.coeurs, s.coeurs)} (${p.coeurs * P.coeur})` : ""}${ancien && n > ancien ? ` <b>${s.nouveau}</b>` : ""}${prochain ? `<br>${ecris(s.prochain, { rang: prochain[1], n: prochain[0] })}` : ""}</p>
      <div class="b-courbe"></div><p class="b-bulle"></p><p class="b-mutation">${s.mutation}</p><p class="b-lecon">${s.lecon}</p>${orage ? `<p class="b-plus">${s.derive}</p>` : ""}${!gagne && mode === "normal" ? `<p class="b-plus">${s.essaie}</p>` : ""}
      <div class="b-rang"><button type="button" class="bouton fort" data-b="commencer">${s.rejouer}</button><button type="button" class="bouton" data-b="vue"></button><button type="button" class="bouton" data-b="accueil">${s.debut}</button>${retour}</div></div><aside class="b-records"></aside>`, "double b-bilan", "[data-b=commencer]");
    nommer(); vue();
  }
  function vue() {
    q(".b-courbe").innerHTML = courbe(p.histoire, detail, s); q("[data-b=vue]").textContent = detail ? s.voirCourbe : s.voirManges; q(".b-mutation").style.visibility = detail ? "visible" : "hidden";
    q(".b-bulle").textContent = detail ? s.cles + (p.histoire.some((g) => g.tempete) ? " " + s.clesOrage : "") : s.legende;
  }
  function montrer(e) { // les nombres de la génération que l'on pointe
    const c = e.target.closest?.(".b-courbe"); if (!c) return; const r = PIVOT.boite(c), G = p.histoire, i = Math.max(0, Math.min(G.length - 1, Math.round(((PIVOT.point(e)[0] - r.left) / r.width * C.l - C.g - 18) / pasDe(G.length)))), g = G[i], bruns = REGLES.places - g.verts, t = c.querySelector(".b-repere");
    if (!detail) { t.setAttribute("x1", abscisse(i, G.length)); t.setAttribute("x2", abscisse(i, G.length)); t.setAttribute("visibility", "visible"); }
    q(".b-bulle").textContent = ecris(detail ? s.bulleManges : s.bulle, { n: i + 1, verts: pluriel(g.verts, s.vertsN), bruns: pluriel(bruns, s.brunsN), mv: pluriel(g.manges[1], s.vertsN), mb: pluriel(g.manges[0], s.brunsN), v: g.verts, b: bruns });
  }

  const cliquer = (e) => {
    const b = e.target.closest("button"); if (!b) return; const { b: quoi, mode: m } = b.dataset;
    if (m) { mode = m; choixMode(); nommer(); }
    if (quoi === "commencer") commencer();
    if (quoi === "accueil") accueil();
    if (quoi === "vue") { detail = !detail; vue(); }
    if (quoi === "pause") pause();
    if (quoi === "reprendre") { enPause = false; menu.hidden = true; tourner(); }
    if (quoi === "pseudo") { const ancien = pseudo; tirerPseudo(); if (p) RECORDS.renommer(ancien, pseudo); nommer(); q("[data-b=pseudo]").focus(); }
  };
  const absent = () => { if (document.hidden) pause(); }, touche = (e) => { if (e.key === "Escape" && !document.querySelector("dialog[open]")) pause(); };
  boite.addEventListener("click", cliquer); boite.addEventListener("pointermove", montrer); canvas.addEventListener("pointerdown", viser); addEventListener("blur", pause); document.addEventListener("visibilitychange", absent); document.addEventListener("keydown", touche);
  let ferme = false; charger().then(() => { if (!ferme) accueil(); }, () => { if (!ferme) { menu.hidden = false; menu.innerHTML = `<p>${s.panne}</p>${retour}`; } });
  return enCours = { pause, get partie() { return p; },
    arreter() { ferme = true; enCours = null; cancelAnimationFrame(tour); removeEventListener("blur", pause); document.removeEventListener("visibilitychange", absent); document.removeEventListener("keydown", touche); } };
}
return { ouvrir, creerPartie, pondre, duree, REGLES, get enCours() { return enCours; } }; // le reste sert aux essais
})();
