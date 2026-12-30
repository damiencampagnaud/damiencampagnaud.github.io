/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/monsieur-lapin/ */
/* Bonus de Monsieur Lapin, « Caryotypes, s'il vous plaît » : ranger, vérifier, tamponner. Aucune image à charger.
   Trois parties : les règles (sans toucher à la page), les dessins en pixels, l'écran du jeu. Les textes sont dans contenu.js (page « bonus »).
   Records et jour atteint restent dans le navigateur (clés « monsieur-lapin-bonus » et « monsieur-lapin-bonus-jour ») : rien n'est envoyé.
   Essais automatiques : outils/monsieur-lapin/essai-bonus.js, à relancer après chaque retouche. */
"use strict";

/* ========== 1. LES RÈGLES ========== */
/* duree : secondes par jour ; minimum : dossiers justes pour passer au lendemain ; blames : le dernier fait renvoyer ;
   à partir du jour 4, chaque jour dure « retrait » secondes de moins que la veille, jamais moins que « plancher » */
const BONUS = { duree: 120, minimum: 3, blames: 3, retrait: 20, plancher: 40 };

const auHasard = (n) => Math.floor(Math.random() * n), parmi = (l) => l[auHasard(l.length)];
const battre = (l) => { l = [...l]; for (let i = l.length; i-- > 1;) { const j = auHasard(i + 1); [l[i], l[j]] = [l[j], l[i]]; } return l; };

/* ---------- espèces ----------
   n : nombre de chromosomes ; k : taille à l'écran d'un pixel dessiné ; rangs : paires par ligne ; paires : [longueur, place du centromère], sans la dernière paire ; X et Y : chromosomes sexuels.
   Le nombre est réel partout. Humain : longueurs et centromères réels, arrondis. Autres espèces : formes simplifiées.
   anomalies : seulement des cas publiés (sources dans CREDITS). paire : numéro de la paire touchée ; sexe : contenu de la dernière paire. */
const serie = (n, de, a, centres) => Array.from({ length: n }, (_, i) => [Math.round(de * (a / de) ** (i / (n - 1))), centres[i % centres.length]]);
const HUMAIN_MB = [[249, .5], [243, .39], [198, .46], [191, .26], [181, .27], [171, .36], [159, .38], [146, .31], [141, .35], [135, .3], [135, .4], [133, .27], [115, .16], [107, .16], [102, .19], [90, .41], [81, .3], [78, .22], [59, .45], [63, .44], [48, .27], [51, .29]];
const ESPECES = {
  drosophile: { nom: "Drosophile", n: 8, k: 4, rangs: [4], paires: [[34, .5], [30, .5], [25, .12], [6, .5]] }, // sans X ni Y : son Y est presque aussi grand que son X, contraire à la règle apprise au jour 2
  pois: { nom: "Pois", n: 14, k: 4, rangs: [7], paires: serie(7, 34, 21, [.45, .35, .42, .28]) },
  mais: { nom: "Maïs", n: 20, k: 4, rangs: [5, 5], paires: serie(10, 34, 16, [.48, .4, .35, .42, .47, .3]) },
  chat: { nom: "Chat", n: 38, k: 3, rangs: [5, 5, 5, 4], paires: serie(18, 41, 11, [.4, .32, .45, .18, .3]), X: [27, .4], Y: [9, .3], anomalies: [{ type: "trisomie", sexe: "XXY" }] },
  lapin: { nom: "Lapin", n: 44, k: 3, rangs: [5, 6, 6, 5], paires: serie(21, 41, 9, [.45, .3, .4, .2, .48, .25]), X: [27, .4], Y: [8, .3] },
  humain: { nom: "Humain", n: 46, k: 3, rangs: [5, 7, 6, 5], paires: HUMAIN_MB.map(([l, c]) => [Math.round(l / 249 * 41), c]), X: [26, .39], Y: [9, .22], anomalies: [{ type: "trisomie", paire: 21 }, { type: "monosomie", sexe: "X" }] },
  chimpanze: { nom: "Chimpanzé", n: 48, k: 3, rangs: [6, 6, 6, 6], paires: serie(23, 41, 8, [.5, .4, .3, .27, .36, .2]), X: [26, .39], Y: [9, .25], anomalies: [{ type: "trisomie", paire: 22 }] },
  cheval: { nom: "Cheval", n: 64, k: 3, rangs: [8, 8, 8, 8], paires: serie(31, 40, 8, [.45, .35, .4, .1, .3, .1]), X: [27, .38], Y: [9, .15], anomalies: [{ type: "monosomie", sexe: "X" }] },
  chien: { nom: "Chien", n: 78, k: 2, rangs: [10, 10, 10, 9], paires: serie(38, 46, 10, [.08]), X: [48, .42], Y: [9, .5], anomalies: [{ type: "monosomie", sexe: "X" }, { type: "trisomie", sexe: "XXX" }] },
};
const MAMMIFERES = ["chat", "lapin", "humain", "chimpanze"];
const JOURS = { 1: ["drosophile", "pois", "mais"], 2: MAMMIFERES, 3: MAMMIFERES, 4: Object.keys(ESPECES) }; // 4 : sans fin
const especesDuJour = (jour) => JOURS[Math.min(jour, 4)];

/* ---------- un dossier ---------- */
function bandesAuHasard(l) { const b = []; let t = auHasard(4); while (b.length < l) { for (let i = 2 + auHasard(4); i--;) b.push(t); t = (t + 1 + auHasard(3)) % 4; } return b.slice(0, l); }
const pliDe = (l) => l < 14 ? 0 : auHasard(l < 24 ? 3 : 5) - (l < 24 ? 1 : 2); // les petits restent droits : courbés, deux voisins ressembleraient à un X
function creerDossier(jour, cle) {
  const E = ESPECES[cle], P = E.n / 2, pieces = {}, vides = [];
  const anomalie = jour >= 3 && E.anomalies && Math.random() < .65 ? parmi(E.anomalies) : null, sexe = E.X && (anomalie?.sexe || parmi(["XX", "XY"]));
  const ajouter = (paire, modeles) => { const connues = new Map(); // deux chromosomes de même sorte ont les mêmes bandes
    let avant = 0; // jamais « ) ( » : deux voisins courbés l'un vers l'autre dessineraient un X
    modeles.forEach((m, rang) => { if (!connues.has(m)) connues.set(m, bandesAuHasard(m[0])); const p = pliDe(m[0]), pli = avant > 0 ? Math.abs(p) : p; avant = pli; pieces[paire + "abc"[rang]] = { paire, rang, l: m[0], centre: m[1], bandes: connues.get(m), pli }; }); };
  E.paires.forEach((m, i) => ajouter(i + 1, Array(anomalie?.paire === i + 1 ? 3 : 2).fill(m)));
  if (E.X) ajouter(P, [...sexe].map((c) => E[c]));
  if (sexe === "X") vides.push({ id: P + "b", paire: P, rang: 1, l: E.X[0] }); // il manque un chromosome : sa place reste dessinée

  /* en vrac : trois ou quatre chromosomes de tailles nettement différentes, un seul par paire : une seule bonne place pour chacun */
  let vrac; const but = 3 + auHasard(2);
  do { vrac = []; for (const id of battre(Object.keys(pieces))) { const q = pieces[id];
    if (vrac.length < but && !vides.some((v) => v.paire === q.paire) && vrac.every((v) => pieces[v].paire !== q.paire && Math.abs(pieces[v].l - q.l) >= 3)) vrac.push(id); } } while (vrac.length < 3);

  const total = Object.keys(pieces).length, autres = (l, vrai) => parmi(l.filter((v) => v !== vrai)), avecPaires = jour < 3 || !E.X;
  const vrai = { espece: E.nom, nombre: "" + total, paires: "" + P, anomalie: anomalie?.type || "aucune", sexe: sexe === "X" ? "X seul" : sexe };
  const faux = {
    espece: () => ESPECES[autres(especesDuJour(jour), cle)].nom,
    nombre: () => "" + parmi(anomalie ? [E.n, E.n, E.n, 2 * E.n - total] : avecPaires ? [P, P, E.n - 2, E.n + 2] : [E.n - 1, E.n + 1]),
    paires: () => "" + parmi([E.n, E.n, P - 1, P + 1]),
    anomalie: () => autres(["aucune", "trisomie", "monosomie"], vrai.anomalie),
    sexe: () => autres(["XX", "XY"], sexe),
  };
  const cles = jour === 1 ? ["nombre", "paires"] : avecPaires ? ["espece", "nombre", "paires", ...(E.X ? ["sexe"] : [])] : ["espece", "nombre", "anomalie", "sexe"];
  const faute = auHasard(2) ? parmi(cles) : "";
  return { cle, jour, pieces, vides, vrac, anomalie, faute, lignes: cles.map((c) => ({ cle: c, vrai: vrai[c], ecrit: c === faute ? faux[c]() : vrai[c] })) };
}

/* place de chaque dessin sur la feuille de 880 x 640 : places[id] = [gauche, bas] ; numeros = [numéro, centre, haut] */
function placer({ cle, pieces, vides }) {
  const E = ESPECES[cle], places = {}, numeros = [], tous = [...Object.entries(pieces), ...vides.map((v) => [v.id, v])]; let p = 1;
  const rangees = E.rangs.map((nb) => { const liste = Array.from({ length: nb }, () => p++); return { liste, haut: (Math.max(...tous.filter(([, q]) => liste.includes(q.paire)).map(([, q]) => q.l)) + 2) * E.k }; });
  const plein = rangees.reduce((s, r) => s + r.haut + 33, 0), ecart = rangees.length > 1 ? Math.min(56, (604 - plein) / (rangees.length - 1)) : 0;
  let y = (640 - plein - ecart * (rangees.length - 1)) / 2;
  for (const { liste, haut } of rangees) { y += haut;
    liste.forEach((n, i) => { const cx = Math.round(852 / liste.length * (i + .5) + 14), ici = tous.filter(([, q]) => q.paire === n); ici.forEach(([id, q]) => { places[id] = [cx + (q.rang - ici.length / 2) * 14 * E.k, Math.round(y)]; }); numeros.push([n, cx, Math.round(y) + 12]); });
    y += 33 + ecart; }
  return { places, numeros };
}

/* ---------- une partie ---------- etat : « jeu », « fini » (18 h) ou « renvoye » */
function creerPartie(jour) {
  let sac = [], derniere = "";
  const p = { jour, score: 0,
    matin() { Object.assign(p, { justes: 0, blames: 0, etat: "jeu", reste: Math.max(BONUS.plancher, BONUS.duree - BONUS.retrait * Math.max(0, p.jour - 3)) }); p.duree = p.reste; sac = p.jour === 1 ? [...JOURS[1]] : []; },
    jourSuivant() { p.jour++; p.matin(); },
    tic(s) { if (p.etat !== "jeu") return; p.reste = Math.max(0, p.reste - s); if (!p.reste) p.etat = p.justes < BONUS.minimum ? "renvoye" : "fini"; },
    /* chaque espèce passe une fois avant de revenir, et jamais deux fois de suite */
    espece() { if (!sac.length) { sac = battre(especesDuJour(p.jour)); if (sac[0] === derniere) sac.push(sac.shift()); } return derniere = sac.shift(); },
    /* ligne : celle que l'élève dit fausse, ou "" pour « Conforme » */
    juger(ligne, dossier) {
      if (p.etat !== "jeu") return null;
      const juste = ligne === dossier.faute; if (juste) { p.justes++; p.score++; } else if (++p.blames >= BONUS.blames) p.etat = "renvoye";
      return { juste, ligne: dossier.faute || ligne };
    } };
  p.matin(); return p;
}

/* ========== 2. LES DESSINS ========== */
const toileDe = (l, h) => { const c = document.createElement("canvas"); c.width = l; c.height = h; return [c, c.getContext("2d")]; };
const balise = (c, k, alt = "") => `<img src="${c.toDataURL()}" alt="${alt}" width="${c.width * k}" height="${c.height * k}" draggable="false">`;

/* lettres de 5 x 7 pixels : deux chiffres hexadécimaux par ligne, de haut en bas */
const LETTRES = { A: "0E11111F111111", B: "1E11111E11111E", C: "0E11101010110E", D: "1E11111111111E", E: "1F10101E10101F", F: "1F10101E101010", G: "0E11101713110F", H: "1111111F111111", I: "0E04040404040E", J: "0702020202120C", K: "11121418141211", L: "1010101010101F", M: "111B1515111111", N: "11191513111111", O: "0E11111111110E", P: "1E11111E101010", Q: "0E11111115120D", R: "1E11111E141211", S: "0F10100E01011E", T: "1F040404040404", U: "1111111111110E", V: "11111111110A04", W: "11111115151B11", X: "11110A040A1111", Y: "11110A04040404", Z: "1F01020408101F",
  0: "0E11111111110E", 1: "040C040404040E", 2: "0E11010204081F", 3: "1F02040201110E", 4: "02060A121F0202", 5: "1F101E0101110E", 6: "0608101E11110E", 7: "1F010204080808", 8: "0E11110E11110E", 9: "0E11110F01020C", " ": "00000000000000", "!": "04040404040004", ",": "00000000000408", "'": "04040800000000" };
const ACCENTS = { "É": ["E", "0204"], "Â": ["A", "040A"], "Î": ["I", "040A"] }; // une lettre entière, et son accent posé au-dessus
const enLettres = (t) => [...t.replace(/\u00a0/g, " ")];
function ecrirePixels(texte, k, couleur) {
  const l = enLettres(texte), haut = l.some((m) => ACCENTS[m]) ? 3 : 0, [c, x] = toileDe(l.length * 6 - 1, 7 + haut); x.fillStyle = couleur;
  const tracer = (dessin, i, y0) => { for (let y = 0; y < dessin.length / 2; y++) { const v = parseInt(dessin.substr(y * 2, 2), 16); for (let b = 0; b < 5; b++) if (v >> (4 - b) & 1) x.fillRect(i * 6 + b, y0 + y, 1, 1); } };
  l.forEach((m, i) => { const [base, accent] = ACCENTS[m] || [m]; tracer(LETTRES[base], i, haut); if (accent) tracer(accent, i, 0); });
  return balise(c, k, texte);
}

/* chromosome : une seule chromatide, un bâtonnet avec ses bandes, resserré au centromère */
const TEINTES = ["#eadff2", "#b596cf", "#7a55a2", "#46296b"];
function dessinerChromosome({ l: n, centre, bandes, pli }) {
  const [c, x] = toileDe(14, n + 2), milieu = Math.max(2, Math.min(n - 3, Math.round(n * centre)));
  const rang = (y) => { const l = y === 0 || y === n - 1 || n > 7 && (y === milieu || y === milieu - 1) ? 4 : 6; return [4 + (6 - l) / 2 + Math.round(pli * Math.sin(Math.PI * y / (n - 1))), l]; };
  x.fillStyle = "#24143a"; for (let y = 0; y < n; y++) { const [g, l] = rang(y); x.fillRect(g - 1, y + 1, l + 2, 1); if (y === 0) x.fillRect(g, 0, l, 1); if (y === n - 1) x.fillRect(g, n + 1, l, 1); }
  for (let y = 0; y < n; y++) { const [g, l] = rang(y); x.fillStyle = TEINTES[bandes[y]]; x.fillRect(g, y + 1, l, 1); x.fillStyle = "#ffffff4d"; x.fillRect(g, y + 1, 1, 1); x.fillStyle = "#1a0c2e40"; x.fillRect(g + l - 1, y + 1, 1, 1); }
  return c;
}

function dessinerTampon(encre, ombre) {
  const [c, x] = toileDe(30, 25), r = (f, a, b, l, h) => { x.fillStyle = f; x.fillRect(a, b, l, h); }, N = "#1d120b";
  r(N, 10, 0, 10, 1); r(N, 9, 1, 12, 8); r("#b87a42", 10, 1, 10, 7); r("#dba568", 11, 2, 3, 4); r("#8a5529", 17, 2, 2, 6);
  r(N, 11, 9, 8, 5); r("#a56a37", 12, 8, 6, 6); r("#cf9757", 13, 8, 1, 6);
  r(N, 3, 14, 24, 8); r("#9b6231", 4, 15, 22, 4); r("#c98d50", 4, 15, 22, 1); r(ombre, 4, 19, 22, 2); r(N, 4, 22, 22, 1); r(encre, 5, 23, 20, 2);
  return c;
}

function dessinerBureau() {
  const [c, x] = toileDe(320, 180), T = ["#4b3a2c", "#46362a", "#503e2f", "#433327"];
  for (let p = 0; p < 6; p++) { x.fillStyle = T[p % 4]; x.fillRect(0, p * 30, 320, 30); x.fillStyle = "#2b2019"; x.fillRect(0, p * 30 + 29, 320, 1); x.fillStyle = "#ffffff0d"; x.fillRect(0, p * 30, 320, 1);
    for (let i = 0; i < 26; i++) { x.fillStyle = i % 2 ? "#0000001f" : "#ffffff0b"; x.fillRect(auHasard(320), p * 30 + 2 + auHasard(26), 8 + auHasard(40), 1); } }
  return c.toDataURL();
}

/* ========== 3. L'ÉCRAN DU JEU ========== */
/* cinq records au plus ; un pseudo n'apparaît qu'une fois, avec son meilleur score */
const RECORDS = {
  cle: "monsieur-lapin-bonus",
  lire() { try { const l = JSON.parse(localStorage.getItem(this.cle)); return Array.isArray(l) ? l.filter((r) => typeof r?.nom === "string" && Number.isFinite(r.score)).slice(0, 5) : []; } catch { return []; } },
  ecrire(l) { try { localStorage.setItem(this.cle, JSON.stringify(l)); } catch { /* stockage indisponible */ } },
  ajouter(nom, score) { if (!score) return; const l = this.lire(), deja = l.find((r) => r.nom === nom); if (deja) deja.score = Math.max(deja.score, score); else l.push({ nom, score }); this.ecrire(l.sort((a, b) => b.score - a.score).slice(0, 5)); },
  renommer(avant, apres) { const l = this.lire(), r = l.find((x) => x.nom === avant); if (r) { r.nom = apres; this.ecrire(l); } },
  jour() { try { return Math.max(1, Math.min(3, Math.floor(+localStorage.getItem(this.cle + "-jour")) || 1)); } catch { return 1; } },
  atteint(jour) { if (jour <= 3 && jour > this.jour()) try { localStorage.setItem(this.cle + "-jour", jour); } catch { /* idem */ } },
};
let pseudoBonus = "";

/* boite : la page ; s : ses textes ; calme() et muet() : réglages de l'activité. Rend { arreter, pause, partie, dossier } */
function ouvrirBonus(boite, s, { calme, muet }) {
  const q = (c) => boite.querySelector(c), tous = (c) => [...boite.querySelectorAll(c)], P = s.pixels, ENCRE = "#2b2118", ROUGE = "#9c2b2b", VERT = "#3c6b35", CREME = "#e9dfc4";
  const attentes = new Set(), plusTard = (f, ms) => { const t = setTimeout(() => { attentes.delete(t); f(); }, calme() ? Math.min(ms, 350) : ms); attentes.add(t); };
  const remplir = (t, n) => t.replace("{n}", n), dessins = [balise(dessinerTampon(VERT, "#5c9152"), 3), balise(dessinerTampon(ROUGE, "#cf5a50"), 3)];
  let partie = null, dossier = null, plan = null, choisi = "", geste = null, glisseA = -999, numero = 40 + auHasard(50), avant = 0, arrete = true, pauseVoulue = false, audio = null;
  const tirerPseudo = () => { const ancien = pseudoBonus; do pseudoBonus = parmi(s.pseudos) + " " + (10 + auHasard(89)); while (pseudoBonus === ancien); };
  if (!pseudoBonus) tirerPseudo();
  boite.style.backgroundImage = `url(${dessinerBureau()})`;

  /* ---------- petits bruits ---------- */
  function bruit(quoi) {
    if (muet()) return; try {
      audio ||= new AudioContext(); if (audio.state === "suspended") audio.resume(); const t = audio.currentTime;
      const note = (f, d, v, type = "square", q = 0, vers = f) => { const o = audio.createOscillator(), g = audio.createGain(); o.type = type; o.frequency.setValueAtTime(f, t + q); o.frequency.exponentialRampToValueAtTime(vers, t + q + d); g.gain.setValueAtTime(v, t + q); g.gain.exponentialRampToValueAtTime(.001, t + q + d); o.connect(g).connect(audio.destination); o.start(t + q); o.stop(t + q + d); };
      ({ clic: () => note(700, .05, .05), non: () => note(170, .12, .06), tampon: () => { note(150, .18, .6, "sine", 0, 45); note(90, .05, .15); }, blame: () => { note(220, .15, .07); note(160, .3, .07, "square", .16); }, fin: () => { note(523, .12, .06); note(659, .12, .06, "square", .13); note(784, .25, .06, "square", .26); } })[quoi]();
    } catch { /* pas de son : tant pis */ }
  }

  /* ---------- le bureau ---------- */
  const k = () => ESPECES[dossier.cle].k, image = (id) => balise(dessinerChromosome(dossier.pieces[id]), k());
  const poser = (id) => { const [x, bas] = plan.places[id]; return `<div class="b-pose" style="left:${x}px;top:${bas - (dossier.pieces[id].l + 2) * k()}px">${image(id)}</div>`; };
  const libre = (id, l, paire) => { const [x, bas] = plan.places[id], L = Math.max(11 * k() + 2, 28), H = Math.max((l + 2) * k() + 6, 34); return `<button type="button" class="b-place" data-place="${id}" aria-label="Place libre, paire ${paire}" style="left:${x + 7 * k() - L / 2}px;top:${bas + 3 - H}px;width:${L}px;height:${H}px"></button>`; };
  function dessiner() {
    const d = dossier, seul = d.jour === 1; plan = placer(d); choisi = "";
    boite.innerHTML = `<div class="b-barre">${ecrirePixels(P.jour + " " + partie.jour, 3, CREME)}<span>8 h</span><div class="b-jauge"><i></i></div><span>18 h</span><span>${s.dossiers} <b class="b-justes">${partie.justes}</b> <small>${remplir(s.minimum, BONUS.minimum)}</small></span><span class="b-blames">${s.blames} ${"<i></i>".repeat(BONUS.blames)}</span></div>
    <div class="b-feuille b-caryo b-entre">${Object.entries(d.pieces).map(([id, p]) => d.vrac.includes(id) ? libre(id, p.l, p.paire) : poser(id)).join("")}${d.vides.map((v) => libre(v.id, v.l, v.paire)).join("")}${plan.numeros.map(([n, x, y]) => `<div class="b-num" style="left:${x}px;top:${y}px">${ecrirePixels("" + n, 3, ENCRE)}</div>`).join("")}</div>
    <div class="b-feuille b-rendu b-entre ${seul ? "grand" : ""}"><div class="b-tete">${ecrirePixels(P.rendu, 3, ENCRE)}<small>n° ${numero}</small></div>${seul ? `<p class="b-espece">${s.lignes.espece} : <b>${ESPECES[d.cle].nom}</b></p>` : ""}${d.lignes.map((l) => `<button type="button" class="b-ligne" data-ligne="${l.cle}" disabled><span>${s.lignes[l.cle]}${s.notes[l.cle] ? `<small>${s.notes[l.cle]}</small>` : ""}</span><b>${l.ecrit}</b></button>`).join("")}</div>
    ${seul ? "" : `<div class="b-memo n${especesDuJour(d.jour).length}">${especesDuJour(d.jour).map((c) => `<span>${ESPECES[c].nom} <b>${ESPECES[c].n}</b></span>`).join("")}</div>`}
    <div class="b-bac">${battre(d.vrac).map((id) => `<button type="button" class="b-chromo" data-chromo="${id}" aria-label="Chromosome à ranger, ${d.pieces[id].l} de long" aria-pressed="false">${image(id)}</button>`).join("")}</div>
    <button type="button" class="b-tampon b-ok">${dessins[0]}<span>${ecrirePixels(P.conforme, 3, "#fff")}</span></button><button type="button" class="b-tampon b-ko">${dessins[1]}<span>${ecrirePixels(P.erreur, 3, "#fff")}</span></button><p class="b-aide" role="status"></p>`;
    suivre(); horloge();
  }
  function suivre(phrase) { // tampons, lignes et phrase d'aide selon l'avancement du dossier
    const d = dossier, reste = tous(".b-chromo").length, accuse = d.accuse && !d.fini;
    tous(".b-tampon").forEach((b) => { b.disabled = reste > 0 || d.fini; }); tous(".b-ligne").forEach((b) => { b.disabled = !accuse; });
    q(".b-rendu").classList.toggle("accuse", !!accuse); q(".b-ko").classList.toggle("tenu", !!accuse);
    if (!reste && !q(".b-bac p")) q(".b-bac").innerHTML = `<p>${s.range}</p>`;
    q(".b-aide").textContent = d.fini ? "" : phrase || (reste ? s.aides.ranger : accuse ? s.aides.ligne : s.aides.tamponner);
    tous(".b-blames i").forEach((c, i) => c.classList.toggle("oui", i < partie.blames)); q(".b-justes").textContent = partie.justes;
  }
  function horloge() { const j = q(".b-jauge i"); if (!j || !partie) return; j.style.width = 100 - partie.reste / partie.duree * 100 + "%"; q(".b-barre").classList.toggle("tard", partie.reste < 15); }

  /* ---------- ranger : glisser, ou cliquer le chromosome puis sa place ---------- */
  function choisir(id) { choisi = choisi === id ? "" : id; boite.classList.toggle("b-choisi", !!choisi); tous(".b-chromo").forEach((b) => { b.classList.toggle("pris", b.dataset.chromo === choisi); b.setAttribute("aria-pressed", b.dataset.chromo === choisi); }); }
  function ranger(id, cible, clavier) {
    const b = q(`[data-chromo="${id}"]`); if (!b) return; if (choisi) choisir(choisi);
    if (cible.dataset.place !== id) { b.classList.remove("non"); void b.offsetWidth; b.classList.add("non"); bruit("non"); suivre(s.aides.non); if (clavier) b.focus(); return; }
    cible.outerHTML = poser(id); b.remove(); bruit("clic"); suivre();
    if (clavier) (q(".b-chromo") || q(".b-ok")).focus();
  }
  const point = (e) => { const r = boite.getBoundingClientRect(), z = r.width / 1280; return [(e.clientX - r.left) / z, (e.clientY - r.top) / z]; };
  function placeSous(e) { // la place libre la plus proche du doigt, à moins de 60 px
    const [x, y] = point(e), r0 = boite.getBoundingClientRect(), z = r0.width / 1280; let mieux = null, loin = 60;
    for (const p of tous(".b-place")) { const r = p.getBoundingClientRect(), g = (r.left - r0.left) / z, h = (r.top - r0.top) / z, d = Math.hypot(Math.max(g - x, 0, x - g - r.width / z), Math.max(h - y, 0, y - h - r.height / z)); if (d < loin) { loin = d; mieux = p; } }
    return mieux;
  }
  function lacher(e) { // sans évènement : on abandonne, le chromosome reste dans le bac
    if (!geste || e && e.pointerId !== geste.doigt) return; const g = geste; geste = null; if (!g.main) return;
    g.main.remove(); g.b.classList.remove("glisse"); tous(".vise").forEach((p) => p.classList.remove("vise")); glisseA = performance.now();
    const c = e?.type === "pointerup" && !arrete && placeSous(e); if (c && g.b.isConnected) ranger(g.id, c);
  }
  const appuyer = (e) => { const b = e.target.closest(".b-chromo"); if (!b || e.button || geste || arrete) return; geste = { id: b.dataset.chromo, b, x: e.clientX, y: e.clientY, doigt: e.pointerId }; try { b.setPointerCapture(e.pointerId); } catch { /* doigt déjà levé */ } };
  const bouger = (e) => {
    if (!geste || e.pointerId !== geste.doigt) return; if (!e.buttons) return lacher();
    if (!geste.main) { if (Math.hypot(e.clientX - geste.x, e.clientY - geste.y) < 6) return; if (choisi) choisir(choisi); geste.main = document.createElement("div"); geste.main.className = "b-main"; geste.main.innerHTML = image(geste.id); boite.append(geste.main); geste.b.classList.add("glisse"); }
    const [x, y] = point(e), c = placeSous(e); geste.main.style.left = x + "px"; geste.main.style.top = y + "px"; tous(".b-place").forEach((p) => p.classList.toggle("vise", p === c));
  };

  /* ---------- tamponner ---------- */
  function juger(ligne) {
    const d = dossier, r = partie.juger(ligne, d); if (!r) return;
    d.fini = true; bruit("tampon"); suivre(); if (ligne) q(`[data-ligne="${ligne}"]`).classList.add("fausse");
    boite.insertAdjacentHTML("beforeend", `<div class="b-marque ${ligne ? "x" : "v"}">${ecrirePixels(ligne ? P.erreur : P.conforme, ligne ? 10 : 9, ligne ? ROUGE : VERT)}</div>`);
    if (r.juste) return plusTard(() => { if (partie.etat !== "jeu") return; tous(".b-caryo, .b-rendu, .b-marque").forEach((x) => x.classList.add("b-sort")); plusTard(suivant, 320); }, 520);
    arrete = true; const dernier = partie.etat !== "jeu";
    plusTard(() => { bruit("blame"); panneau(`${ecrirePixels(P.blame, 8, ROUGE)}<p>${s.revoir} <r>${s.lignes[r.ligne].toLowerCase()}</r></p><button type="button" class="b-go" data-b="${dernier ? "bilan" : "suivant"}">${dernier ? s.continuer : s.suivant}</button>`); }, 650);
  }

  /* ---------- les panneaux ---------- */
  function panneau(html, cls = "") { lacher(); arrete = true; q(".b-voile")?.remove(); boite.insertAdjacentHTML("beforeend", `<div class="b-voile"><div class="b-feuille b-panneau ${cls}">${html}</div></div>`); q(".b-voile .b-go")?.focus({ preventScroll: true }); }
  const tableau = () => { const l = RECORDS.lire(); return `<aside class="b-records"><h2>${s.records}</h2>${l.length ? "<ol>" + l.map((r) => `<li class="${r.nom === pseudoBonus ? "moi" : ""}"><span></span><b>${r.score}</b></li>`).join("") + "</ol>" : `<p>${s.vide}</p>`}<p class="b-pseudo">${s.pseudo}<br><b></b> <button type="button" data-b="pseudo">${s.changer}</button></p></aside>`; };
  const nommer = () => { const l = RECORDS.lire(); tous(".b-records li span").forEach((e, i) => { e.textContent = l[i].nom; }); const p = q(".b-pseudo b"); if (p) p.textContent = pseudoBonus; }; // les pseudos sont écrits comme du texte, jamais comme du code
  const departs = () => `<div class="b-jours">${Array.from({ length: RECORDS.jour() }, (_, i) => `<button type="button" class="b-go" data-jour="${i + 1}">Jour ${i + 1}</button>`).join("")}</div>`, retour = `<button type="button" class="b-lien" data-vers="${s.precedent}">${s.retour}</button>`;
  function accueil() { boite.innerHTML = ""; partie = dossier = null; panneau(`<div>${ecrirePixels(P.titre, 6, ENCRE)}${ecrirePixels(P.suite, 6, ROUGE)}<p>${s.histoire}</p>${departs()}<p class="b-petit">${s.modeles}</p>${retour}</div>${tableau()}`, "double"); nommer(); }
  function matin() {
    boite.innerHTML = ""; dossier = null; RECORDS.atteint(partie.jour); const m = s.matins[Math.min(partie.jour, 4) - 1];
    panneau(`${ecrirePixels(P.jour + " " + partie.jour, 8, ENCRE)}<ul>${m.map((t) => `<li>${t}</li>`).join("")}</ul><p>${remplir(s.objectif, BONUS.minimum)}</p><button type="button" class="b-go" data-b="commencer">${s.commencer}</button>`);
  }
  function suivant() { if (partie.etat !== "jeu") return soir(); q(".b-voile")?.remove(); numero++; dossier = creerDossier(partie.jour, partie.espece()); dessiner(); arrete = false; avant = performance.now(); if (pauseVoulue) pause(); }
  function soir() {
    arrete = true; lacher(); attentes.forEach(clearTimeout); attentes.clear(); bruit("fin"); horloge();
    const record = RECORDS.lire()[0]?.score || 0, mieux = record && partie.score > record ? `<p><v>${s.nouveau}</v></p>` : ""; RECORDS.ajouter(pseudoBonus, partie.score);
    if (partie.etat === "fini") return panneau(`${ecrirePixels(P.soir, 8, ENCRE)}<p>${s.dossiers} : <b class="b-gros">${partie.justes}</b></p>${s.soirs[partie.jour - 1] ? `<p class="b-savoir">${s.soirs[partie.jour - 1]}</p>` : ""}<button type="button" class="b-go" data-b="demain">${s.demain}</button>${retour}`);
    panneau(`<div>${ecrirePixels(P.renvoye, 8, ROUGE)}<p>${partie.blames >= BONUS.blames ? s.trop : remplir(s.peu, BONUS.minimum)}</p><p>${s.total} <b class="b-gros">${partie.score}</b></p>${mieux}${departs()}${retour}</div>${tableau()}`, "double"); nommer();
  }
  function pause() { // l'horloge s'arrête ; si un tampon vient de tomber, la pause attend le dossier suivant
    if (!partie || partie.etat !== "jeu" || q(".b-voile") || !dossier) return; if (dossier.fini) { pauseVoulue = true; return; }
    pauseVoulue = false; panneau(`${ecrirePixels(P.pause, 8, ENCRE)}<p>${s.arret}</p><button type="button" class="b-go" data-b="reprendre">${s.reprendre}</button>`);
  }

  const cliquer = (e) => {
    const b = e.target.closest("button"); if (!b || b.disabled) return; const { b: quoi, jour, chromo, place, ligne } = b.dataset;
    if (jour) { bruit("clic"); partie = creerPartie(+jour); return matin(); }
    if (quoi === "commencer" || quoi === "suivant") { bruit("clic"); pauseVoulue = false; return suivant(); }
    if (quoi === "demain") { partie.jourSuivant(); return matin(); }
    if (quoi === "bilan") return soir();
    if (quoi === "reprendre") { q(".b-voile").remove(); arrete = false; avant = performance.now(); return; }
    if (quoi === "pseudo") { const ancien = pseudoBonus; tirerPseudo(); if (partie) RECORDS.renommer(ancien, pseudoBonus); q(".b-records").outerHTML = tableau(); nommer(); q("[data-b=pseudo]").focus(); return; }
    if (arrete || !dossier || dossier.fini) return;
    if (chromo) { if (performance.now() - glisseA > 80) { choisir(chromo); if (choisi && !e.detail) q(".b-place").focus(); } return; }
    if (place) { if (choisi) ranger(choisi, b, !e.detail); return; }
    if (b.matches(".b-ok")) return juger("");
    if (b.matches(".b-ko")) { dossier.accuse = !dossier.accuse; suivre(); if (dossier.accuse && !e.detail) q(".b-ligne").focus(); return; }
    if (ligne && dossier.accuse) juger(ligne);
  };
  const rythme = setInterval(() => { const t = performance.now(), d = Math.min(1.1, (t - avant) / 1000); avant = t; if (arrete || !partie) return; partie.tic(d); horloge(); if (partie.etat !== "jeu") soir(); }, 100);
  const absent = () => { if (document.hidden) pause(); }, partir = () => { lacher(); pause(); };
  boite.addEventListener("click", cliquer); boite.addEventListener("pointerdown", appuyer); boite.addEventListener("dragstart", (e) => e.preventDefault());
  addEventListener("pointermove", bouger); addEventListener("pointerup", lacher); addEventListener("pointercancel", lacher); addEventListener("blur", partir); document.addEventListener("visibilitychange", absent);
  accueil();
  return { pause, get partie() { return partie; }, get dossier() { return dossier; },
    arreter() { clearInterval(rythme); attentes.forEach(clearTimeout); attentes.clear(); arrete = true; geste = null; boite.removeEventListener("click", cliquer); audio?.close().catch(() => {});
      removeEventListener("pointermove", bouger); removeEventListener("pointerup", lacher); removeEventListener("pointercancel", lacher); removeEventListener("blur", partir); document.removeEventListener("visibilitychange", absent); } };
}
