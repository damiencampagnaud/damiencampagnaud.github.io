/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/pokemon-evolution/ */
"use strict";
const $ = (id) => document.getElementById(id);
const scene = $("scene"), cadre = $("cadre"), fenetre = $("fenetre"), loupe = $("loupe");
const q = (c) => scene.querySelector(":scope > " + c) || scene.querySelector(c), tous = (c) => [...scene.querySelectorAll(c)];
const img = (f) => `images/${f}.webp`;

/* ---------- partie en cours, gardée uniquement dans le navigateur de l'élève ----------
   trouves : Pokémon découverts ; lus : documents lus jusqu'au bout ; accueilli : zones où le dresseur s'est présenté ;
   combat : nombre de bonnes réponses d'affilée dans le combat en cours, par zone ; gagnes : combats gagnés ;
   niveau : "3ème" ou "2nde" ; ou : la dernière étape où Évoli s'est arrêté sur la carte ;
   decouvertes : mots écrits au labo ; labo : dernière page vue au labo ; choix : ce qu'est devenu Évoli ; fini : l'activité est terminée ;
   rappels : pages de questions de rappel réussies ; rang : bonnes réponses d'affilée dans celle en cours ; oubli : la question ratée, tant que l'attente n'est pas finie ;
   retour : page où ramène un document rouvert depuis la fin ;
   ko : combat perdu, il faut passer par l'infirmière ; indice : le document à relire, donné par l'infirmière. */
const CLE = "pokemon-evolution";
scene.dataset.lot = "RGFtaWVuIENhbXBhZ25hdWQsIHBva2Vtb24tZXZvbHV0aW9uLCAyMDI2";
const vierge = () => ({ niveau: "", ou: "", page: "", trouves: [], lus: [], accueilli: [], combat: {}, gagnes: [], decouvertes: [], labo: "", choix: "", fini: false, rappels: [], rang: 0, oubli: "", retour: "", ko: "", indice: "" });
/* ancienne page gardée par le navigateur, sans ile.js : l'activité marche quand même */
window.ILE ||= { contient: () => false, ajouter() {}, encart: () => "", bouton() {} };
let partie = vierge();
try { partie = { ...partie, ...JSON.parse(localStorage.getItem(CLE)) }; } catch { /* stockage indisponible */ }
if (partie.page && !NIVEAUX[partie.niveau]) partie.niveau = "2nde"; // parties commencées avant le choix du niveau
if (partie.page && !Object.hasOwn(SCENES, partie.page)) partie.page = "carte";
const etapes = () => [...NIVEAUX[partie.niveau], "labo"];
const aFaire = () => etapes().find((e) => !partie.gagnes.includes(e)); // la prochaine étape du voyage
if (partie.fini) ILE.ajouter(CLE); // activité finie avant la création de l'île des mini-jeux
const sauver = () => { try { localStorage.setItem(CLE, JSON.stringify(partie)); } catch { /* idem */ } };
const ajouter = (liste, x) => { if (!partie[liste].includes(x)) partie[liste].push(x); sauver(); };
const toutLu = (zone) => ZONES[zone].docs.every((d) => partie.lus.includes(d));
const docDe = (id) => ZONES[SCENES[id].zone].docs.find((d) => id === d || id.startsWith(d + "-"));

const AU_LABO = ["labo", "ecrire", "piege", "evolution", "bilan", "fiche"];
const pagesLabo = () => Object.keys(SCENES).filter((p) => AU_LABO.includes(SCENES[p].type) && (!SCENES[p].niveau || SCENES[p].niveau === partie.niveau));
const auNiveau = (v) => v && typeof v === "object" ? v[partie.niveau] : v;

/* page à afficher à la place de celle demandée, si l'élève essaie de contourner une étape */
function detour(id) {
  const s = SCENES[id];
  if (s.type === "titre") return "";
  if (s.type === "bonus") return partie.fini || ILE.contient(CLE) ? "" : partie.niveau ? "carte" : "accueil"; // le bonus s'ouvre une fois l'activité finie, ou avec son code, même sans niveau choisi
  if (!partie.niveau) return "accueil";
  if (s.type === "avertissement") return "";
  if (["rappel", "piege"].includes(s.type) && partie.rappels.includes(id)) return s.suivant; // déjà réussi
  const debut = Object.keys(SCENES), dejaParti = partie.rappels.includes("rappel") || partie.trouves.length;
  if (debut.indexOf(id) > debut.indexOf("rappel") && !dejaParti) return "rappel"; // Évoli se mérite
  if (["mission", "rappel"].includes(s.type)) return "";
  if (partie.ko) return s.type === "soin" ? "" : "infirmiere";
  if (s.type === "soin") return partie.indice ? SCENES[partie.indice].zone : "carte";
  if (s.type === "carte") return "";
  if (AU_LABO.includes(s.type)) {
    if (aFaire() !== "labo" || s.niveau && s.niveau !== partie.niveau) return "carte";
    const l = pagesLabo(), oubli = l.slice(0, l.indexOf(id)).find((p) => SCENES[p].type === "ecrire" && !partie.decouvertes.includes(p) || SCENES[p].type === "piege" && !partie.rappels.includes(p)); // chaque découverte s'écrit avant d'aller plus loin
    return oubli || (id === "evolution" && !partie.choix ? "labo-11" : "");
  }
  if (!etapes().includes(s.zone) || etapes().indexOf(s.zone) > etapes().indexOf(aFaire())) return "carte"; // les zones se font dans l'ordre
  if (s.type === "document" && !partie.trouves.includes(docDe(id))) return s.zone;
  if (s.type === "combat" && !toutLu(s.zone)) return s.zone;
  if (["dialogue"].includes(s.type) && !partie.gagnes.includes(s.zone)) return s.zone;
  return "";
}

/* typographie française : ne pas couper « Vive-Attaque », ni isoler « ? ! : » en début de ligne */
const typo = (t) => t.replace(/(\p{L})-(?=\p{L})/gu, "$1-\u2060").replace(/ ([?!:;»…])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/(\d) (?=(?:µm|millions|secondes))/g, "$1\u00a0");
const SANS_TYPO = ["type", "zone", "image", "images", "suivant", "precedent", "victoire", "adversaire", "lu", "doc", "genre", "place", "sort", "decor", "docs", "combat", "poke", "matiere", "coup", "apres", "fichier", "lieux", "pied", "mot", "lieu", "ecran", "dessin", "niveau"];
(function soigner(o) {
  for (const k in o) {
    if (SANS_TYPO.includes(k)) continue;
    if (typeof o[k] === "string") { if (/[ '’-]/.test(o[k]) && !/^(photo-|images\/)/.test(o[k]) && !SCENES[o[k]]) o[k] = o[k].split(/(<[^>]+>)/).map((m, i) => i % 2 ? m : typo(m)).join(""); }
    else if (o[k] && typeof o[k] === "object") soigner(o[k]);
  }
})([SCENES, COMBAT, ZONES, REPERES]);
for (const [id, s] of Object.entries(SCENES)) s.id = id;

/* ---------- sons : cris des Pokémon, et petits bruits fabriqués par le navigateur ---------- */
let muet = false, audio = null;
const tampons = {};
/* un navigateur n'autorise le son qu'après un clic : le premier clic « ouvre » le lecteur */
const ouvrirSon = () => { audio ??= new (window.AudioContext || window.webkitAudioContext)(); if (!muet && audio.state !== "running") audio.resume().catch(() => {}); };
addEventListener("click", ouvrirSon, true); addEventListener("keydown", ouvrirSon, true);
async function cri(nom, force = .4) {
  if (muet || !audio) return;
  try {
    tampons[nom] ??= await fetch(`sons/${nom}.mp3`).then((r) => r.arrayBuffer()).then((b) => audio.decodeAudioData(b));
    if (muet) return;
    const s = audio.createBufferSource(), g = audio.createGain(); s.buffer = tampons[nom]; g.gain.value = force; s.connect(g).connect(audio.destination); s.start();
  } catch { /* son indisponible : on joue sans */ }
}
/* notes : [fréquence, début, durée] en secondes */
function notes(liste, forme = "triangle", force = .12) {
  if (muet || !audio) return;
  for (const [f, de, duree] of liste) {
    const o = audio.createOscillator(), g = audio.createGain(), t = audio.currentTime + de; o.type = forme; o.frequency.value = f;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(force, t + .012); g.gain.exponentialRampToValueAtTime(.001, t + duree);
    o.connect(g).connect(audio.destination); o.start(t); o.stop(t + duree + .02);
  }
}
function souffle(duree = .25, frequence = 2600, force = .1) { // feuilles, coups
  if (muet || !audio) return;
  const n = audio.sampleRate * duree | 0, b = audio.createBuffer(1, n, audio.sampleRate), d = b.getChannelData(0); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n) ** 2;
  const s = audio.createBufferSource(), f = audio.createBiquadFilter(), g = audio.createGain(); s.buffer = b; f.type = "bandpass"; f.frequency.value = frequence; f.Q.value = .7; g.gain.value = force; s.connect(f).connect(g).connect(audio.destination); s.start();
}
const SONS = {
  feuille: () => { souffle(.28, 3200, .22); setTimeout(() => souffle(.22, 2500, .16), 110); },
  sable: () => { souffle(.34, 1500, .26); setTimeout(() => souffle(.26, 1200, .18), 130); },
  caillou: () => { souffle(.09, 700, .5); setTimeout(() => souffle(.08, 950, .35), 120); },
  goutte: () => { souffle(.5, 850, .5); setTimeout(() => souffle(.6, 1800, .22), 120); },
  plume: () => [0, 170, 340].forEach((t) => setTimeout(() => souffle(.15, 600, .4), t)),
  neige: () => { souffle(.16, 1900, .3); setTimeout(() => souffle(.2, 1500, .24), 130); },
  vent: () => { souffle(1.3, 480, .5); setTimeout(() => souffle(1.1, 760, .3), 260); },
  eau: () => { souffle(1, 1100, .6); setTimeout(() => souffle(.6, 600, .6), 350); },
  aura: () => notes([[110, 0, 2.2], [165, .25, 2], [233, .6, 1.8], [311, 1, 1.6]], "sine", .1),
  coup: () => { souffle(.2, 420, .9); notes([[150, 0, .16]], "square", .07); },
  foudre: () => { souffle(.55, 900, .8); notes([[90, 0, .5], [63, .05, .5]], "sawtooth", .07); },
  chute: () => notes([[392, 0, .16], [330, .15, .16], [262, .3, .16], [196, .45, .4]], "triangle", .13),
  soin: () => notes([[523, 0, .2], [659, .16, .2], [587, .32, .2], [784, .48, .2], [1047, .66, .6]], "sine", .13),
  gagne: () => notes([[392, 0, .16], [523, .13, .16], [659, .26, .16], [784, .39, .3], [659, .6, .14], [784, .73, .7]], "triangle", .13),
  essor: () => { for (let i = 0; i < 9; i++) notes([[262 * 2 ** (i / 6), i * .4, .3]], "sine", .1); },
  faux: () => notes([[220, 0, .16], [185, .14, .3]], "triangle", .12),
  lu: () => notes([[784, 0, .12], [1175, .1, .3]], "sine", .09),
  aile: () => souffle(.12, 750, .4),
  vide: () => notes([[220, 0, .09], [185, .08, .16]], "triangle", .07),
};

/* ---------- animations ---------- */
function calme() { return document.documentElement.classList.contains("calme") || matchMedia("(prefers-reduced-motion:reduce)").matches; }
let nettoyer = null; // arrête minuteurs et écouteurs quand on quitte la page
const attendre = (ms) => new Promise((f) => setTimeout(f, ms));
/* joue un mouvement et attend sa fin ; animations coupées : rien ne bouge */
const bouge = (el, images, duree, plus = {}) => calme() || !el ? Promise.resolve() : el.animate(images, { duration: duree, easing: "ease-out", ...plus }).finished.catch(() => {});
/* geste du personnage en 3D (pokemon3d.js) : "attaque", "touche", "ko" ou "joie" ; sans 3D, seul le mouvement de l'image se voit */
const geste = (el, nom) => { if (!calme()) window.vivant?.(el, nom); };
const hasard = (a, b) => a + Math.random() * (b - a);
const melanger = (t) => { t = [...t]; for (let i = t.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [t[i], t[j]] = [t[j], t[i]]; } return t; };
/* petits éclats (feuilles, étoiles) qui partent d'un point de la scène */
function eclats(x, y, n, genre, portee = 90) {
  if (calme()) return;
  for (let i = 0; i < n; i++) {
    const e = document.createElement("i"), a = hasard(-Math.PI, 0), d = portee * hasard(.5, 1.2); e.className = "eclat " + genre; e.style.left = x + "px"; e.style.top = y + "px"; scene.append(e);
    e.animate([{ transform: `rotate(${hasard(0, 360)}deg) scale(${hasard(.6, 1.2)})` }, { offset: .45, transform: `translate(${Math.cos(a) * d}px,${Math.sin(a) * d}px) rotate(${hasard(0, 500)}deg)` }, { opacity: 0, transform: `translate(${Math.cos(a) * d * 1.25}px,${Math.sin(a) * d + 95}px) rotate(${hasard(200, 900)}deg)` }], { duration: hasard(700, 1200), easing: "ease-out" }).finished.catch(() => {}).then(() => e.remove());
  }
}

/* ---------- petits composants ---------- */
const FLECHE = `<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="28"/><path d="M19 32h25M34 21l11 11-11 11"/></svg>`;
const suivant = (v) => v ? `<button type="button" class="fleche suiv" data-vers="${v}" aria-label="Page suivante">${FLECHE}</button>` : "";
const precedent = (v) => v ? `<button type="button" class="fleche prec" data-vers="${v}" aria-label="Page précédente">${FLECHE}</button>` : "";
const boite = (qui, texte, actions = "", cls = "") => `<div class="boite ${cls}">${qui ? `<b class="qui">${qui}</b>` : ""}<p role="status">${texte}</p>${actions ? `<div class="actions">${actions}</div>` : ""}</div>`;
const nature = `<div class="rayons" aria-hidden="true"><i></i><i></i><i></i></div><div class="feuillage" aria-hidden="true">${Array.from({ length: 9 }, (_, i) => `<i style="--x:${(i * 151 + 60) % 1280}px;--t:${11 + i * 7 % 9}s;--r:${-(i * 3.7 % 17)}s;--e:${(.7 + i * .37 % .6).toFixed(2)}"></i>`).join("")}</div>`;
const nappe = (cls) => `<div class="brume ${cls}" aria-hidden="true"><i></i></div>`; // brouillard qui défile lentement
/* décor d'une zone. À la baie, le ciel est à part : les nuages passent derrière les falaises, et la vague va et vient au bord. */
const AMBIANCES = {
  foret: { ciel: "", ecume: () => "", devant: nature },
  baie: { ciel: `<div class="voute" aria-hidden="true"><i></i></div>`, ecume: (f) => `<img class="fond ecume ${f ? "arene" : ""}" src="${img(`baie-${f}ecume`)}" alt="">`, devant: `<div class="reflets" aria-hidden="true">${Array.from({ length: 14 }, (_, i) => `<i style="--x:${(i * 197 + 40) % 1000}px;--y:${(i * 53) % 150}px;--r:${-(i * 1.3 % 5)}s"></i>`).join("")}</div>` },
  montagne: { ciel: "", ecume: (f) => f ? nappe("arriere") : "", devant: `<div class="flocons" aria-hidden="true">${Array.from({ length: 34 }, (_, i) => `<i style="--x:${(i * 211 + 30) % 1330}px;--t:${9 + i * 5 % 9}s;--r:${-(i * 2.9 % 18)}s;--e:${4 + i * 3 % 6}px;--d:${-70 + i * 37 % 110}px"></i>`).join("")}</div>` },
};
/* Roucarnage vole vraiment : ses 16 positions, fabriquées en 3D par outils/pokemon/animer.py, défilent (.envol dans style.css) */
const dessine = (p) => p === "roucarnage" ? `<i class="envol" aria-hidden="true"></i>` : `<img src="${img(p)}" alt="">`;
const arene = (z) => { const a = AMBIANCES[z.decor]; return `${a.ciel}<img class="fond arene" src="${img(z.decor + "-combat")}" alt="">${a.ecume("combat-")}${a.devant}`; };
const flou = (z) => `<div class="fond flou">${AMBIANCES[z.decor].ciel}<img class="fond" src="${img(z.decor + "-fond")}" alt=""></div>`;
/* niveau d'Évoli : un de plus par question de chaque combat gagné ; vie qui lui reste après n bonnes réponses */
const niveauEvoli = () => partie.gagnes.reduce((n, z) => n + SCENES[ZONES[z].combat].questions.length, COMBAT.depart);
const niv = (n) => COMBAT.niveau.replace("%n", n);
const vieEvoli = (s, n) => s.ripostes.slice(0, n).reduce((v, r) => v - r[1], 100);
const barre = (nom, cls, pv, n) => `<div class="vie ${cls}"><b>${nom}</b><span>${niv(n)}</span><div class="jauge" role="img" aria-label="Vie de ${nom}"><i style="width:${pv}%" class="${niveauVie(pv)}"></i></div>${cls === "moi" ? `<div class="exp" aria-hidden="true"><i></i></div>` : ""}</div>`;
const niveauVie = (pv) => pv > 50 ? "" : pv > 25 ? "moyen" : "bas";
function regler(cls, pv) { const i = q(`.vie.${cls} .jauge i`); i.style.width = pv + "%"; i.className = niveauVie(pv); }

/* compteur : une case par Pokémon de la zone ; trouvé, il s'y affiche et rouvre son document */
const compteur = (z) => { const n = z.docs.filter((d) => partie.trouves.includes(d)).length;
  return `<h1>${z.nom}</h1><p>Pokémon trouvés : <b>${n} sur ${z.docs.length}</b></p><div class="cases">${z.docs.map((d) => partie.trouves.includes(d)
    ? `<button type="button" class="${partie.lus.includes(d) ? "lu" : "a-lire"}" data-vers="${d}" aria-label="${NOMS[d]}, Document ${SCENES[d].numero}, ${partie.lus.includes(d) ? "déjà lu" : "à lire"}"><img src="${img(d)}" alt=""><small>Doc. ${SCENES[d].numero}</small></button>`
    : `<span aria-hidden="true">?</span>`).join("")}</div>`; };

const FIGURES = {
  stades: (f) => f.rangees.map((r) => `<section class="stades ${r.photo ? "photos" : ""}"><h2>${r.titre}</h2><div>${r.images.map(([i, nom], k) => `${k ? `<i class="vers" aria-hidden="true"></i>` : ""}<figure><img src="${img(i)}" alt=""><figcaption>${nom}</figcaption></figure>`).join("")}</div></section>`).join(""),
  duo: (f) => `<div class="duo">${f.images.map(([i, nom, photo]) => `<figure class="${photo ? "photo" : ""} ${i}"><img src="${img(i)}" alt=""><figcaption>${nom}</figcaption></figure>`).join("")}</div>`,
  generations: (f, m = 0) => `<div class="milieu"><span aria-hidden="true">${MILIEUX[m]}</span><p role="status">${f.milieux[m]}</p><button type="button" class="bouton changer">${f.changer[m]}</button></div><ol class="etapes pinsons">${(m ? f.ensuite : f.etapes).map((t, i) => `<li><span class="dessin" aria-hidden="true">${m ? PINSONS_APRES[i] : PINSONS[i]}</span><span>${t}</span></li>`).join("")}</ol>`,
  derive: (f) => `<div class="duo derive">${f.images.map(([i, nom]) => `<figure><img src="${img(i)}" alt=""><figcaption>${nom}</figcaption></figure>`).join("")}</div>
    <div class="courbes"><h2>${f.titre}</h2><svg viewBox="0 0 520 200" role="img" aria-label="${f.alt}">${[0, 50, 100].map((v) => `<path class="grille" d="M58 ${168 - v * 1.55}H510"/><text x="50" y="${174 - v * 1.55}" text-anchor="end">${v} %</text>`).join("")}<text x="284" y="194" text-anchor="middle">${f.axe}</text><path class="grande"/><path class="petite"/></svg>
    <p><span class="petite">${f.petite}</span><span class="grande">${f.grande}</span><button type="button" class="bouton relancer">${f.bouton}</button></p></div>`,
  speciation: (f) => `<ol class="etapes">${f.etapes.map((t, i) => `<li><span class="dessin" aria-hidden="true">${POPULATIONS[i]}</span><span>${t}</span></li>`).join("")}</ol>`,
};
/* spéciation en quatre dessins : la couleur et la forme des points s'éloignent peu à peu */
const POPULATIONS = (() => {
  const pts = [[-34, -10], [-22, 9], [-15, -17], [-5, 1], [2, 16], [6, -12], [16, 6], [22, -14], [31, 8], [38, -5]];
  const rond = (cx, rx) => `<ellipse cx="${cx}" cy="34" rx="${rx}" ry="30" fill="#fff" stroke="#a9b8c1" stroke-width="2"/>`;
  const groupe = (cx, k, c, carre) => pts.map(([x, y]) => carre ? `<rect x="${cx + x * k - 4.6}" y="${29.4 + y}" width="9.2" height="9.2" rx="1.5" fill="${c}"/>` : `<circle cx="${cx + x * k}" cy="${34 + y}" r="5.2" fill="${c}"/>`).join("");
  const svg = (t) => `<svg viewBox="0 0 230 68">${t}</svg>`, deux = (a, b, carre) => svg(rond(56, 52) + rond(174, 52) + groupe(56, 1, a) + groupe(174, 1, b, carre));
  return [svg(rond(115, 93) + groupe(74, 1, "#f08a24") + groupe(157, 1, "#f08a24")), deux("#f08a24", "#f08a24"), deux("#de5f33", "#b9a233"), deux("#b3202a", "#2f6fb5", true)];
})();

/* dérive génétique, vraiment tirée au sort : à chaque génération, les 2 × n allèles sont tirés au hasard parmi ceux de la précédente (modèle de Wright et Fisher) */
function deriver(n, generations = 40) {
  const t = [.5]; for (let g = 0; g < generations; g++) { let k = 0; for (let i = 0; i < 2 * n; i++) if (Math.random() < t[g]) k++; t.push(k / (2 * n)); }
  return t;
}

/* sélection naturelle en trois dessins : les pinsons au gros bec (orange) sont de plus en plus nombreux. Exemple simplifié, sans mesure réelle. */
const [PINSONS, PINSONS_APRES] = (() => {
  const bec = { gros: `<path d="M20 15 41 26 20 33z" fill="#f08a24" stroke="#7a3d07" stroke-width="1.5" stroke-linejoin="round"/>`, fin: `<path d="M21 21 41 24 21 27z" fill="#8fa3ae" stroke="#46555e" stroke-width="1.2" stroke-linejoin="round"/>` };
  const pinson = (x, y, b) => `<g transform="translate(${x} ${y})"><path d="M-30 38 -14 28-6 44z" fill="#4b3a30"/><ellipse cx="2" cy="38" rx="19" ry="14" fill="#6b5445"/><circle cx="13" cy="22" r="12.5" fill="#5a463a"/>${bec[b]}<circle cx="16" cy="19" r="2.6" fill="#fff"/><circle cx="16.6" cy="19" r="1.5" fill="#111"/></g>`;
  return [["gfffgfff", "gfgfgfgf", "ggggfggg"], ["ggggfggg", "gfgfgfgf", "fffgffff"]].map((suite) => suite.map((l) => `<svg viewBox="0 0 400 118">${[...l].map((b, i) => pinson(50 + i % 4 * 96, i < 4 ? 2 : 60, b === "g" ? "gros" : "fin")).join("")}</svg>`));
})();
/* ce qu'il y a à manger sur l'île : cinq fruits à coque et un insecte, puis l'inverse */
const MILIEUX = (() => {
  const noix = `<path d="M-15 2C-15-12-6-17 0-19 6-17 15-12 15 2 15 13 7 17 0 17S-15 13-15 2z" fill="#a9682f" stroke="#5f3511" stroke-width="2"/><path d="M0-18C-5-6-5 6 0 16M0-18C5-6 5 6 0 16" fill="none" stroke="#5f3511" stroke-width="1.6"/>`;
  const insecte = `<path d="M-9-6-17-12M-10 1H-19M-9 7-16 13M9-6 17-12M10 1H19M9 7 16 13" stroke="#1f3b2b" stroke-width="2.4" stroke-linecap="round"/><ellipse cy="2" rx="10" ry="13" fill="#2f8a55" stroke="#1f3b2b" stroke-width="2"/><path d="M0-9V15" stroke="#1f3b2b" stroke-width="2"/><circle cy="-13" r="5.5" fill="#1f3b2b"/>`;
  return ["nnnnni", "niiiii"].map((l) => `<svg viewBox="0 0 300 44">${[...l].map((x, i) => `<g transform="translate(${27 + i * 49} 23)">${x === "n" ? noix : insecte}</g>`).join("")}</svg>`);
})();

/* un Pokémon de la zone, caché tant que l'élève ne l'a pas trouvé */
const trouvable = ({ poke, sort: [mx, bas, h] }, la) => `<button type="button" class="poke ${poke}" ${la ? "" : "hidden"} data-vers="${poke}" style="left:${mx}px;top:${bas - h}px;height:${h}px" aria-label="${NOMS[poke]}, rouvrir son document">${dessine(poke)}<span class="nom">${NOMS[poke]}</span></button>`;

/* un Pokémon qui reste au loin tant que le document « apres » n'est pas lu : Roucarnage (Darwin) vient après Girafarig (Lamarck) */
const aPortee = (c) => !c.apres || partie.lus.includes(c.apres);

const choixNiveau = (s) => `<h2>${s.choix}</h2><div class="niveaux">${Object.entries(NIVEAUX).map(([n, z]) => `<button type="button" class="bouton fort" data-niveau="${n}">${n}<small>${z.length} zones à explorer</small></button>`).join("")}</div>${partie.page ? `<button type="button" class="bouton retour">${s.retour}</button>` : ""}`;
const BALL = `<svg viewBox="0 0 80 80" aria-hidden="true"><circle cx="40" cy="40" r="40" fill="#fff"/><path d="M0 40a40 40 0 0 1 80 0z" fill="#d8434c"/><path d="M0 40h80" stroke="#22303a" stroke-width="7"/><circle cx="40" cy="40" r="12" fill="#fff" stroke="#22303a" stroke-width="6"/></svg>`;
const CADENAS = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 11V8a5 5 0 0 1 10 0v3" fill="none" stroke="currentColor" stroke-width="3"/><rect x="4" y="10.5" width="16" height="11" rx="2.5" fill="currentColor"/></svg>`;
const COCHE = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 5 5 9-11" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>`;

/* ---------- le labo ---------- */
const pokemonNom = (p) => PIERRES[p]?.[2] || "Évoli";
/* le tableau des questions de rappel : trois photos, un arbre de parenté, ou Évoli et ses évolutions */
const HOMME = `<svg viewBox="0 0 160 120" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="160" height="120" fill="#dff3ee"/><circle cx="80" cy="43" r="23" fill="#2f6170"/><path d="M34 120c0-34 18-49 46-49s46 15 46 49z" fill="#2f6170"/></svg>`;
const TRAITS = {
  photos: "",
  arbre: `<svg class="branches" viewBox="0 0 540 118" aria-hidden="true"><path d="M270 116V96M270 96 80 4M270 96 460 4M365 50 270 4"/><circle cx="270" cy="96" r="7"/><circle class="point" cx="365" cy="50" r="12"/></svg>`,
  evoli: `<svg class="branches" viewBox="0 0 540 60" aria-hidden="true"><path d="M270 58 80 4M270 58V4M270 58 460 4"/></svg><figure class="base"><img src="${img("evoli")}" alt=""><figcaption>Évoli</figcaption></figure>`,
};
const tableau = (t) => `<h2>${t.titre}</h2><div class="tableau ${t.genre}"><div class="especes">${t.images.map(([i, nom]) => `<figure>${i === "homme" ? HOMME : `<img src="${img(i)}" alt="">`}<figcaption>${nom}</figcaption></figure>`).join("")}</div>${TRAITS[t.genre]}</div>`;
/* une question et ses quatre réponses, mélangées */
const question = (quest, n, total) => `<div class="enonce">${total > 1 ? `<small>Question ${n + 1} sur ${total}</small>` : ""}<p tabindex="-1">${quest.q}</p></div><div class="attaques ${quest.r.some((r) => r.length > 45) ? "longues" : ""}">${melanger(quest.r.map((r, i) => [r, i])).map(([r, i]) => `<button type="button" class="reponse" data-r="${i}">${r}</button>`).join("")}</div>`;
/* le grand écran */
const ECRANS = {
  tableau: (s) => tableau(s.tableau),
  bienvenue: (s) => `<h2 class="reussi">${s.bienvenue.titre}</h2><div class="rang-images parade">${s.bienvenue.images.map((i) => `<img src="${img(i)}" alt="${NOMS[i] || ""}">`).join("")}</div>`,
  mondes: (s) => `<div class="rang-images mondes">${s.mondes.map(([i, nom]) => `<figure><img src="${img(i)}" alt=""><figcaption>${nom}</figcaption></figure>`).join("")}</div>`,
  mission: (s) => `<h2 class="reussi">${s.mission.titre}</h2><p class="probleme">${s.mission.question}</p>`,
  evoli: (s) => `<div class="fiche-evoli"><img src="${img("evoli")}" alt=""><div><h2>${s.evoli.titre}</h2><ul>${s.evoli.traits.map((t) => `<li>${t}</li>`).join("")}</ul></div></div>`,
  evolutions: (s) => `<h2>${s.evolutions.titre}</h2><div class="rang-images parente">${s.evolutions.images.map(([i, nom]) => `<figure><img src="${img(i)}" alt=""><figcaption>${nom}</figcaption></figure>`).join("")}</div>`,
  decouvertes: () => { const l = pagesLabo().filter((p) => SCENES[p].type === "ecrire"); return `<h2>${LABO.titre}</h2><ol class="trouvailles">${l.map((p) => { const la = partie.decouvertes.includes(p); return `<li class="${la ? "la" : ""} ${la && p === partie.decouvertes.at(-1) ? "neuf" : ""}"><small>${ZONES[SCENES[p].lieu].nom}</small><b>${la ? SCENES[p].mot[0].toUpperCase() + SCENES[p].mot.slice(1) : "?"}</b></li>`; }).join("")}</ol>`; },
  lignee: (s) => `<h2>${s.lignee.titre}</h2><div class="rang-images lignee">${s.lignee.images.map(([i, nom, niv]) => `${niv ? `<span class="passage">${niv}<i class="vers" aria-hidden="true"></i></span>` : ""}<figure><img src="${img(i)}" alt=""><figcaption>${nom}</figcaption></figure>`).join("")}</div>`,
  savants: (s) => `<h2>${s.savants.titre}</h2><div class="rang-images savants">${s.savants.images.map(([i, nom]) => `<figure><img src="${img(i)}" alt=""><figcaption>${nom}</figcaption></figure>`).join("")}</div>`,
  pierres: () => `<div class="rang-images pierres">${Object.values(PIERRES).map(([i, nom]) => `<figure><img src="${img(i)}" alt=""><figcaption>${nom}</figcaption></figure>`).join("")}</div>`,
  choix: (s) => `<h2 class="reussi">${s.choix.titre}</h2><p>${s.choix.question}</p><div class="offres">${Object.entries(PIERRES).map(([p, [i, nom]]) => `<button type="button" class="bouton" data-choix="${p}"><img src="${img(i)}" alt="">${nom}</button>`).join("")}<button type="button" class="bouton" data-choix="evoli"><img src="${img("evoli")}" alt="">${LABO.garder}</button></div>`,
  ecrire: (s) => `<form><label for="champ">${s.question}</label><div><input id="champ" type="text" maxlength="40" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false" placeholder="${LABO.champ}" value="${partie.decouvertes.includes(s.id) ? s.mot : ""}"><button class="bouton fort">${LABO.valider}</button></div><p class="verdict" role="status"></p></form>`,
};
const auLabo = (s) => `<img class="fond" src="${img("labo-fond")}" alt="Le labo du professeur Chen"><div class="ecran-labo ${s.ecran || "saisie"}">${ECRANS[s.ecran || "ecrire"](s)}</div>
    <div class="evoli-labo"><i aria-hidden="true"></i><img src="${img("evoli")}" alt="Évoli"></div>${s.moumouton ? `<div class="moumouton"><i aria-hidden="true"></i><img src="${img("moumouton")}" alt=""><span class="nom">${s.moumouton}</span></div>` : ""}
    <img class="chen" src="${img("chen")}" alt="Le professeur Chen">${boite(CHEN, s.texte, s.accepter ? `<button type="button" class="bouton fort accepter" data-vers="${s.suivant}">${s.accepter}</button>` : "", "bas")}${s.type === "mission" ? "" : `<button type="button" class="bouton vers-carte" data-vers="carte">Carte</button>`}${precedent(auNiveau(s.precedent))}${s.type === "ecrire" && !partie.decouvertes.includes(s.id) || s.accepter ? "" : suivant(auNiveau(s.suivant))}`;
/* la réponse écrite : seul le mot compte. « La Selection naturele » est accepté. */
const simplifier = (t) => t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z]+/g, " ").trim().replace(/^(la|le|les|l|une|un|des) /, "").replace(/s\b/g, "");
function proche(a, b) { // au plus une lettre en trop, oubliée ou fausse
  if (Math.abs(a.length - b.length) > 1) return false;
  let i = 0; while (i < a.length && a[i] === b[i]) i++;
  return a === b || a.slice(i + 1) === b.slice(i + 1) || a.slice(i) === b.slice(i + 1) || a.slice(i + 1) === b.slice(i);
}
/* petits dessins du bilan */
const DESSINS = {
  speciation: () => POPULATIONS[0] + FLECHE_BAS + POPULATIONS[3],
  selection: () => PINSONS[0] + FLECHE_BAS + PINSONS[2],
  derive: () => { const c = (n) => deriver(n).map((v, x) => `${x ? "L" : "M"}${10 + x * 9.5} ${(110 - v * 100).toFixed(1)}`).join(""); let p; do p = c(10); while (Math.abs(+p.split(" ").at(-1) - 60) < 25); // un tirage où la dérive se voit
    return `<svg class="courbes" viewBox="0 0 400 118"><path class="grille" d="M10 10H390M10 60H390M10 110H390"/><path class="grande" d="${c(1000)}"/><path class="petite" d="${p}"/></svg><p class="legende"><span class="petite">Petite population</span><span class="grande">Grande population</span></p>`; },
};
const FLECHE_BAS = `<i class="vers bas-vers" aria-hidden="true"></i>`;

/* ---------- types de pages ---------- */
const RENDU = {
  titre: (s) => `${AMBIANCES.baie.ciel}<div class="plan" style="--p:5"><img class="fond" src="${img("accueil-fond")}" alt="Kalos vue d'une colline fleurie : la forêt, la ville d'Illumis et sa tour, les montagnes et la baie"></div>
    <div class="oiseau">${dessine("roucarnage")}</div><div class="heros"><i aria-hidden="true"></i><img src="${img("evoli")}" alt="Évoli"></div>
    <div class="plan" style="--p:26"><img class="fond devant" src="${img("accueil-devant")}" alt=""></div><div class="titre-jeu"><h1>Pokémon <span>Évolution</span></h1></div>
    <div class="signature"><b>${s.auteur}</b><br>${s.college}</div>
    <div class="depart">${partie.page ? `<button type="button" class="bouton fort" data-vers="${partie.page}">Reprendre <small>en ${partie.niveau}</small></button><button type="button" class="bouton neuve">Nouvelle partie</button>` : choixNiveau(s)}</div>`,

  avertissement: (s) => `<div class="fond flou">${AMBIANCES.baie.ciel}<img class="fond" src="${img("accueil-fond")}" alt=""></div><section class="avert"><h1>${s.titre}</h1>${AVANT}${AVERTISSEMENT}${APRES}<button type="button" class="bouton fort" data-vers="${s.suivant}">${s.bouton}</button></section>`,

  /* la carte : le chemin déjà fait, les repères, Évoli et le carnet de route */
  carte: (s) => { const l = etapes(), ici = aFaire(), rang = l.indexOf(ici), trace = (de, a, cls) => `<path class="${cls}" d="${CHEMINS[de + "-" + a]}"/>`;
    return `<div class="terre"><img class="fond kalos" src="${img("carte-kalos")}" alt="La carte de Kalos">
      <div class="brume" aria-hidden="true"><i></i></div>
      <svg class="chemins" viewBox="0 0 1280 720" aria-hidden="true"><mask id="cache" maskUnits="userSpaceOnUse" x="0" y="0" width="1280" height="720"><path class="revele" d="${CHEMINS[(l[rang - 1] || "") + "-" + ici]}"/></mask>${l.slice(0, rang + 1).map((e, i) => { const n = l[i - 1] || ""; return `<g ${e === ici ? `mask="url(#cache)"` : ""}>${trace(n, e, "dessous")}${trace(n, e, "points")}</g>`; }).join("")}</svg>
      ${l.map((e, i) => { const r = REPERES[e], etat = i < rang ? "fait" : i === rang ? "ouvert" : "ferme";
        return `<button type="button" class="repere ${etat}" data-etape="${e}" style="left:${r.place[0]}px;top:${r.place[1]}px" aria-label="${i + 1}. ${r.nom}, ${{ fait: "terminé", ouvert: "à explorer", ferme: "fermé pour l'instant" }[etat]}"><span class="medaille">${r.image ? `<img src="${img(r.image)}" alt="" draggable="false">` : BALL}</span><b class="rang">${i + 1}</b>${etat === "ouvert" ? "" : `<i class="etat">${etat === "fait" ? COCHE : CADENAS}</i>`}<span class="lieu">${r.nom}</span></button>`; }).join("")}
      <div class="voyageur" aria-hidden="true"><i></i><img src="${img("evoli")}" alt=""><b>${niv(niveauEvoli())}</b></div></div>
    <div class="carnet"><h1>${s.titre} <small>${partie.niveau}</small></h1><p role="status"></p><button type="button" class="bouton fort entrer">${s.entrer}</button><div><button type="button" class="bouton kalos-plus">${s.plus.bouton}</button>${s.essai && ici !== "labo" && ["localhost", "127.0.0.1"].includes(location.hostname) ? `<button type="button" class="bouton essai">${s.essai}</button>` : ""}</div></div>`; },

  recherche: (s) => { const z = ZONES[s.zone];
    const a = AMBIANCES[z.decor];
    return `${a.ciel}<div class="plan" style="--p:5"><img class="fond" src="${img(z.decor + "-fond")}" alt="">${a.ecume("")}</div>${a.devant}` + z.caches.map((c, i) => {
      const [x, y, l] = c.place || [], la = partie.trouves.includes(c.poke), h = c.sort?.[2];
      if (c.genre === "brume") return `<div class="plan cache ${la ? "trouve" : ""}" style="--p:${8 + i * 2}" data-n="${i}" data-voile="${la ? 0 : c.fuites.length + 1}">${nappe("arriere")}
        ${la ? "" : `<button type="button" class="guet" aria-label="Regarder dans le brouillard, au-dessus du lac"></button><button type="button" class="ombre-brume" tabindex="-1" aria-hidden="true"><img src="${img(c.poke)}" alt="" draggable="false"></button><p class="invisible" role="status"></p>`}
        <i class="aura" aria-hidden="true"></i>${nappe("avant")}${trouvable(c, la)}</div>`;
      return `<div class="plan cache ${la ? "trouve" : ""}" style="--p:${8 + i * 2}" data-n="${i}">
        ${c.poke ? trouvable(c, la) : ""}
        ${c.genre === "ciel" && !la ? `<button type="button" class="buisson ciel ${aPortee(c) ? "pres" : "loin"}" style="left:${x}px;top:${y}px;width:${l}px" aria-label="Regarder ${c.nom}">${dessine(c.poke)}</button>` : ""}
        ${c.genre === "mer" && !la ? `<button type="button" class="buisson habite ${c.genre}" style="left:${x}px;top:${y}px;width:${l}px" aria-label="Regarder ${c.nom}"><img src="${img(c.poke)}" alt="" draggable="false"></button>` : ""}
        ${c.poke && !la && !c.genre ? `<img class="indice ${c.poke}" src="${img(c.poke)}" alt="" style="left:${x + l / 2}px;top:${y}px;height:${h * .8}px">` : ""}
        ${c.genre ? "" : `<button type="button" class="buisson ${c.poke && !la ? "habite" : ""}" style="left:${x}px;top:${y}px;width:${l}px" aria-label="Fouiller ${c.nom}"><img src="${img(c.image)}" alt="" draggable="false"></button>`}</div>`; }).join("")
      + `<button type="button" class="dresseur" aria-label="Parler à ${s.qui}"><img src="${img(s.image)}" alt="" draggable="false"></button><div class="plan" style="--p:26"><img class="fond devant" src="${img(z.decor + "-devant")}" alt=""></div>
      <div class="compteur">${compteur(z)}</div><button type="button" class="bouton vers-carte" data-vers="carte">Carte</button><div class="parole"></div>`; },

  document: (s) => { const pages = Object.values(SCENES).filter((x) => x.type === "document" && x.numero === s.numero && x.zone === s.zone);
    return `${flou(ZONES[s.zone])}<article class="pokedex">
      <header><i class="lentille" aria-hidden="true"></i><i class="voyant r" aria-hidden="true"></i><i class="voyant j" aria-hidden="true"></i><i class="voyant v" aria-hidden="true"></i><h1><small>Document ${s.numero}</small> ${s.titre}</h1>${pages.length > 1 ? `<span class="pages">Page ${pages.indexOf(s) + 1} sur ${pages.length}</span>` : ""}<button type="button" class="fermer-doc" data-vers="${partie.retour || s.zone}" aria-label="Fermer le Pokédex">×</button></header>
      ${s.compare ? `<div class="ecran compare"><h2>${s.sous}</h2><table><thead><tr>${s.compare.colonnes.map(([t, images, alt]) => `<th scope="col"><span class="vignettes" ${images[1] ? `role="img" aria-label="${alt}"` : ""}>${images.map((i) => `<img src="${img(i)}" alt="${images[1] ? "" : alt}" class="${i.startsWith("photo") ? "photo" : ""}">`).join("")}</span>${t}</th>`).join("")}</tr></thead><tbody>${s.compare.lignes.map((l) => `<tr>${l.map((c) => `<td>${c}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`
        : `<div class="ecran figure">${FIGURES[s.figure.genre](s.figure)}</div><div class="ecran texte">${s.sous ? `<h2>${s.sous}</h2>` : ""}${s.texte}</div>`}
      <div class="bas">${s.precedent ? `<button type="button" class="bouton prec" data-vers="${s.precedent}">Page précédente</button>` : ""}${s.plus ? `<button type="button" class="bouton plus">En savoir plus <small>facultatif</small></button>` : ""}${s.video ? `<button type="button" class="bouton voir"><i aria-hidden="true"></i>Voir la vidéo <small>${s.video.duree}</small></button>` : ""}<button type="button" class="bouton fort suiv" data-vers="${s.suivant || partie.retour || s.zone}">${s.suivant ? "Page suivante" : partie.retour ? "Retour à la correction" : "J'ai lu le document"}</button></div></article>`; },

  combat: (s) => { const fait = partie.combat[s.zone] || 0, [adv, nomAdv] = s.adversaire;
    return `${arene(ZONES[s.zone])}<img class="dresseur-combat" src="${img(s.image)}" alt="${s.qui}">
      <div class="creature lui"><i class="ombre"></i><img src="${img(adv)}" alt="${nomAdv}"></div><div class="creature moi"><i class="ombre"></i><img src="${img("evoli")}" alt="Évoli"></div>
      ${barre("Évoli", "moi", vieEvoli(s, fait), niveauEvoli())}${barre(nomAdv, "lui", 100 - 100 * fait / s.questions.length, s.force)}<div class="eclair" aria-hidden="true"></div>
      <button type="button" class="bouton fuite" data-vers="${s.zone}">${COMBAT.fuite}</button><div class="commandes"></div>`; },

  dialogue: (s) => `${arene(ZONES[s.zone])}<img class="dresseur-grand" src="${img(s.image)}" alt="${s.qui}">${boite(s.qui, s.selon?.[partie.niveau] || s.texte, "", "bas")}${precedent(s.precedent)}${suivant(s.suivant)}`,

  labo: auLabo, ecrire: auLabo, mission: auLabo,

  /* questions de rappel : le tableau sur le grand écran, les réponses en bas, comme dans un combat */
  rappel: (s) => `<img class="fond" src="${img("labo-fond")}" alt="Le labo du professeur Chen"><div class="ecran-labo"></div><div class="evoli-labo"><i aria-hidden="true"></i><img src="${img("evoli")}" alt="Évoli"></div><img class="chen" src="${img("chen")}" alt="Le professeur Chen"><div class="commandes"></div>${s.type === "piege" ? `<button type="button" class="bouton vers-carte" data-vers="carte">Carte</button>` : ""}`,
  piege: (s) => RENDU.rappel(s),

  evolution: (s) => { const p = partie.choix, nom = pokemonNom(p);
    return `<div class="fond flou"><img class="fond" src="${img("labo-fond")}" alt=""></div><div class="halo ${p}" aria-hidden="true"><i></i></div>
      <div class="mue ${p}"><i class="ombre"></i><img class="avant" src="${img("evoli")}" alt="Évoli">${PIERRES[p] ? `<img class="apres" src="${img(p)}" alt="${nom}">` : ""}</div>
      ${boite("", (PIERRES[p] ? s.fini.replace("%s", nom) : s.garde), "", "bas")}${precedent(s.precedent)}${suivant(s.suivant)}`; },

  bilan: (s) => { const l = s.notions.filter((n) => !n.niveau || n.niveau === partie.niveau);
    return `<div class="fond flou"><img class="fond" src="${img("labo-fond")}" alt=""></div><header class="entete"><h1>${s.titre}</h1><p>${s.sous}</p></header>
      <div class="notions n${l.length}">${l.map((n) => `<section><h2>${n.nom}</h2><div class="croquis" aria-hidden="true">${DESSINS[n.dessin]()}</div><p>${n.texte}</p></section>`).join("")}</div>
      <div class="note-evoli"><img src="${img(PIERRES[partie.choix] ? partie.choix : "evoli")}" alt=""><p>${s.evoli}</p></div>${precedent(s.precedent)}${suivant(s.suivant)}`; },

  fiche: (s) => `<div class="fond flou"><img class="fond" src="${img("labo-fond")}" alt=""></div><header class="entete"><h1>${s.titre}</h1><p>${s.texte}</p></header>
    <div class="relire">${NIVEAUX[partie.niveau].flatMap((z) => ZONES[z].docs).map((d) => `<button type="button" class="bouton" data-relire="${d}"><img src="${img(d)}" alt=""><span><b>Document ${SCENES[d].numero}</b>${s.themes[d]}</span></button>`).join("")}</div>
    <p class="merci"><img src="${img(PIERRES[partie.choix] ? partie.choix : "evoli")}" alt="">${s.merci}<button type="button" class="bouton fort" data-vers="bonus">${SCENES.bonus.bouton}</button></p>${ILE.encart(CLE)}${precedent(s.precedent)}`,
  bonus: () => `<div class="bonus"></div>`,

  soin: (s) => `<img class="fond" src="${img(s.image)}" alt="L'infirmière Joëlle, au comptoir du centre Pokémon"><div class="chrono"><img src="${img("evoli")}" alt=""><strong role="timer">00:${String(s.secondes).padStart(2, "0")}</strong><div class="jauge"><i style="width:0"></i></div></div>${boite(s.qui, s.attente, "", "bas")}`,

};

/* texte écrit au fil de la parole, une seule fois par page ; un clic l'affiche en entier */
let finirTexte = null;
const dits = new Set();
function parler(p) {
  finirTexte?.();
  if (!p || dits.has(p.textContent) || calme() || !window.Highlight || !CSS.highlights) return;
  dits.add(p.textContent);
  const noeuds = [], w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); while (w.nextNode()) noeuds.push(w.currentNode);
  const lettres = noeuds.flatMap((n) => [...n.data].map((c, i) => [n, i, c]));
  let t = 250; const quand = lettres.map(([, , c], i) => { const a = t; t += 17 + (/[.?!,:]/.test(c) && !/[.?!]/.test(lettres[i + 1]?.[2] || "") ? 130 : 0); return a; });
  const debut = performance.now(), fin = noeuds.at(-1); let image, dites = -1;
  finirTexte = () => { cancelAnimationFrame(image); CSS.highlights.delete("pas-dit"); finirTexte = null; };
  const avancer = () => {
    const passe = performance.now() - debut; let n = Math.max(dites, 0);
    while (n < quand.length && quand[n] <= passe) n++;
    if (n >= quand.length) { finirTexte(); return; }
    if (n !== dites) { dites = n; const r = new Range(); r.setStart(lettres[n][0], lettres[n][1]); r.setEnd(fin, fin.length); CSS.highlights.set("pas-dit", new Highlight(r)); }
    image = requestAnimationFrame(avancer);
  };
  avancer();
}

function nouvellePartie(niveau = "") { partie = { ...vierge(), niveau }; sauver(); dits.clear(); }

/* le décor glisse un peu avec la souris, chaque plan à sa vitesse ; rend de quoi l'arrêter */
function suivreSouris() {
  const souris = (e) => { if (e.pointerType !== "mouse" || calme() || PIVOT.oui) return; const r = scene.getBoundingClientRect(); scene.style.setProperty("--mx", ((e.clientX - r.left) / r.width * 2 - 1).toFixed(3)); scene.style.setProperty("--my", ((e.clientY - r.top) / r.height * 2 - 1).toFixed(3)); };
  scene.addEventListener("pointermove", souris); return () => scene.removeEventListener("pointermove", souris);
}

const ACTIONS = {
  titre(s) {
    const d = q(".depart"), retour = d.innerHTML;
    const brancher = () => {
      const b = d.querySelector(".neuve"); if (b) b.onclick = () => { d.innerHTML = choixNiveau(s); brancher(); d.querySelector("button").focus({ preventScroll: true }); };
      const r = d.querySelector(".retour"); if (r) r.onclick = () => { d.innerHTML = retour; brancher(); d.querySelector("button").focus({ preventScroll: true }); };
      d.querySelectorAll("[data-niveau]").forEach((n) => n.onclick = () => { nouvellePartie(n.dataset.niveau); aller(s.suivant); }); // l'ancienne partie n'est effacée qu'ici
    };
    brancher(); nettoyer = suivreSouris();
  },

  /* Évoli marche une seule fois jusqu'à la prochaine étape ; revenir sur la carte le retrouve arrivé */
  carte(s) {
    let parti = false, pas; nettoyer = () => { parti = true; cancelAnimationFrame(pas); };
    const ici = aFaire(), l = etapes(), dernier = l[l.indexOf(ici) - 1] || "", evoli = q(".voyageur"), chemin = q(".revele"), terre = q(".terre"), dit = q(".carnet p"), long = chemin.getTotalLength();
    const dire = (t) => { finirTexte?.(); dit.innerHTML = t; parler(dit); };
    const poser = (k) => { const p = chemin.getPointAtLength(long * k), suite = chemin.getPointAtLength(Math.min(long, long * k + 4)); evoli.style.left = p.x + "px"; evoli.style.top = p.y + "px"; chemin.style.strokeDasharray = `${long * k} ${long + 9}`; return suite.x - p.x; };
    const arriver = () => { poser(1); evoli.classList.remove("marche"); partie.ou = ici; sauver(); q(".repere.ouvert").classList.add("appelle"); };
    const entrer = async (e) => { // la carte s'approche du lieu, puis on y est
      if (parti) return; parti = true; cancelAnimationFrame(pas); partie.ou = ici; sauver(); finirTexte?.();
      const [x, y] = REPERES[e].place; terre.style.transformOrigin = `${x}px ${y}px`; q(".carnet").inert = terre.inert = true; SONS.lu();
      await bouge(terre, [{ transform: "none" }, { transform: "scale(3.4)" }], 720, { easing: "cubic-bezier(.6,0,.9,.6)", fill: "forwards" }); aller(e === "labo" && partie.labo || e);
    };
    dire(s.etapes[ici] || s.depart);
    q(".entrer").onclick = () => entrer(ici);
    tous(".repere").forEach((b) => b.onclick = () => { if (!b.classList.contains("ferme")) { entrer(b.dataset.etape); return; }
      SONS.caillou(); bouge(b.querySelector(".medaille"), [0, -7, 6, -4, 2, 0].map((d) => ({ transform: `translateX(${d}px)` })), 340); dire(`${s.ferme} <r>${REPERES[ici].nom}</r>.`); });
    q(".kalos-plus").onclick = () => ouvrir(`<h2>${s.plus.titre}</h2><div class="savoir"><div>${s.plus.texte}</div></div>`);
    const essai = q(".essai"); if (essai) essai.onclick = () => { NIVEAUX[partie.niveau].forEach((z) => ajouter("gagnes", z)); partie.ou = NIVEAUX[partie.niveau].at(-1); afficherScene(); }; // le temps des essais
    if (partie.ou === ici || calme()) { arriver(); return; }
    poser(0); evoli.classList.add("marche");
    const duree = Math.max(1500, long * 4.6), debut = performance.now() + 700; let saut = 0;
    const avancer = (t) => { if (parti) return; if (calme()) { arriver(); return; }
      const k = Math.min(1, Math.max(0, (t - debut) / duree)), dx = poser(k < .5 ? 2 * k * k : 1 - 2 * (1 - k) ** 2); if (Math.abs(dx) > .4) evoli.classList.toggle("gauche", dx < 0);
      if (t - saut > 380 && k > 0 && k < 1) { saut = t; notes([[520 + 60 * (Math.round(t / 380) % 2), 0, .06]], "sine", .05); }
      if (k < 1) pas = requestAnimationFrame(avancer); else { arriver(); SONS.lu(); } };
    pas = requestAnimationFrame(avancer);
  },


  recherche(s) {
    const z = ZONES[s.zone], parole = q(".parole"); let parti = false, occupe = false, etape = 0;
    const dire = (qui, texte, actions = "") => { parole.innerHTML = boite(qui, texte, actions); parler(parole.querySelector("p")); };
    const taire = () => { finirTexte?.(); parole.innerHTML = ""; };
    const manque = () => z.docs.filter((d) => !partie.lus.includes(d));
    const bouton = (t, cls, vers) => `<button type="button" class="bouton ${cls}" ${vers ? `data-vers="${vers}"` : ""}>${t}</button>`;
    const inviter = () => dire(s.qui, s.pret, bouton(s.combattre, "fort", z.combat));
    const accueillir = (i = 0) => {
      etape = i; const dernier = i === s.accueil.length - 1;
      dire(s.qui, s.accueil[i], bouton(dernier ? "Chercher" : "Suite", "fort ok"));
      parole.querySelector(".ok").onclick = () => { if (!dernier) { accueillir(i + 1); parole.querySelector(".ok").focus({ preventScroll: true }); } else { ajouter("accueilli", s.zone); taire(); scene.focus({ preventScroll: true }); } };
    };
    q(".dresseur").onclick = () => {
      if (occupe) return;
      bouge(q(".dresseur img"), [{ transform: "none" }, { transform: "translateY(-14px)" }, { transform: "none" }], 320);
      if (!partie.accueilli.includes(s.zone)) accueillir(etape); // un clic pendant sa présentation ne la fait pas disparaître
      else if (!manque().length) inviter();
      else if (partie.trouves.length) dire(s.qui, s.lire && z.docs.every((d) => partie.trouves.includes(d)) ? s.lire : s.encore, bouton("D'accord", "fort ok")), parole.querySelector(".ok").onclick = taire;
      else accueillir();
    };
    const secouer = (plan, fort) => { const b = plan.querySelector(".buisson img"), a = fort ? 3.4 : 1.7;
      return bouge(b, [0, a, -a, a * .8, -a * .7, a * .4, 0].map((d) => ({ transform: `rotate(${d}deg) skewX(${-d * .6}deg)` })), fort ? 460 : 720, { easing: "ease-in-out" }); };
    const annoncer = (c) => { q(".compteur").innerHTML = compteur(z); geste(scene.querySelector(`.poke.${c.poke}`), "joie"); dire("", s.trouve[c.poke], bouton(s.ouvrir, "fort", c.poke)); parole.querySelector(".bouton").focus({ preventScroll: true }); };
    /* la montagne : une ombre passe dans le brouillard et s'efface. À chaque fois qu'on l'attrape, le brouillard se lève un peu.
       Animations coupées : elle attend sans disparaître. Au clavier, Entrée sur le lac suffit quand elle est là. */
    let guet = 0;
    function guetter(plan, c) {
      const ombre = plan.querySelector(".ombre-brume"), lac = plan.querySelector(".guet"), dit = plan.querySelector(".invisible"); if (!ombre) return;
      let prises = 0, ici = 0, visible = false;
      const montrer = () => {
        if (!partie.accueilli.includes(s.zone) || document.hidden) { guet = setTimeout(montrer, 700); return; }
        const [x, bas, h] = c.lieux[ici]; Object.assign(ombre.style, { left: x + "px", top: bas - h + "px", height: h + "px" });
        visible = true; ombre.classList.add("la"); dit.textContent = "Une ombre passe dans le brouillard."; if (!calme()) guet = setTimeout(cacher, 5200);
      };
      const cacher = () => { visible = false; ombre.classList.remove("la"); dit.textContent = ""; ici = (ici + 1 + Math.floor(Math.random() * (c.lieux.length - 1))) % c.lieux.length; guet = setTimeout(montrer, calme() ? 500 : hasard(2200, 3600)); };
      const attraper = async () => {
        if (occupe) return;
        if (!partie.accueilli.includes(s.zone)) ajouter("accueilli", s.zone);
        SONS.vent(); if (!visible) { dire("", c.patience); return; }
        const [x, bas, h] = c.lieux[ici]; clearTimeout(guet); eclats(x, bas - h / 2, 12, "neige", 110); plan.dataset.voile = c.fuites.length - prises;
        if (prises < c.fuites.length) { dire("", c.fuites[prises++]); cacher(); return; }
        occupe = true; taire(); ajouter("trouves", c.poke); ombre.remove(); lac.remove(); dit.remove();
        const p = plan.querySelector(".poke"), im = p.querySelector("img"), [mx, sol, haut] = c.sort; p.hidden = false; p.inert = true; plan.classList.add("trouve"); SONS.aura(); setTimeout(() => cri(c.poke), calme() ? 0 : 900);
        bouge(plan.querySelector(".aura"), [{ opacity: 0, transform: "scale(.2)" }, { offset: .45, opacity: 1, transform: "scale(1)" }, { offset: .7, opacity: .8, transform: "scale(.92)" }, { opacity: 0, transform: "scale(1.5)" }], 2600, { easing: "ease-in-out" });
        await bouge(im, [{ opacity: 0, filter: "brightness(0) blur(5px)", transform: `translate(${x - mx}px,${bas - sol}px) scale(${h / haut})` }, { offset: .2, opacity: .6, filter: "brightness(0) blur(4px)", transform: `translate(${x - mx}px,${bas - sol - 20}px) scale(${h / haut})` }, { offset: .7, opacity: 1, filter: "brightness(.25) blur(1px)", transform: "translateY(-34px)" }, { opacity: 1, filter: "brightness(1) blur(0px)", transform: "none" }], 2300, { easing: "ease-in-out" });
        occupe = false; p.inert = false; if (!parti) annoncer(c);
      };
      lac.onclick = ombre.onclick = attraper; guet = setTimeout(montrer, calme() ? 300 : 4200);
    }
    tous(".cache").forEach((plan) => { if (z.caches[plan.dataset.n].genre === "brume") { guetter(plan, z.caches[plan.dataset.n]); return; }
      const c = z.caches[plan.dataset.n], [x, y, l] = c.place, b = plan.querySelector(".buisson"), matiere = c.matiere || "feuille";
      if (!b) return; // Pokémon du ciel ou de la mer, déjà trouvé
      b.onmouseenter = () => { if (!occupe) secouer(plan); };
      b.onclick = async () => {
        if (occupe) return;
        if (!aPortee(c)) { SONS.plume(); dire("", c.loin); return; }
        const etat = getComputedStyle(b), { m41, m42 } = new DOMMatrix(etat.transform), [tx = 0, ty = 0] = etat.translate.split(" ").map((v) => parseFloat(v) || 0), vx = m41 + tx, vy = m42 + ty; // où il en est de son vol
        SONS[matiere](); eclats(x + l / 2 + vx, y + vy + 40, 9, matiere); if (!partie.accueilli.includes(s.zone)) ajouter("accueilli", s.zone);
        if (!c.poke || partie.trouves.includes(c.poke)) { secouer(plan, true); if (c.poke) aller(c.poke); else dire("", c.vide || s.vide); return; }
        occupe = true; taire();
        const p = plan.querySelector(".poke"), im = p.querySelector("img,.envol"), indice = plan.querySelector(".indice"), [mx, bas, h] = c.sort;
        ajouter("trouves", c.poke); // tout de suite : recharger la page ne fait pas perdre la découverte
        await secouer(plan, true); if (parti) return;
        indice?.remove(); b.classList.remove("habite"); if (c.genre) b.remove(); p.hidden = false; p.inert = true;
        cri(c.poke); eclats(x + l / 2 + vx, y + vy + 20, 14, matiere, 130);
        const dx = x + l / 2 + vx - mx, dy = y + vy + h * .75 - bas, haut = Math.min(dy, 0) - h * .75;
        plan.classList.add("saute"); setTimeout(() => plan.classList.replace("saute", "trouve"), calme() ? 0 : 330); // derrière le buisson, puis devant
        if (c.genre === "ciel") { // il vire, plonge et se redresse au ras de l'eau
          const ex = x + l / 2 + vx - mx, ey = y + vy + l * .404 - (bas - h / 2), k = l * (parseFloat(etat.scale) || 1) / (h * 1.237);
          await bouge(im, [{ transform: `translate(${ex}px,${ey}px) scale(${k})` }, { offset: .28, transform: `translate(${ex * .86 + 70}px,${ey - 46}px) scale(${k * 1.04}) rotate(9deg)` }, { offset: .74, transform: `translate(${ex * .1}px,34px) scale(1.12) rotate(-15deg)` }, { offset: .9, transform: "translate(-16px,-12px) rotate(5deg)" }, { transform: "none" }], 1700, { easing: "ease-in-out" });
        }
        else await bouge(im, [{ transform: `translate(${dx}px,${dy}px) scale(.7,.8)`, easing: "cubic-bezier(.2,.7,.4,1)" }, { offset: .48, transform: `translate(${dx * .5}px,${haut}px) scale(.95,1.08)`, easing: "cubic-bezier(.6,0,.8,.4)" }, { offset: .82, transform: "scale(1.02,1)" }, { offset: .89, transform: "scale(1.16,.82)" }, { offset: .95, transform: "scale(.95,1.07)" }, { transform: "none" }], 820, { easing: "linear" });
        plan.classList.remove("saute"); plan.classList.add("trouve"); occupe = false; if (c.genre === "mer") { SONS.goutte(); eclats(mx, bas - 20, 14, "goutte", 110); } p.inert = false; if (parti) return;
        annoncer(c);
      };
    });
    /* les buissons habités remuent de temps en temps, jamais deux à la fois */
    let k = 0; const vie = setInterval(() => { const l = tous(".habite"); if (l.length && !occupe && !document.hidden) { const p = l[k++ % l.length].closest(".cache"), c = z.caches[p.dataset.n]; secouer(p); if (!c.genre) eclats(c.place[0] + c.place[2] / 2, c.place[1] + 20, 3, c.matiere || "feuille", 50); } }, 2300);
    const lacher = suivreSouris();
    nettoyer = () => { parti = true; clearInterval(vie); clearTimeout(guet); lacher(); };
    if (!partie.accueilli.includes(s.zone)) accueillir(); else if (!manque().length) inviter();
  },

  document(s) {
    const t = q(".ecran.texte"); if (t) document.fonts.ready.then(() => { if (t.scrollHeight > t.clientHeight) t.classList.add("dense"); }); // texte un peu long : écrit un peu plus petit
    if (s.lu && !partie.lus.includes(s.lu)) { ajouter("lus", s.lu); SONS.lu(); }
    const courbes = q(".courbes"); if (courbes) {
      const trace = (cls, t) => { const p = courbes.querySelector("path." + cls); p.setAttribute("d", "M" + t.map((f, g) => `${58 + g * 11.3} ${(168 - f * 155).toFixed(1)}`).join("L")); if (calme()) return;
        const l = p.getTotalLength(); p.animate([{ strokeDasharray: l, strokeDashoffset: l }, { strokeDasharray: l, strokeDashoffset: 0 }], { duration: 1500, easing: "linear" }); };
      let petite, essais = 0; do petite = deriver(10); while (Math.abs(petite.at(-1) - .5) < .3 && ++essais < 200); // premier exemple bien visible ; ensuite, tout vient du hasard
      trace("petite", petite); trace("grande", deriver(1000)); courbes.querySelector(".relancer").onclick = () => { trace("petite", deriver(10)); trace("grande", deriver(1000)); };
    }
    const figure = q(".ecran.figure"); let milieu = 0; if (s.figure?.milieux) figure.onclick = (e) => { // l'autre milieu : les trois étapes se rejouent l'une après l'autre
      if (!e.target.closest(".changer")) return;
      milieu = 1 - milieu; figure.innerHTML = FIGURES.generations(s.figure, milieu); figure.classList.add("rejoue"); SONS.feuille(); figure.querySelector(".changer").focus({ preventScroll: true });
    };
    const voir = q(".voir"); if (voir) voir.onclick = () => {
      const v = s.video.youtube; // rien n'est demandé à YouTube avant ce clic
      ouvrir(`<h2>${s.video.titre}</h2><iframe class="film" src="https://www.youtube-nocookie.com/embed/${v}?autoplay=1&rel=0&playsinline=1&hl=fr&mute=${muet ? 1 : 0}" title="${s.video.titre}" allow="autoplay; fullscreen; encrypted-media; picture-in-picture" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
        <p class="ailleurs">La vidéo ne s'affiche pas ? <a href="https://www.youtube.com/watch?v=${v}" target="_blank" rel="noopener">Ouvre-la sur YouTube</a></p>`);
    };
    const plus = q(".plus"); if (plus) plus.onclick = () => ouvrir(`<h2>${s.plus.titre}</h2><div class="savoir">${s.plus.image ? `<img class="portrait" src="${img(s.plus.image[0])}" alt="${s.plus.image[1]}">` : ""}<div>${s.plus.texte}</div></div>`);
  },

  combat(s) {
    let parti = false; nettoyer = () => { parti = true; };
    const zone = q(".commandes"), moi = q(".creature.moi"), lui = q(".creature.lui"), [adv, nomAdv] = s.adversaire, total = s.questions.length;
    const message = (t) => { zone.innerHTML = `<p class="message" role="status">${t}</p>`; };
    const pause = async (ms) => { await attendre(ms); return parti; };
    const tremble = (c) => { geste(c, "touche"); return bouge(c.querySelector("img"), [0, 16, -14, 10, -7, 4, 0].map((d) => ({ transform: `translateX(${d}px)` })), 420, { easing: "linear" }); };
    const tombe = (c) => { c.classList.add("ko"); geste(c, "ko"); return bouge(c.querySelector("img"), [{ transform: "none", opacity: 1, filter: "none" }, { offset: .35, transform: "translateY(-12px) rotate(-4deg)", opacity: 1 }, { transform: "translateY(70px) rotate(9deg) scale(.92)", opacity: 0, filter: "grayscale(1)" }], 850, { easing: "ease-in", fill: "forwards" }); };
    const centre = (c) => [c.offsetLeft + c.offsetWidth / 2, c.offsetTop + c.offsetHeight * .45];
    /* les attaques d'Évoli, de plus en plus spectaculaires ; la dernière finit toujours le combat */
    const ATTAQUES = [
      () => bouge(moi, [{ transform: "none" }, { offset: .3, transform: "translate(-46px,6px) rotate(-3deg)", easing: "ease-in" }, { offset: .55, transform: "translate(440px,-92px) rotate(5deg)" }, { transform: "none" }], 900, { easing: "ease-out" }),
      () => { if (!calme()) for (let i = 1; i < 4; i++) { const f = moi.cloneNode(true), vu = moi.querySelector("canvas"); f.classList.add("trace"); if (vu) f.querySelector("canvas").getContext("2d").drawImage(vu, 0, 0); f.querySelector(".ombre").remove(); moi.before(f); f.animate([{ transform: "none", opacity: .5 }, { transform: "translate(440px,-92px)", opacity: .15 }, { transform: "none", opacity: 0 }], { duration: 620, delay: i * 45, easing: "ease-in-out", fill: "both" }).finished.catch(() => {}).then(() => f.remove()); }
        return bouge(moi, [{ transform: "none" }, { offset: .42, transform: "translate(470px,-96px)", easing: "ease-out" }, { transform: "none" }], 620, { easing: "ease-in-out" }); },
      () => { setTimeout(() => { if (parti || calme()) return; const m = document.createElement("div"); m.className = "machoire"; m.innerHTML = "<i></i><i></i>"; [m.style.left, m.style.top] = centre(lui).map((v) => v - 80 + "px"); scene.append(m); setTimeout(() => m.remove(), 560); }, 250);
        return bouge(moi, [{ transform: "none" }, { offset: .4, transform: "translate(410px,-150px) rotate(-8deg)", easing: "ease-in" }, { offset: .56, transform: "translate(450px,-92px) rotate(6deg)" }, { transform: "none" }], 900); },
      () => { setTimeout(() => { if (!parti) eclats(moi.offsetLeft + moi.offsetWidth / 2, moi.offsetTop + moi.offsetHeight - 20, 14, "sable", 120); }, 230);
        return bouge(moi, [{ transform: "none" }, { offset: .3, transform: "translate(-84px,10px) scale(1.05,.93)", easing: "ease-in" }, { offset: .5, transform: "translate(486px,-96px) rotate(9deg) scale(1.08)" }, { offset: .6, transform: "translate(470px,-100px) rotate(4deg)" }, { transform: "none" }], 950, { easing: "ease-out" }); },
      () => { const [x, y] = centre(moi), [a, b] = centre(lui); if (!calme()) { const e = document.createElement("i"); e.className = "eclat sphere"; e.style.left = x + 120 + "px"; e.style.top = y - 60 + "px"; scene.append(e);
          e.animate([{ transform: "scale(.1)", opacity: 0 }, { offset: .45, transform: "scale(1)", opacity: 1, easing: "ease-in" }, { transform: `translate(${a - x - 120}px,${b - y + 60}px) scale(1.15)`, opacity: 1 }], { duration: 780, fill: "both" }).finished.catch(() => {}).then(() => e.remove()); }
        return bouge(moi, [{ transform: "none" }, { offset: .38, transform: "translate(-22px,4px) rotate(-5deg)" }, { offset: .5, transform: "translate(34px,-10px) rotate(4deg)" }, { transform: "none" }], 1000); },
      () => { const [x, y] = centre(moi), [a, b] = centre(lui); if (!calme()) for (let i = 0; i < 9; i++) { const e = document.createElement("i"); e.className = "eclat etoile grande"; e.style.left = x + 60 + "px"; e.style.top = y - 60 + "px"; scene.append(e);
          e.animate([{ transform: "scale(.2)", opacity: 0 }, { offset: .25, transform: `translate(${hasard(-40, 70)}px,${hasard(-150, -40)}px) scale(1.1) rotate(120deg)`, opacity: 1 }, { transform: `translate(${a - x - 60 + hasard(-50, 50)}px,${b - y + 60 + hasard(-60, 60)}px) scale(.9) rotate(620deg)`, opacity: 1 }], { duration: 620, delay: i * 55, easing: "ease-in", fill: "both" }).finished.catch(() => {}).then(() => e.remove()); }
        return bouge(moi, [{ transform: "none" }, { offset: .3, transform: "translateY(-46px) rotate(-6deg)" }, { offset: .6, transform: "translateY(-52px) rotate(5deg)" }, { transform: "none" }], 1050); },
    ];
    const COUP = [470, 270, 470, 470, 770, 640]; // instant du choc, en ms
    const choix = (n) => n + 1 === total ? ATTAQUES.length - 1 : n;

    async function gagner(n) { // bonne réponse n° n + 1
      const avant = niveauEvoli(); partie.combat[s.zone] = n + 1; if (n + 1 === total) ajouter("gagnes", s.zone); sauver();
      message(COMBAT.utilise.replace("%s", "Évoli").replace("%a", `<b>${COMBAT.attaques[choix(n)]}</b>`)); if (await pause(650)) return;
      geste(moi, "attaque"); const elan = ATTAQUES[choix(n)](); if (await pause(COUP[choix(n)])) return;
      SONS.coup(); eclats(...centre(lui), 10, "etoile", 120); tremble(lui); regler("lui", 100 - 100 * (n + 1) / total);
      await elan; if (await pause(700)) return;
      if (n + 1 < total) { await riposter(n); if (!parti) poser(n + 1); return; }
      cri(adv, .25); tombe(lui); if (await pause(700)) return;
      message(COMBAT.ko.replace("%s", nomAdv)); SONS.gagne(); geste(moi, "joie");
      bouge(moi, [{ transform: "none" }, { transform: "translateY(-46px)" }, { transform: "none" }], 420, { iterations: 3, easing: "ease-in-out" });
      if (await pause(1900)) return;
      if (niveauEvoli() > avant) { await monter(avant, niveauEvoli()); if (parti) return; }
      partie.combat[s.zone] = 0; sauver(); aller(s.victoire);
    }
    /* l'adversaire répond à chaque bonne réponse : Évoli esquive ou perd un peu de vie, sans jamais tomber */
    async function riposter(n) {
      const [nom, degats, coup] = s.ripostes[n], contact = coup === "charge", reste = vieEvoli(s, n + 1);
      message(COMBAT.riposte.replace("%s", nomAdv).replace("%a", `<b>${nom}</b>`)); cri(adv, .2); geste(lui, "attaque"); if (await pause(750)) return;
      if (contact) geste(lui, "attaque"); const elan = contact ? bouge(lui, [{ transform: "none" }, { offset: .3, transform: "translate(50px,-8px) rotate(4deg)", easing: "ease-in" }, { offset: .55, transform: "translate(-430px,92px) rotate(-6deg)" }, { transform: "none" }], 900)
        : bouge(lui, [{ transform: "none" }, { offset: .35, transform: "translateY(-26px) scale(1.05)" }, { offset: .7, transform: "translateY(-26px) scale(1.05)" }, { transform: "none" }], 900);
      const saut = () => bouge(moi, [{ transform: "none" }, { offset: .28, transform: "translate(-132px,-74px) rotate(-10deg)" }, { offset: .62, transform: "translate(-138px,-40px) rotate(-3deg)" }, { transform: "none" }], 900, { easing: "ease-in-out" });
      if (contact) { if (await pause(degats ? 480 : 270)) return; } else { if (!degats && coup === "foudre") saut(); COUPS[coup](); if (await pause(coup === "foudre" ? 120 : degats ? 440 : 200)) return; }
      if (degats) { SONS.coup(); if (contact) eclats(...centre(moi), 10, "etoile", 120); tremble(moi); regler("moi", reste); }
      else { SONS.plume(); if (contact || coup !== "foudre") saut(); }
      message(!degats ? COMBAT.esquive : reste > 25 ? COMBAT.tient : COMBAT.faible); await elan; await pause(degats && reste <= 25 ? 1100 : 750);
    }
    /* la barre d'expérience se remplit une fois par niveau gagné */
    async function monter(de, a) {
      const exp = q(".exp i"), chiffre = q(".vie.moi span"); message(COMBAT.experience); if (await pause(500)) return;
      for (let n = de + 1; n <= a; n++) {
        await bouge(exp, [{ width: 0 }, { width: "100%" }], 380, { easing: "ease-in-out" }); if (parti) return;
        chiffre.textContent = niv(n); notes([[523 * 2 ** ((n - de) / 12), 0, .16]], "triangle", .12); bouge(chiffre, [{ transform: "scale(1.7)", color: "#c22f38" }, { transform: "none" }], 300);
      }
      exp.style.width = "100%"; chiffre.classList.add("gagne"); regler("moi", 100); const [x, y] = centre(moi); moi.classList.add("monte"); geste(moi, "joie"); eclats(x, y, 24, "etoile", 210); cri("evoli", .3); SONS.soin();
      message(COMBAT.monte.replace("%n", a)); await pause(2300);
    }
    async function perdre(quest) { // enregistré tout de suite : recharger la page n'évite pas l'infirmière
      partie.combat[s.zone] = 0; partie.ko = s.id; partie.indice = quest.doc; partie.page = "infirmiere"; sauver();
      message(COMBAT.utilise.replace("%s", nomAdv).replace("%a", `<b>${s.attaque}</b>`)); cri(adv, .35); geste(lui, "attaque"); if (await pause(650)) return;
      const elan = bouge(lui, [{ transform: "none" }, { offset: .35, transform: "translateY(-30px) scale(1.06)" }, { offset: .75, transform: "translateY(-30px) scale(1.06)" }, { transform: "none" }], 1000);
      if (await pause(300)) return;
      COUPS[s.coup](); tremble(moi); regler("moi", 0); await elan; if (await pause(350)) return;
      cri("evoli", .25); tombe(moi); if (await pause(700)) return;
      message(COMBAT.ko.replace("%s", "Évoli")); SONS.chute(); if (await pause(2000)) return;
      aller("infirmiere");
    }
    /* ce qu'on voit de l'attaque de l'adversaire */
    const COUPS = { foudre() {
      const e = q(".eclair"), [x, y] = centre(moi); let z = "", px = x + 60;
      const trait = [[px, 0]]; for (let h = 60; h < y; h += 58) trait.push([x + hasard(-55, 55), h]); trait.push([x, y + 20]);
      z = trait.map((p) => p.join(",")).join(" "); if (!calme()) e.innerHTML = `<svg viewBox="0 0 1280 720"><polyline points="${z}"/><polyline class="coeur" points="${z}"/></svg>`;
      bouge(e, [{ opacity: 0 }, { offset: .12, opacity: 1 }, { offset: .7, opacity: .9 }, { opacity: 0 }], 620).then(() => { e.innerHTML = ""; });
      SONS.foudre();
    }, eau() {
      SONS.eau(); if (calme()) return;
      const [x, y] = centre(lui), [a, b] = centre(moi), dx = a - x + 40, dy = b - y;
      for (let i = 0; i < 46; i++) { const e = document.createElement("i"), k = hasard(.7, 1.5); e.className = "eclat goutte jet"; e.style.left = x - 70 + "px"; e.style.top = y + "px"; scene.append(e);
        e.animate([{ transform: `scale(${k * .5})`, opacity: .9 }, { offset: .5, transform: `translate(${dx * .5}px,${dy * .5 - 60 + hasard(-14, 14)}px) scale(${k})`, opacity: 1 }, { transform: `translate(${dx + 70 + hasard(-34, 34)}px,${dy + hasard(-50, 50)}px) scale(${k * 1.3})`, opacity: .85 }], { duration: 380, delay: i * 13, easing: "linear", fill: "both" }).finished.catch(() => {}).then(() => e.remove()); }
      setTimeout(() => { if (!parti) eclats(a, b, 18, "goutte", 150); }, 420);
    }, feuilles() {
      SONS.feuille(); setTimeout(() => { SONS.feuille(); SONS.coup(); }, 380); if (calme()) return;
      const [x, y] = centre(lui), [a, b] = centre(moi), dx = a - x, dy = b - y;
      for (let i = 0; i < 30; i++) { const e = document.createElement("i"), k = hasard(1.5, 2.8), t = hasard(500, 1100), arc = hasard(-150, 40); e.className = "eclat feuille"; e.style.left = x + "px"; e.style.top = y - 40 + "px"; scene.append(e);
        e.animate([{ transform: `scale(${k * .4})`, opacity: 0 }, { offset: .15, transform: `translate(${hasard(-60, 30)}px,${hasard(-90, -20)}px) rotate(${t * .2}deg) scale(${k})`, opacity: 1 }, { offset: .6, transform: `translate(${dx * .55}px,${dy * .5 + arc}px) rotate(${t * .7}deg) scale(${k})`, opacity: 1 }, { transform: `translate(${dx + hasard(-70, 70)}px,${dy + 40 + hasard(-70, 70)}px) rotate(${t}deg) scale(${k})`, opacity: .9 }], { duration: 560, delay: i * 17, easing: "ease-in", fill: "both" }).finished.catch(() => {}).then(() => e.remove()); }
      setTimeout(() => { if (!parti) eclats(a, b, 18, "feuille", 150); }, 560);
    } };
    function poser(n) {
      const quest = s.questions[n];
      zone.innerHTML = question(quest, n, total);
      zone.querySelector("p").focus({ preventScroll: true });
      zone.querySelectorAll(".reponse").forEach((b) => b.onclick = () => { if (parti) return; if (+b.dataset.r === quest.bonne) gagner(n); else perdre(quest); });
    }
    const fait = partie.combat[s.zone] || 0;
    if (fait >= total) { aller(s.victoire); return; } // rechargé juste après la dernière bonne réponse
    if (fait) { poser(fait); return; }
    (async () => {
      message(s.debut[0]);
      bouge(q(".dresseur-combat"), [{ transform: "translateX(300px)" }, { transform: "none" }], 700); bouge(lui, [{ transform: "translateX(560px)" }, { transform: "none" }], 800, { delay: 250, fill: "backwards" }); bouge(moi, [{ transform: "translateX(-560px)" }, { transform: "none" }], 800, { delay: 250, fill: "backwards" });
      if (await pause(1100)) return; cri(adv, .3); if (await pause(700)) return;
      message(s.debut[1]); cri("evoli", .3); geste(moi, "joie"); if (await pause(1900)) return;
      poser(0);
    })();
  },

  dialogue() { parler(q(".boite p")); },

  rappel(s) {
    const zone = q(".commandes"), ecran = q(".ecran-labo"), total = s.questions.length; let parti = false, tic; nettoyer = () => { parti = true; clearInterval(tic); };
    const poser = (n) => {
      const quest = s.questions[n]; ecran.innerHTML = tableau(quest.tableau); agrandissables(ecran); zone.innerHTML = question(quest, n, total);
      zone.querySelector("p").focus({ preventScroll: true });
      zone.querySelectorAll(".reponse").forEach((b) => b.onclick = async () => {
        if (parti || zone.inert) return;
        if (+b.dataset.r !== quest.bonne) { partie.rang = 0; partie.oubli = `${s.id}/${n}`; sauver(); SONS.faux(); bouge(ecran, [0, -10, 9, -6, 4, 0].map((d) => ({ transform: `translateX(${d}px)` })), 380); patienter(n); return; }
        zone.inert = true; partie.rang = n + 1; if (n + 1 === total) { partie.rang = 0; ajouter("rappels", s.id); } sauver();
        b.classList.add("juste"); b.innerHTML += `<span class="lu-seul" role="status">${RAPPEL.juste}</span>`; SONS.lu(); await attendre(850); if (parti) return;
        zone.inert = false; if (n + 1 < total) poser(n + 1); else { SONS.gagne(); aller(s.suivant); }
      });
    };
    const patienter = (n) => { // enregistré : recharger la page n'évite pas l'attente
      const quest = s.questions[n], fin = performance.now() + RAPPEL.secondes * 1000; ecran.innerHTML = tableau(quest.tableau); agrandissables(ecran);
      zone.innerHTML = `<div class="attente"><p role="status"><b>${RAPPEL.faux}</b> ${quest.indice[partie.niveau]}</p><strong role="timer"></strong><div class="jauge"><i style="width:0"></i></div></div>`;
      const t = zone.querySelector("strong"), jauge = zone.querySelector("i");
      const compter = () => {
        const reste = Math.max(0, fin - performance.now()); t.textContent = "00:" + String(Math.ceil(reste / 1000)).padStart(2, "0"); jauge.style.width = 100 - reste / RAPPEL.secondes / 10 + "%";
        if (reste) return;
        clearInterval(tic); partie.oubli = ""; sauver(); t.outerHTML = `<button type="button" class="bouton fort">${RAPPEL.encore}</button>`;
        const b = zone.querySelector("button"); b.onclick = () => poser(0); b.focus({ preventScroll: true });
      };
      compter(); tic = setInterval(compter, 100);
    };
    const [page, rate] = partie.oubli.split("/");
    if (page === s.id && s.questions[rate]) patienter(+rate); else poser(s.questions[partie.rang] ? partie.rang : 0);
  },
  piege(s) { ACTIONS.rappel(s); },

  mission(s) {
    parler(q(".boite p")); let parti = false; nettoyer = () => { parti = true; };
    if (s.cadeau) setTimeout(() => { // Évoli saute de joie
      if (parti) return; cri("evoli", .3); geste(q(".evoli-labo"), "joie"); eclats(1110, 420, 12, "etoile");
      bouge(q(".evoli-labo img"), [0, -58, 0, -34, 0].map((y) => ({ transform: `translateY(${y}px)` })), 1000, { easing: "ease-in-out" });
    }, 700);
  },

  labo(s) {
    parler(q(".boite p"));
    let parti = false; nettoyer = () => { parti = true; };
    if (s.moumouton) { // il arrive en roulant, comme dans le jeu
      const m = q(".moumouton"); setTimeout(() => { if (!parti) cri("moumouton", .3); }, 900);
      bouge(m, [{ transform: "translateX(560px)" }, { transform: "none" }], 1100, { easing: "cubic-bezier(.2,.7,.4,1)" });
      bouge(m.querySelector("img"), [{ transform: "rotate(720deg)" }, { transform: "none" }], 1100, { easing: "cubic-bezier(.2,.7,.4,1)" });
    }
    if (s.moumouton) q(".suiv").onclick = async (e) => { // et il repart de même, avant la page suivante
      if (calme()) return; e.stopPropagation(); if (parti) return; parti = true; finirTexte?.();
      const m = q(".moumouton"), vite = { easing: "cubic-bezier(.5,0,.9,.5)", fill: "forwards" }; let quitte = false; nettoyer = () => { quitte = true; };
      cri("moumouton", .3); await bouge(m.querySelector("img"), [{ transform: "none" }, { transform: "scale(1.08,.86)" }, { transform: "none" }], 260); if (quitte) return;
      souffle(.9, 420, .3); bouge(m.querySelector("img"), [{ transform: "none" }, { transform: "rotate(900deg)" }], 1000, vite); await bouge(m, [{ transform: "none" }, { transform: "translateX(640px)" }], 1000, vite);
      if (!quitte) aller(auNiveau(s.suivant));
    };
    tous("[data-choix]").forEach((b) => b.onclick = async () => { // la pierre vole jusqu'à Évoli
      if (parti) return; parti = true; partie.choix = b.dataset.choix; sauver(); q(".ecran-labo").inert = true; finirTexte?.();
      if (PIERRES[partie.choix] && !calme()) {
        const i = b.querySelector("img"), c = i.cloneNode(), de = i.getBoundingClientRect(), o = scene.getBoundingClientRect(), pivote = document.documentElement.classList.contains("pivote"), k = pivote ? 0 : (de.left - o.left) / echelle, y = pivote ? 0 : (de.top - o.top) / echelle;
        SONS.lu();
        if (!pivote) { c.className = "volante"; c.style.cssText = `left:${k}px;top:${y}px;height:${i.offsetHeight}px`; scene.append(c); i.style.visibility = "hidden"; await bouge(c, [{ transform: "none" }, { offset: .5, transform: `translate(${(1080 - k) / 2}px,${(400 - y) / 2 - 90}px) scale(1.3)` }, { transform: `translate(${1086 - k}px,${400 - y}px) scale(.7)`, opacity: .6 }], 850, { easing: "ease-in-out", fill: "forwards" }); }
      }
      aller("evolution");
    });
  },

  ecrire(s) {
    const champ = q("#champ"), verdict = q(".verdict"), ecran = q(".ecran-labo"); parler(q(".boite p"));
    if (!matchMedia("(pointer:coarse)").matches) champ.focus({ preventScroll: true }); // au téléphone, le clavier ne s'ouvre que si l'élève touche la case
    const verifier = () => {
      if (!champ.value.trim()) { champ.focus({ preventScroll: true }); return; }
      if (proche(simplifier(champ.value), simplifier(s.mot))) { champ.blur(); ajouter("decouvertes", s.id); SONS.gagne(); aller(auNiveau(s.suivant)); return; }
      SONS.faux(); bouge(ecran, [0, -10, 9, -6, 4, 0].map((d) => ({ transform: `translateX(${d}px)` })), 380);
      verdict.innerHTML = `${LABO.faux} <button type="button" class="bouton" data-vers="${s.lieu}">${LABO.revoir} : ${ZONES[s.lieu].nom}</button>`; champ.select();
    };
    q("form").onsubmit = (e) => { e.preventDefault(); verifier(); };
    champ.oninput = () => { verdict.innerHTML = ""; };
    champ.onblur = () => setTimeout(() => { scrollTo(0, 0); ajuster(); }, 60);
    champ.onpointerdown = (e) => { // iPhone en plein écran : la page est tournée, le clavier non. On passe par la fenêtre de saisie du téléphone.
      if (!document.documentElement.classList.contains("pivote")) return;
      e.preventDefault(); const r = prompt(s.question.replace(/<[^>]+>/g, ""), champ.value); if (r) { champ.value = r; verifier(); }
    };
  },

  async evolution(s) {
    let parti = false; nettoyer = () => { parti = true; };
    const p = partie.choix, mue = q(".mue"), avant = q(".avant"), apres = q(".apres"), texte = q(".boite p"), fin = texte.innerHTML;
    if (!apres) { parler(texte); await attendre(300); if (parti) return; cri("evoli", .35); eclats(640, 330, 16, "etoile", 170); bouge(avant, [{ transform: "none" }, { transform: "translateY(-46px) scale(.98,1.04)" }, { transform: "scale(1.05,.94)" }, { transform: "none" }], 460, { iterations: 3 }); return; }
    if (calme()) { mue.classList.add("fini"); parler(texte); return; }
    texte.innerHTML = s.quoi; cri("evoli", .3); await attendre(900); if (parti) return;
    mue.classList.add("blanc"); SONS.essor(); // les deux silhouettes se remplacent, de plus en plus vite, sans jamais clignoter : elles grandissent et rapetissent
    const image = { fill: "both", easing: "ease-in-out" }, montre = (el, t) => bouge(el, [{ transform: "scale(.3)", opacity: 0 }, { offset: .3, opacity: 1 }, { transform: "none", opacity: 1 }], t, image), cache = (el, t) => bouge(el, [{ transform: "none", opacity: 1 }, { offset: .7, opacity: 1 }, { transform: "scale(.3)", opacity: 0 }], t, image);
    let la = avant; for (const t of [620, 560, 500, 440, 400, 380, 360]) { if (parti) return; const autre = la === avant ? apres : avant; await Promise.all([cache(la, t), montre(autre, t)]); la = autre; }
    if (parti) return;
    mue.classList.remove("blanc"); mue.classList.add("fini"); [avant, apres].forEach((i) => i.getAnimations().forEach((a) => a instanceof CSSAnimation || a.cancel()));
    eclats(640, 320, 26, "etoile", 230); SONS.gagne(); setTimeout(() => { if (!parti) cri(p, .35); }, 500);
    texte.innerHTML = fin; parler(texte);
  },

  fiche() { tous("[data-relire]").forEach((b) => b.onclick = () => { partie.retour = "fiche"; sauver(); aller(b.dataset.relire); }); },

  bonus(s) {
    const sons = { depart: () => cri("roucarnage", .3), prise: SONS.aile, vide: SONS.vide, repas: SONS.lu, manque: SONS.chute, foret: SONS.feuille, tempete: SONS.vent, fin: SONS.gagne };
    const jeu = BONUS.ouvrir(q(".bonus"), s, { orages: partie.niveau === "2nde", calme, son: (nom) => sons[nom]() }), credits = $("btn-credits");
    credits.addEventListener("click", jeu.pause);
    nettoyer = () => { jeu.arreter(); credits.removeEventListener("click", jeu.pause); };
  },

  soin(s) {
    const t = q("strong"), jauge = q(".chrono i"), b = q(".boite"), fin = performance.now() + s.secondes * 1000; parler(b.querySelector("p"));
    const tic = setInterval(() => {
      const reste = Math.max(0, fin - performance.now()), pv = 100 - reste / s.secondes / 10; t.textContent = "00:" + String(Math.ceil(reste / 1000)).padStart(2, "0"); jauge.style.width = pv + "%"; jauge.className = niveauVie(pv);
      if (reste) return;
      clearInterval(tic); const combat = partie.ko, doc = partie.indice; partie.ko = ""; partie.page = SCENES[combat].zone; sauver();
      SONS.soin(); cri("evoli", .2); geste(q(".chrono"), "joie"); bouge(q(".chrono img"), [{ transform: "none" }, { transform: "translateY(-22px)" }, { transform: "none" }], 340, { iterations: 2 });
      b.outerHTML = boite(s.qui, s.fini, `<button type="button" class="bouton fort" data-vers="${doc}">${s.relire} ${SCENES[doc].numero}</button><button type="button" class="bouton" data-vers="${combat}">${s.retour}</button>`, "bas");
      parler(q(".boite p")); q(".boite .bouton").focus({ preventScroll: true });
    }, 100);
    nettoyer = () => clearInterval(tic);
  },
};

/* ---------- navigation ---------- */
let affichee = false;
function afficherScene() {
  let demande = ""; try { demande = decodeURIComponent(location.hash.slice(1)); } catch { /* adresse abîmée, comme « #% » : retour à l'accueil */ }
  const id = Object.hasOwn(SCENES, demande) ? demande : "accueil", s = SCENES[id];
  const ailleurs = detour(id);
  if (ailleurs) { location.replace("#" + ailleurs); return; }
  nettoyer?.(); nettoyer = null; finirTexte?.();
  if (["recherche", "document"].includes(s.type) && partie.combat[s.zone]) partie.combat[s.zone] = 0; // le combat se fait d'une traite : fuir ou relire un document le fait recommencer
  if (s.type !== "document") partie.retour = "";
  if (AU_LABO.includes(s.type)) partie.labo = id;
  if (id === "fiche") { partie.fini = true; ILE.ajouter(CLE); }
  if (!["titre", "avertissement", "bonus"].includes(s.type)) partie.page = partie.fini ? "fiche" : id;
  sauver();
  $("btn-accueil").hidden = id === "accueil"; ILE.bouton(s.type === "bonus");
  if (loupe.open) loupe.close();
  if (fenetre.open) fenetre.close();
  // l'ancienne page reste un instant par-dessus et s'efface en fondu
  scene.querySelectorAll(":scope > .ancienne, :scope > .eclat").forEach((x) => x.remove());
  const ancienne = document.createElement("div"); ancienne.className = "ancienne " + scene.className; ancienne.inert = true; ancienne.ariaHidden = "true"; ancienne.append(...scene.childNodes);
  scene.className = "type-" + s.type + (s.zone ? " zone-" + s.zone : ""); scene.style.setProperty("--mx", 0); scene.style.setProperty("--my", 0);
  scene.innerHTML = RENDU[s.type](s);
  for (const f of ["suiv", "prec"]) scene.classList.toggle("avec-" + f, !!scene.querySelector(":scope > .fleche." + f)); // la boîte de dialogue leur laisse la place
  agrandissables(scene);
  ACTIONS[s.type]?.(s);
  if (affichee) { scene.append(ancienne); setTimeout(() => ancienne.remove(), 600); }
  affichee = true;
  if (!scene.contains(document.activeElement)) scene.focus({ preventScroll: true });
}
function aller(id) { if (location.hash === "#" + id) afficherScene(); else location.hash = id; }
function ouvrir(html) { $("fenetre-contenu").innerHTML = html; agrandissables(fenetre); fenetre.showModal(); fenetre.scrollTop = 0; }
/* chaque photo s'ouvre en grand, au clic ou au clavier, par-dessus une fenêtre déjà ouverte s'il le faut */
function agrandissables(ou) {
  ou.querySelectorAll('img[src*="photo-"]').forEach((i) => { if (i.closest("button")) return;
    const f = i.closest("figure"), nom = f?.querySelector("figcaption")?.textContent || i.alt; f?.classList.add("a-zoom"); i.classList.add("zoom"); i.tabIndex = 0; i.role = "button"; i.dataset.nom = nom; i.ariaLabel = "Agrandir la photo : " + nom; });
}
function agrandir(i) { loupe.querySelector("img").src = i.src; loupe.querySelector("img").alt = loupe.querySelector("p").textContent = i.dataset.nom; loupe.showModal(); }
loupe.onclick = () => loupe.close();
document.addEventListener("click", (e) => { if (e.target.matches(".zoom")) agrandir(e.target); });
document.addEventListener("keydown", (e) => { if (["Enter", " "].includes(e.key) && e.target.matches?.(".zoom")) { e.preventDefault(); agrandir(e.target); } });

document.addEventListener("click", (e) => { const b = e.target.closest("[data-vers]"); if (b) { finirTexte?.(); aller(b.dataset.vers); } });
scene.addEventListener("pointerdown", () => finirTexte?.(), true); // un clic affiche tout le texte
document.addEventListener("keydown", (e) => {
  if (fenetre.open || loupe.open || e.repeat || e.altKey || e.ctrlKey || e.metaKey || e.target.matches?.("input")) return;
  const b = e.key === "ArrowRight" ? q(".suiv") : e.key === "ArrowLeft" ? q(".prec") : e.key === "Escape" ? q(".fermer-doc") : null;
  if (b) b.click();
});
fenetre.addEventListener("click", (e) => { const r = fenetre.getBoundingClientRect(), dehors = e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
  if (e.target.closest(".fermer") || e.target === fenetre && dehors) fenetre.close(); });
fenetre.addEventListener("close", () => { if (!fenetre.open) fenetre.querySelector("iframe")?.remove(); }); // la vidéo s'arrête avec sa fenêtre
$("btn-credits").onclick = () => ouvrir(`<h2>Sources et crédits</h2>${DROITS}${AVERTISSEMENT}<ul class="credits">${CREDITS.map((c) => `<li><strong>${c.quoi}</strong><br>${c.source}</li>`).join("")}</ul>
  <p>Polices : Orbitron et Roboto (licence libre SIL Open Font). Ta progression reste dans ce navigateur : rien n'est envoyé. Les vidéos ne sont demandées à YouTube que si tu les ouvres. Vous êtes ayant droit et souhaitez le retrait d'une image ? Signalez-le sur la page GitHub du projet : elle sera retirée.</p>`);
$("btn-accueil").onclick = () => aller("accueil");
$("btn-son").onclick = (e) => { muet = !muet; if (audio) muet ? audio.suspend() : audio.resume(); e.target.textContent = "Son : " + (muet ? "coupé" : "activé"); };
const btnAnim = $("btn-anim");
const reglerAnim = (non) => { document.documentElement.classList.toggle("calme", non); btnAnim.textContent = "Animations : " + (non ? "coupées" : "activées"); };
btnAnim.onclick = () => { const non = !document.documentElement.classList.contains("calme"); reglerAnim(non);
  if (non) { finirTexte?.(); document.getAnimations().forEach((a) => { if (Number.isFinite(a.effect?.getComputedTiming().endTime)) a.finish(); }); scene.style.setProperty("--mx", 0); scene.style.setProperty("--my", 0); }
  try { localStorage.setItem(CLE + "-calme", non ? "1" : ""); } catch { /* stockage indisponible */ } };
try { reglerAnim(!!localStorage.getItem(CLE + "-calme")); } catch { /* idem */ }

let echelle = 1;
function ajuster() { // même code que dans apocalypse/app.js, sauf la ligne suivante
  if (document.activeElement?.id === "champ" && matchMedia("(pointer:coarse)").matches) return; // clavier du téléphone ouvert : on ne rapetisse pas la page
  const racine = document.documentElement, pied = document.querySelector("body > footer"), v = window.visualViewport, pivote = racine.classList.contains("pivote"); // voir plein-ecran.js
  const page = pivote ? document.body : racine, l = page.clientWidth, h = !pivote && v && Math.abs(v.scale - 1) < .01 ? Math.min(racine.clientHeight, v.height) : page.clientHeight;
  // téléphone couché : les boutons passent sur le côté (110 px) si l'activité y gagne en taille
  const dessous = Math.min(l / 1280, (h - 34) / 720), aCote = Math.min((l - 110) / 1280, h / 720), cote = h < 500 && aCote > dessous;
  racine.classList.toggle("couche", cote);
  echelle = cote ? aCote : Math.min(l / 1280, (h - pied.offsetHeight) / 720);
  scene.style.transform = `scale(${echelle})`;
  cadre.style.width = 1280 * echelle + "px"; cadre.style.height = 720 * echelle + "px";
}
addEventListener("resize", ajuster);
window.visualViewport?.addEventListener("resize", ajuster);
addEventListener("orientationchange", () => [100, 400, 900].forEach((t) => setTimeout(() => { scrollTo(0, 0); ajuster(); }, t))); // sur iPhone, la bonne taille n'est connue qu'un peu après la rotation
new ResizeObserver(ajuster).observe(document.documentElement);
addEventListener("hashchange", afficherScene);
ajuster(); afficherScene();
