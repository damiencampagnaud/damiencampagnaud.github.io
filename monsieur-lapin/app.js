/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/monsieur-lapin/ */
"use strict";
const scene = document.getElementById("scene");
const cadre = document.getElementById("cadre");
const fenetre = document.getElementById("fenetre");
const DEPART = "accueil", LIEGE = "fond-liege.webp";
const img = (f) => "images/" + f;

/* ---------- partie en cours, gardée uniquement dans le navigateur de l'élève ---------- */
const CLE = "monsieur-lapin";
scene.dataset.lot = "RGFtaWVuIENhbXBhZ25hdWQsIG1vbnNpZXVyLWxhcGluLCAyMDI2";
/* Une erreur : 10 secondes d'attente, puis retour au début de la partie en cours (choix de Damien pour cette activité).
   « suite » : questions réussies d'affilée dans chaque partie ; attente : les 10 secondes doivent s'écouler ; reprise : page où l'on revient ensuite ;
   retour : page du sommaire d'où l'élève est parti compléter sa fiche ; fini : tout est réussi, le sommaire reste accessible partout. */
const PARTIES = { p1: ["q-un", "q-paire", "q-nombre", "q-paires"], p2: ["q-sexe"], p3: ["q-21", "q-x"], p4: ["q-trisomie", "q-monosomie"],
  papa: ["papa"], maman: ["maman"], damien: ["damien", "damien-nom"], tassa: ["tassa", "tassa-nom"], fox: ["fox", "fox-nombre"],
  i1: ["indice1"], i2: ["indice2"], i3: ["indice3"], i4: ["indice4"] };
const LABO = /^p\d$/; // les parties du test du laboratoire
const vierge = () => ({ page: "", suite: {}, attente: false, reprise: "", retour: false, fini: false });
/* ancienne page gardée par le navigateur, sans ile.js : l'activité marche quand même */
window.ILE ||= { contient: () => false, ajouter() {}, encart: () => "", bouton() {} };
let partie = vierge();
try { partie = { ...partie, ...JSON.parse(localStorage.getItem(CLE)) }; } catch { /* stockage indisponible */ }
if (partie.fini) ILE.ajouter(CLE); // activité finie avant la création de l'île des mini-jeux
const sauver = () => { try { localStorage.setItem(CLE, JSON.stringify(partie)); } catch { /* idem */ } };
const partieDe = (id) => Object.keys(PARTIES).find((t) => PARTIES[t].includes(id));
function repondre(s, bon) {
  const t = partieDe(s.id);
  if (bon) partie.suite[t] = Math.max(partie.suite[t] || 0, PARTIES[t].indexOf(s.id) + 1);
  else { partie.suite[t] = 0; partie.attente = true; partie.reprise = PARTIES[t][0]; }
  sauver();
  if (!bon) aller(s.faux);
}
/* ce qu'il reste à réussir avant d'avoir fini : début de la première partie incomplète ; vide si tout est réussi */
const manque = () => { const t = Object.keys(PARTIES).find((t) => (partie.suite[t] || 0) < PARTIES[t].length); return !t ? "" : partie.page ? PARTIES[t][0] : DEPART; };
/* page à afficher à la place de celle demandée, si l'élève essaie de contourner une étape */
function detour(id) {
  if (["accueil", "avertissement"].includes(id)) return "";
  if (id === "bonus") return partie.fini || ILE.contient(CLE) ? "" : manque() || "completer"; // avant l'attente : un jeu ouvert le reste
  if (partie.attente) return id === "perdu" ? "" : "perdu";
  if (id === "perdu") return SCENES[partie.reprise] ? partie.reprise : DEPART;
  if (id === "completer" && !partie.fini) return manque(); // la fin se mérite : toutes les parties réussies
  const t = partieDe(id);
  return t && PARTIES[t].indexOf(id) > (partie.suite[t] || 0) ? PARTIES[t][0] : "";
}

/* typographie française : ne pas isoler « ? ! : » en début de ligne */
const typo = (t) => t.replace(/ ([?!:;»…])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/(\d) (?=(?:chromosomes|paires|secondes|ans))/g, "$1\u00a0");
(function soigner(o) { for (const k in o) { if (typeof o[k] === "string") { if (o[k].includes(" ")) o[k] = typo(o[k]); } else if (o[k] && typeof o[k] === "object") soigner(o[k]); } })([SCENES, SUSPECTS]);
for (const [id, s] of Object.entries(SCENES)) s.id = id;

/* ---------- petits composants ---------- */
const FLECHE = `<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="28"/><path d="M19 32h25M34 21l11 11-11 11"/></svg>`;
const suivant = (s) => partie.retour ? "" : s.suivant ? `<button type="button" class="fleche suiv" data-vers="${s.suivant}" aria-label="Page suivante">${FLECHE}</button>` : "";
const precedent = (s) => partie.retour ? `<button type="button" class="bouton vers-fiche" data-vers="${partie.retour}">↩ ${partie.retour === "completer" ? "Retour à la fiche" : "Retour"}</button>` : s.precedent ? `<button type="button" class="fleche prec" data-vers="${s.precedent}" aria-label="Page précédente">${FLECHE}</button>` : "";
const fleches = (s) => precedent(s) + suivant(s);
const melanger = (t) => { t = [...t]; for (let i = t.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [t[i], t[j]] = [t[j], t[i]]; } return t; };
const PUNAISE = `<i class="punaise" aria-hidden="true"></i>`;
const LOUPE = `<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="13.5" cy="13.5" r="8.5"/><path d="M20 20l8 8M13.5 9.5v8M9.5 13.5h8"/></svg>`;
const loupe = (f, alt) => `<button type="button" class="loupe" data-loupe="${f}" data-alt="${alt}" aria-label="Agrandir : ${alt}">${LOUPE}</button>`;
const papier = (contenu, cls = "", style = "") => `<div class="papier ${cls}" style="${style}">${PUNAISE}${contenu}</div>`;

/* emplacement de chaque paire sur un caryotype, en % de l'image */
const zones = (f) => ZONES[f].map(([x, y, l, h], i) => ({ n: i + 1, style: `left:${x}%;top:${y}%;width:${l}%;height:${h}%` }));
/* le cercle des chromosomes sexuels reprend la couleur du texte : bleu pour la femme, vert pour l'homme */
const teinte = (f) => f === FEMME[0] ? "bleu" : f === HOMME[0] ? "vert" : "";
const nomPaire = (n) => n === 23 ? "chromosomes sexuels" : "paire " + n;
const CERCLE = `<svg class="cercle" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M58 5C24 1 3 22 4 51C5 82 28 97 54 95C82 93 97 74 96 48C95 20 74 3 42 8"/></svg>`;
const cercler = (f, n) => n ? `<span class="paire trouvee ${teinte(f)}" style="${zones(f)[n - 1].style}">${CERCLE}</span>` : "";

/* le tableau des suspects : cinq photos reliées par le fil rouge */
const PLACES = { mur: [[66, 180, -3], [300, 226, 2], [532, 168, -1.5], [766, 230, 2.5], [1000, 182, -2]], accuse: [[86, 42, -3], [313, 58, 2], [540, 40, -1.5], [767, 60, 2.5], [994, 44, -2]] };
const CROIX = `<svg class="croix" viewBox="0 0 100 125" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M8 10C34 38 62 78 94 118"/><path pathLength="1" d="M93 8C68 42 36 82 7 116"/></svg>`;
function photos(lieu, montres, { innocents = [], cliquables = false } = {}) {
  return PLACES[lieu].map(([x, y, r], i) => {
    const p = SUSPECTS[i], vu = i < montres, out = innocents.includes(p.cle);
    const dedans = `<span class="cliche"><img src="${img(vu ? p.photo : "ombre-" + p.photo)}" alt="${vu ? p.alt : "Une silhouette dans l'ombre"}"></span><strong>${vu ? p.nom : "?"}</strong><small>#${i + 1}</small>${out ? CROIX : ""}`;
    return `<div class="suspect ${vu ? "" : "inconnu"} ${out ? "innocent" : ""}" data-cle="${p.cle}" style="left:${x}px;top:${y}px;--r:${r}deg">${cliquables ? `<button type="button" class="photo" ${out ? "disabled" : ""} aria-label="${p.nom}${out ? ", innocenté" : ""}">${dedans}</button>` : `<div class="photo">${dedans}</div>`}
      ${vu ? `<button type="button" class="infos" data-infos="${i}" aria-label="Revoir la fiche de ${p.nom}">+ infos</button>` : ""}</div>`;
  }).join("");
}
const punaises = (lieu) => PLACES[lieu].map(([x, y]) => [x + 100, y + 4]);
/* le fil passe sur les photos, mais sous la tête des punaises : elles sont dessinées après lui */
const clous = (lieu) => punaises(lieu).map(([x, y]) => `<img class="clou" src="${img("punaise.webp")}" alt="" style="left:${x - 50}px;top:${y - 50}px">`).join("");
/* le fil rouge : un tracé par portion, que « tendre » anime */
const fil = (points, neufs = points.length) => `<svg class="fil" viewBox="0 0 1280 720" aria-hidden="true">${points.slice(1).map(([x2, y2], i) => { const [x1, y1] = points[i]; return `<g data-fil="${x1},${y1},${x2},${y2}" ${i >= points.length - 1 - neufs ? "data-neuf" : ""}><path/><path/></g>`; }).join("")}</svg>`;

/* textes à trous : « … [mot] … » */
const mots = (t) => [...t.matchAll(/\[([^\]]+)\]/g)].map((m) => m[1]);
const identite = (p) => `<ul class="identite">${p.lignes.map((l) => `<li>${l}</li>`).join("")}</ul>`;
const dossier = (s) => { const p = SUSPECTS[s.qui]; return papier(`<img src="${img(p.photo)}" alt="${p.alt}"><h2>${p.nom} <small>#${s.qui + 1}</small></h2>${identite(p)}`, "dossier"); };

/* ---------- dessins des étapes du caryotype ---------- */
const X = (x, y, k = 1, a = 0, c = "#7a2f8f") => `<path transform="translate(${x} ${y}) rotate(${a}) scale(${k})" d="M-4-9Q-1 0-4 9M4-9Q1 0 4 9" fill="none" stroke="${c}" stroke-width="4" stroke-linecap="round"/>`;
const TUBE = (x, y, plein, c) => `<g transform="translate(${x} ${y})"><clipPath id="t${x}"><path d="M2 2h22v68a11 11 0 0 1-22 0Z"/></clipPath><path d="M2 2h22v68a11 11 0 0 1-22 0Z" fill="#eef6f8"/><rect x="0" y="${84 - plein}" width="26" height="${plein}" fill="${c}" clip-path="url(#t${x})"/><path d="M2 2v68a11 11 0 0 0 22 0V2M-2 2h30" fill="none" stroke="#33434b" stroke-width="3" stroke-linecap="round"/></g>`;
const GOUTTE = (x, y, c) => `<path d="M${x} ${y}c-5 8-7 11-7 15a7 7 0 0 0 14 0c0-4-2-7-7-15Z" fill="${c}"/>`;
const PIPETTE = (x, y, c, a = 0) => `<g transform="translate(${x} ${y}) rotate(${a})"><rect x="-7" y="-52" width="14" height="20" rx="6" fill="#b3161f"/><path d="M-5-33h10v24l-3 9h-4l-3-9Z" fill="#eef6f8" stroke="#33434b" stroke-width="2.5" stroke-linejoin="round"/><path d="M-3.5-18h7v8l-2 7h-3l-2-7Z" fill="${c}"/></g>`;
const FLACON = (x, y) => `<g transform="translate(${x} ${y})"><path d="M22 0h20v14l18 12v44a6 6 0 0 1-6 6H10a6 6 0 0 1-6-6V26l18-12Z" fill="#eef6f8" stroke="#33434b" stroke-width="3" stroke-linejoin="round"/><path d="M6 44h52v25a5 5 0 0 1-5 5H11a5 5 0 0 1-5-5Z" fill="#f0a3b1"/><rect x="19" y="-8" width="26" height="11" rx="3" fill="#b3161f"/><g fill="#8c3550"><circle cx="17" cy="62" r="3.5"/><circle cx="29" cy="67" r="3.5"/><circle cx="41" cy="60" r="3.5"/><circle cx="51" cy="67" r="3.5"/></g></g>`;
const SUITE = (x, y) => `<path d="M${x} ${y}h20m-7-7 7 7-7 7" fill="none" stroke="#33434b" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>`;
const DESSINS = {
  culture: TUBE(44, 20, 52, "#b3161f") + SUITE(88, 62) + FLACON(128, 28),
  arret: FLACON(26, 38) + `<g transform="translate(8 -6)">${GOUTTE(50, 4, "#4aa3c7")}</g>` + `<path d="M78 98 112 40M78 102 118 104" stroke="#33434b" stroke-width="2" stroke-dasharray="4 4"/><circle cx="150" cy="66" r="42" fill="#fdeef1" stroke="#33434b" stroke-width="3"/>` + X(136, 48, 1, 20) + X(160, 44, .8, -30) + X(172, 66, 1, 70) + X(152, 68, .9, 5) + X(130, 72, .8, -50) + X(146, 91, 1, 35) + X(168, 88, .7, -10),
  /* le flacon de l'étape 2, ouvert : la pipette y prélève des cellules, puis les dépose sur la lame de l'étape 4 */
  pipette: `<path d="M34 46h20v12l18 12v40a6 6 0 0 1-6 6H22a6 6 0 0 1-6-6V70l18-12Z" fill="#eef6f8"/><path d="M18 84h52v25a5 5 0 0 1-5 5H23a5 5 0 0 1-5-5Z" fill="#f0a3b1"/>
    <path d="M40 24h8v62l-2.5 16h-3L40 86Z" fill="#fbfeff" stroke="#33434b" stroke-width="2.2" stroke-linejoin="round"/><path d="M41.3 58h5.4v27.5l-2 14.5h-1.4l-2-14.5Z" fill="#f0a3b1"/><g fill="#8c3550"><circle cx="44" cy="66" r="1.9"/><circle cx="43.3" cy="75" r="1.9"/></g>
    <path d="M44 1c5 0 7 4 7 9 0 6-2 8-2 15H39c0-7-2-9-2-15 0-5 2-9 7-9Z" fill="#b3161f"/><path d="M41 6c-1.2 2-1 5 0 8" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/>
    <path d="M18 84h52v25a5 5 0 0 1-5 5H23a5 5 0 0 1-5-5Z" fill="#f0a3b1" fill-opacity=".35"/><g fill="#8c3550"><circle cx="25" cy="95" r="3.2"/><circle cx="33" cy="107" r="3.2"/><circle cx="55" cy="106" r="3.2"/><circle cx="62" cy="94" r="3.2"/><circle cx="54" cy="93" r="2.6"/></g>
    <path d="M34 46v12L16 70v40a6 6 0 0 0 6 6h44a6 6 0 0 0 6-6V70L54 58V46M30 46h8M50 46h8" fill="none" stroke="#33434b" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>` + SUITE(88, 66)
    + `<path d="M112 98h76l22 15h-76Z" fill="#dff0f5" stroke="#33434b" stroke-width="3" stroke-linejoin="round"/><path d="M122 101.5h50" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/><ellipse cx="161" cy="105.5" rx="17" ry="4.2" fill="#f0a3b1"/><g fill="#8c3550"><circle cx="153" cy="105" r="1.9"/><circle cx="162" cy="106.5" r="1.9"/><circle cx="169" cy="104.8" r="1.9"/></g>
    <path d="M157 24h8v32l-2.5 16h-3L157 56Z" fill="#fbfeff" stroke="#33434b" stroke-width="2.2" stroke-linejoin="round"/><path d="M158.3 38h5.4v17.5l-2 14.5h-1.4l-2-14.5Z" fill="#f0a3b1"/><g fill="#8c3550"><circle cx="161" cy="45" r="1.9"/><circle cx="160.5" cy="54" r="1.9"/></g>
    <path d="M161 1c5 0 7 4 7 9 0 6-2 8-2 15h-10c0-7-2-9-2-15 0-5 2-9 7-9Z" fill="#b3161f"/><path d="M158 6c-1.2 2-1 5 0 8" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="2" stroke-linecap="round"/>` + GOUTTE(161, 77, "#f0a3b1") + `<circle cx="161" cy="91" r="1.9" fill="#8c3550"/>`,
  lame: `<path d="M24 88h116l36 18H60Z" fill="#dff0f5" stroke="#33434b" stroke-width="3" stroke-linejoin="round"/><ellipse cx="100" cy="97" rx="30" ry="6" fill="#a86fc0"/>` + GOUTTE(100, 62, "#7a2f8f") + PIPETTE(100, 56, "#7a2f8f") + X(88, 97, .35, 80) + X(104, 96, .35, 40) + X(114, 98, .35, 100),
  /* de haut en bas : oculaire, tête, tourelle et ses trois objectifs, lame sur la platine, condenseur, lampe ; la potence et les deux vis de mise au point à droite */
  microscope: `<path d="M84 104 77 87h14Z" fill="#ffd84d" fill-opacity=".85"/>
    <path d="M118 40c26 4 38 20 38 40 0 12-4 20-9 28h-22c8-8 12-16 12-26 0-13-8-20-20-22Z" fill="#eef6f8" stroke="#33434b" stroke-width="3" stroke-linejoin="round"/>
    <path d="M56 119v-5c0-5 3-7 8-7h86c6 0 9 3 9 8v4Z" fill="#33434b" stroke="#33434b" stroke-width="2" stroke-linejoin="round"/><path d="M74 107v-3c0-2 1-3 3-3h14c2 0 3 1 3 3v3Z" fill="#33434b"/><path d="M78 101h12" stroke="#ffd84d" stroke-width="3" stroke-linecap="round"/>
    <g transform="rotate(42 112 32)"><rect x="103" y="8" width="18" height="26" fill="#eef6f8" stroke="#33434b" stroke-width="3"/><path d="M104.5 16h15" stroke="#b3161f" stroke-width="4"/><rect x="100.5" y="0" width="23" height="9" rx="2.5" fill="#33434b"/><rect x="105" y="-4" width="14" height="6" rx="2" fill="#33434b"/></g>
    <path d="M66 43c0-10 6-15 15-15h34c9 0 14 5 14 12s-5 11-13 11H72c-4 0-6-3-6-8Z" fill="#eef6f8" stroke="#33434b" stroke-width="3" stroke-linejoin="round"/>
    <g stroke="#33434b" stroke-width="2" stroke-linejoin="round"><g transform="rotate(52 84 47)"><path d="M79 55h10v12l-2 4h-6l-2-4Z" fill="#c9d6db"/><path d="M79 63h10" stroke="#e0a800" stroke-width="3"/></g><g transform="rotate(-52 84 47)"><path d="M79 55h10v8l-2 4h-6l-2-4Z" fill="#c9d6db"/><path d="M79 61.5h10" stroke="#2f7fb5" stroke-width="3"/></g><path d="M78 54h12v14l-3 5h-6l-3-5Z" fill="#c9d6db"/><path d="M78 61h12" stroke="#b3161f" stroke-width="3.5"/></g>
    <path d="M70 50h28l-3 7H73Z" fill="#33434b" stroke="#33434b" stroke-width="2" stroke-linejoin="round"/>
    <rect x="54" y="80" width="84" height="7" rx="2.5" fill="#33434b"/><path d="M77 87h14l-2 6H79Z" fill="#33434b"/><rect x="62" y="76" width="44" height="4" fill="#dff0f5" stroke="#33434b" stroke-width="1.5"/><path d="M78 77.5h12" stroke="#a03fbf" stroke-width="3.5"/><path d="M99 74.5h11v6" fill="none" stroke="#33434b" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
    <circle cx="146" cy="88" r="10" fill="#33434b"/><circle cx="146" cy="88" r="5" fill="#b3161f"/>`,
};

/* ---------- types de pages ---------- */
const liens = (n) => `<div class="liens">${SCENES.completer.liens.slice(0, n).map((l) => `<button type="button" class="lien" data-fiche="${l.vers}"><strong>${l.nom}</strong>${l.detail}</button>`).join("")}</div>`;
const RENDU = {
  titre: (s) => `<img class="accueil" src="${img("accueil.webp")}" alt=""><h1 class="cache">${s.titre}</h1><p class="cache">${s.auteur}</p>
    <div class="depart">${partie.page ? `<p>${partie.fini ? "Tu as déjà tout terminé !" : "Une enquête est déjà commencée"}</p><button type="button" class="bouton fort" data-vers="${partie.page}">Reprendre</button><button type="button" class="bouton neuve">Nouvelle partie</button>`
      : `<button type="button" class="bouton fort" data-vers="${s.suivant}">Commencer</button>`}</div>`,
  avertissement: (s) => papier(`<h1>Avant de commencer</h1>${AVERTISSEMENT}<button type="button" class="bouton fort" data-vers="${s.suivant}">J'ai compris, c'est parti !</button>`, "avert"),
  crime: (s) => `<img class="accueil" src="${img(s.image)}" alt="Trois photos épinglées, chacune reliée à son texte par une ficelle. ${s.photos.map(([alt]) => alt).join(". ")}.">` + s.photos.map(([, titre, texte], i) => `<div class="etiquette e${i}"><h2>${titre}</h2><p>${texte}</p></div>`).join("") + fleches(s),
  note: (s) => papier(`${s.titre ? `<h1>${s.titre}</h1>` : ""}<p class="dit">${s.texte}</p>${s.sommaire ? liens(s.sommaire) : ""}${s.choix ? `<div class="choix">${s.choix.map(([t, v]) => `<button type="button" class="bouton fort" data-vers="${v}">${t}</button>`).join("")}</div>` : ""}`, "note" + (s.sommaire ? " avec-liens" : "")) + fleches(s),
  planche: (s) => (s.titre ? `<h1 class="bande">${s.titre}</h1>` : "") + `<div class="planche n${s.images.length} ${s.titre ? "titree" : ""} ${s.large ? "large" : ""}">${s.images.map(([f, alt, legende, n]) => papier(`<div class="vue ${f === "chromosomes-en-vrac.webp" ? "carree" : ""}"><img src="${img(f)}" alt="${alt}">${cercler(f, n)}</div>${legende ? `<p class="legende">${legende}</p>` : ""}${loupe(f, alt)}`, "feuille")).join("")}${papier(s.texte, "texte")}</div>` + fleches(s),
  fabrication: (s) => `<h1 class="bande">${s.titre}</h1><ol class="etapes">${s.etapes.map(([d, t], i) => `<li class="papier" style="--i:${i}">${PUNAISE}${DESSINS[d] ? `<svg viewBox="0 0 220 122" data-dessin="${d}" aria-hidden="true">${DESSINS[d]}</svg>` : `<img src="${img(d)}" alt="">`}<p><b>${i + 1}</b>${t}</p></li>`).join("")}</ol>` + fleches(s),
  trous: (s) => papier(`<h1>${s.titre}</h1><div class="phrase">${s.texte.replace(/\[([^\]]+)\]/g, (m, t) => `<button type="button" class="case" data-attendu="${t}" data-nom="Trou" style="min-width:${Math.max(6, t.length + 2) * .6}em"></button>`)}</div>
    <div class="reserve">${melanger(mots(s.texte)).map((c) => `<button type="button" class="carte" aria-pressed="false">${c}</button>`).join("")}</div>
    <p class="message" role="status">Remplis les blancs avec les bonnes réponses.</p><button type="button" class="bouton fort verifier">Vérifier</button>`, "trous") + fleches(s),
  "choix-image": (s) => papier(`<h1>${s.question}</h1>`, "enonce") + `<div class="duo ${s.images[0][0].startsWith("chromosome-") ? "petites" : ""}">${melanger(s.images.map((r, i) => [r, i])).map(([[f, alt], i], k) => { const nom = alt.replace(/[AB]$/, k ? "B" : "A"); return `<div class="papier feuille">${PUNAISE}<button type="button" class="reponse" data-r="${i}" aria-label="${nom}"><img src="${img(f)}" alt=""></button>${loupe(f, nom)}</div>`; }).join("")}</div>`,
  nombre: (s) => papier(`<h1>${s.question}</h1><form class="ecrire" novalidate><input inputmode="numeric" maxlength="4" autocomplete="off" aria-label="Ta réponse"><span>${s.unite}</span><button class="bouton fort">Répondre</button></form>`, "enonce avec-reponse") + `<div class="seule">${papier(`<div class="vue"><img src="${img(s.image[0])}" alt="${s.image[1]}"></div>${loupe(...s.image)}`, "feuille")}</div>`,
  paires: (s) => papier(`<h1>${s.question}</h1>`, "enonce") + `<div class="${s.images.length > 1 ? "duo" : "seule"}">${s.images.map((c, k) => `<div class="papier feuille">${PUNAISE}<div class="vue"><img src="${img(c.image[0])}" alt="${c.image[1]}">${zones(c.image[0]).map((z) => `<button type="button" class="paire" data-k="${k}" data-n="${z.n}" style="${z.style}" aria-label="${c.nom}, ${nomPaire(z.n)}"></button>`).join("")}</div>${s.images.length > 1 ? `<p class="legende">${k ? "<v>Homme</v>" : "<c>Femme</c>"}</p>` : ""}${loupe(...c.image)}</div>`).join("")}</div>`,
  anomalie: (s) => papier(s.texte, "enonce definition") + `<div class="attention">${papier(s.images.map(([f, alt]) => `<img src="${img(f)}" alt="${alt}">`).join(""), "feuille tordu")}${papier(s.attention, "texte")}</div>` + fleches(s),
  mur: (s) => fil(punaises("mur"), s.montres ? 1 : 9) + photos("mur", s.montres) + clous("mur") + (s.texte ? papier(`<p class="dit">${s.texte}</p>`, "bas") : `<h1 class="bande">Les suspects</h1>`) + fleches(s),
  suspect: (s) => { const p = SUSPECTS[s.qui]; return dossier(s) + `<h1 class="bande question">${s.question}</h1><div class="duo bas">${melanger([[p.caryotype, 1], [s.autre, 0]]).map(([f, bon], k) => { const nom = "Caryotype " + "AB"[k]; return `<div class="papier feuille">${PUNAISE}<button type="button" class="reponse" data-r="${bon}" aria-label="${nom}"><img src="${img(f)}" alt=""></button>${loupe(f, nom)}</div>`; }).join("")}</div>`; },
  "suspect-question": (s) => { const p = SUSPECTS[s.qui]; return dossier(s) + `<div class="gauche">${papier(`<div class="vue"><img src="${img(p.caryotype)}" alt="Caryotype de ${p.nom}"></div>${loupe(p.caryotype, "Caryotype de " + p.nom)}`, "feuille")}</div>` +
    papier(`<h1>${s.question}</h1><div class="reponses n${s.reponses.length}">${melanger(s.reponses.map((r, i) => [r, i])).map(([r, i]) => `<button type="button" class="bouton reponse" data-r="${i}">${r}</button>`).join("")}</div>`, "droite"); },
  accuse: (s) => fil(punaises("accuse"), 0) + photos("accuse", 5, { innocents: s.innocents, cliquables: true }) + clous("accuse") +
    papier(`<div class="paroles"><p>${s.texte}</p>${s.consigne ? `<p>${s.consigne}</p>` : ""}<p class="message" role="status"></p></div>` + (s.image ? `<div class="piece ${s.loupe ? "entiere" : ""}"><img src="${img(s.image[0])}" alt="${s.image[1]}">${s.noms ? `<p>${s.noms.map((n) => `<b>${n}</b>`).join("")}</p>` : ""}${s.loupe ? loupe(...s.image) : ""}</div>` : ""), "indice " + (s.coupable ? "final" : "")) + fleches(s),
  prison: (s) => { const p = SUSPECTS[s.qui]; return `<div class="cellule"><img src="${img(p.photo)}" alt="${p.alt}, derrière les barreaux"><img class="grille" src="${img("barreaux.webp")}" alt=""></div><img class="pancarte" src="${img("pancarte.webp")}" alt="${s.tampon}">` + fleches(s); },
  minuteur: (s) => { const t = LABO.test(partieDe(partie.reprise)) ? s.labo : s.enquete; return papier(`<h1>${t.titre}</h1><p class="dit ${t === s.labo ? "faux" : ""}">${t.texte}</p><strong role="timer">00:${String(s.secondes).padStart(2, "0")}</strong><i class="barre"><em></em></i>`, "note chrono") + `<button type="button" class="fleche suiv" data-vers="${partie.reprise}" aria-label="Recommencer" hidden>${FLECHE}</button>`; },
  completer: (s) => papier(`<h1>${s.titre}</h1><p>${s.texte}</p>${liens()}<button type="button" class="bouton fort vers-bonus" data-vers="bonus">${SCENES.bonus.bouton}</button>${ILE.encart(CLE)}`, "completer"),
  bonus: (s) => `<h1 class="cache">${s.titre}</h1><div class="bonus" aria-live="off"></div>`,
};

/* ---------- sons et réglages ---------- */
let muet = false;
const son = new Audio();
/* Safari n'autorise le son qu'après un clic : le premier clic « ouvre » le lecteur, sans rien faire entendre */
addEventListener("click", () => { son.src = "sons/minuteur.mp3"; son.muted = true; son.play().catch(() => {}).then(() => { son.pause(); son.muted = false; }); }, { once: true, capture: true });
const jouer = (f) => { if (muet) return; son.src = "sons/" + f; son.play().catch(() => {}); };
let nettoyer = null; // arrête minuteurs et écouteurs quand on quitte la page
function calme() { return document.documentElement.classList.contains("calme") || matchMedia("(prefers-reduced-motion:reduce)").matches; }

/* le fil rouge part d'une punaise, rejoint la suivante, puis vibre et se tend */
let ficelle = 0;
function tendre() {
  cancelAnimationFrame(ficelle);
  const brins = [...scene.querySelectorAll(":scope > .fil [data-fil]")].map((g) => ({ g, p: g.dataset.fil.split(",").map(Number), neuf: "neuf" in g.dataset }));
  let rang = 0; brins.forEach((b) => { b.depart = b.neuf ? 500 + 260 * rang++ : 0; });
  const tracer = ({ g, p: [x1, y1, x2, y2] }, k, creux) => { const x = x1 + (x2 - x1) * k, y = y1 + (y2 - y1) * k, d = k ? `M${x1} ${y1}Q${(x1 + x) / 2} ${(y1 + y) / 2 + creux * 2} ${x} ${y}` : ""; for (const c of g.children) c.setAttribute("d", d); };
  if (calme()) { brins.forEach((b) => tracer(b, 1, 5)); return; }
  const debut = performance.now();
  const image = () => {
    let encore = false; const t0 = performance.now() - debut;
    for (const b of brins) {
      const t = t0 - b.depart;
      if (!b.neuf) tracer(b, 1, 5);
      else if (t < 0) { tracer(b, 0, 0); encore = true; }
      else if (t < 360) { const k = 1 - (1 - t / 360) ** 3; tracer(b, k, 34 * k); encore = true; }
      else if (t < 1700) { const u = (t - 360) / 1000; tracer(b, 1, 5 + 29 * Math.exp(-4.2 * u) * Math.cos(19 * u)); encore = true; }
      else tracer(b, 1, 5);
    }
    if (encore) ficelle = requestAnimationFrame(image);
  };
  image();
}

/* à côté d'une image, le texte est écrit aussi gros que la place le permet */
function grandir() {
  const t = scene.querySelector(":scope > .planche.n1 > .texte, :scope > .attention > .texte"); if (!t) return;
  const haut = t.matches(".attention *") ? 455 : 505; let k = 38;
  do t.style.fontSize = k + "px"; while (t.offsetHeight > haut && --k > 22);
}
document.fonts?.ready.then(grandir);

/* le texte s'écrit au fil de la parole : la partie pas encore dite est masquée sans toucher au texte, donc les lecteurs d'écran lisent tout et rien ne se décale */
let finirTexte = null;
const lus = new Set(); // pages déjà lues : le texte s'affiche d'un coup
function parler(id) {
  const p = scene.querySelector(":scope > .papier .dit");
  if (!p || lus.has(id) || calme() || !CSS.highlights) return;
  lus.add(id);
  const noeuds = [], w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); while (w.nextNode()) noeuds.push(w.currentNode);
  const lettres = noeuds.flatMap((n) => [...n.data].map((c, i) => [n, i, c]));
  let t = 450; const quand = lettres.map(([, , c], i) => { const a = t; t += 19 + (/[.?!,]/.test(c) && !/[.?!]/.test(lettres[i + 1]?.[2] || "") ? 150 : 0); return a; });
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

/* ---------- étiquettes à glisser dans les trous ----------
   On peut glisser, ou cliquer l'étiquette puis la case. */
function etiquettes({ gagne: quandGagne, erreur }) {
  const cartes = [...scene.querySelectorAll(".carte")], cases = [...scene.querySelectorAll("button.case")];
  const message = scene.querySelector(".message"), verifier = scene.querySelector(".verifier");
  let pose = cases.map(() => null), prise = null, gagne = false;
  const afficher = () => {
    cartes.forEach((c) => { c.classList.toggle("posee", pose.includes(c)); c.setAttribute("aria-pressed", c === prise); });
    cases.forEach((b, i) => {
      const c = pose[i];
      b.className = "case" + (c ? " pleine" : "") + (prise ? " attend" : "") + (prise && c === prise ? " choisie" : "") + (gagne ? " bon" : "");
      b.innerHTML = c ? c.innerHTML : "";
      b.setAttribute("aria-label", `${b.dataset.nom} ${i + 1} : ${c ? c.textContent : "vide"}`);
    });
  };
  const placer = (c, i) => { // si l'étiquette vient d'une autre case, les deux sont échangées
    const origine = pose.indexOf(c), delogee = pose[i];
    if (origine >= 0) pose[origine] = delogee === c ? null : delogee;
    pose[i] = c; prise = null; afficher();
  };
  const retirer = (c) => { pose = pose.map((x) => x === c ? null : x); prise = null; afficher(); };
  const vientDeGlisser = { oui: false }, abandons = [], abandonner = () => abandons.forEach((f) => f());
  addEventListener("blur", abandonner);
  nettoyer = () => removeEventListener("blur", abandonner);
  const deplacable = (el, carteDe) => {
    let depart = null, fantome = null;
    const finir = () => { depart = null; fantome?.remove(); fantome = null; el.classList.remove("en-main"); };
    abandons.push(finir);
    el.addEventListener("pointerdown", (e) => {
      abandonner(); vientDeGlisser.oui = false;
      if (gagne || e.button || !carteDe()) return;
      depart = PIVOT.point(e); el.setPointerCapture(e.pointerId);
    });
    el.addEventListener("pointermove", (e) => {
      if (!depart) return;
      if (!e.buttons) { finir(); return; } // bouton relâché hors de la fenêtre : l'étiquette reprend sa place
      const [x, y] = PIVOT.point(e), dx = x - depart[0], dy = y - depart[1];
      if (!fantome) {
        if (Math.hypot(dx, dy) < 8) return;
        const r = PIVOT.boite(el), o = PIVOT.boite(scene);
        fantome = document.createElement("div");
        fantome.className = "carte fantome"; fantome.innerHTML = carteDe().innerHTML;
        fantome.style.cssText = `left:${(r.left - o.left) / echelle}px;top:${(r.top - o.top) / echelle}px;width:${r.width / echelle}px;height:${r.height / echelle}px`;
        scene.append(fantome); el.classList.add("en-main");
      }
      fantome.style.transform = `translate(${dx / echelle}px,${dy / echelle}px)`;
    });
    el.addEventListener("pointerup", (e) => {
      if (fantome) {
        vientDeGlisser.oui = true;
        const c = carteDe(), cible = document.elementFromPoint(e.clientX, e.clientY)?.closest("button.case");
        finir();
        if (cible) placer(c, cases.indexOf(cible)); else retirer(c);
      } else finir();
    });
    el.addEventListener("pointercancel", finir); el.addEventListener("lostpointercapture", finir);
  };
  const clic = (action) => () => { if (vientDeGlisser.oui) { vientDeGlisser.oui = false; return; } if (!gagne) action(); };
  cartes.forEach((c) => { deplacable(c, () => c); c.onclick = clic(() => { prise = prise === c ? null : c; afficher(); }); });
  cases.forEach((b, i) => {
    deplacable(b, () => pose[i]);
    b.onclick = clic(() => {
      if (prise && prise !== pose[i]) placer(prise, i);
      else if (prise) retirer(prise);           // deuxième clic sur la même étiquette : retour à la réserve
      else if (pose[i]) { prise = pose[i]; afficher(); }
    });
  });
  verifier.onclick = () => {
    prise = null; afficher();
    const bons = pose.map((c, i) => c?.textContent === cases[i].dataset.attendu);
    gagne = bons.every(Boolean); message.classList.toggle("alerte", !gagne);
    if (gagne) { afficher(); verifier.hidden = true; quandGagne(message); return; }
    cases.forEach((b, i) => { if (pose[i]) b.classList.add(bons[i] ? "bon" : "mauvais"); });
    message.textContent = pose.includes(null) ? "Il reste des cases vides." : erreur;
  };
  afficher();
}

/* ---------- comportements ---------- */
const choisir = (s) => scene.querySelectorAll(".reponse").forEach((b) => b.onclick = () => { const bon = (s.bonnes || [1]).includes(+b.dataset.r); repondre(s, bon); if (bon) aller(s.suivant); });
const ACTIONS = {
  titre() { const b = scene.querySelector(".neuve"); if (b) b.onclick = () => { partie = vierge(); lus.clear(); sauver(); aller("avertissement"); }; },
  trous() {
    const fleche = scene.querySelector(".suiv"); if (fleche) fleche.hidden = true;
    etiquettes({ erreur: "Pas encore : les mots en rouge ne sont pas à leur place.", gagne: (m) => { scene.querySelectorAll("button.case").forEach((b) => b.replaceWith(Object.assign(document.createElement("r"), { className: "retenir", textContent: b.dataset.attendu }))); scene.querySelector(".reserve").hidden = true; m.textContent = "C'est juste ! Note-le, puis continue avec la flèche."; if (fleche) fleche.hidden = false; } });
  },
  "choix-image": choisir, suspect: choisir, "suspect-question": choisir,
  nombre(s) {
    const champ = scene.querySelector("input");
    scene.querySelector("form").onsubmit = (e) => { e.preventDefault(); const n = champ.value.replace(/\D/g, ""); if (!n) { champ.focus(); return; } const bon = +n === s.reponse; repondre(s, bon); if (bon) aller(s.suivant); };
  },
  paires(s) { // il faut trouver la bonne paire sur chaque caryotype, dans n'importe quel ordre
    const reste = new Set(s.images.keys()); let t;
    scene.querySelectorAll("button.paire").forEach((b) => b.onclick = () => {
      const k = +b.dataset.k; if (!reste.has(k) && +b.dataset.n === s.images[k].bonne) return;
      if (+b.dataset.n !== s.images[k].bonne) return repondre(s, false);
      b.classList.add("trouvee", ...[teinte(s.images[k].image[0])].filter(Boolean)); b.innerHTML = CERCLE; b.setAttribute("aria-label", b.ariaLabel + ", trouvé"); reste.delete(k);
      if (!reste.size) { repondre(s, true); t = setTimeout(() => aller(s.suivant), calme() ? 0 : 900); }
    });
    nettoyer = () => clearTimeout(t);
  },
  mur(s) { if (s.montres) scene.querySelectorAll(".suspect")[s.montres - 1].classList.add("nouveau"); },
  accuse(s) {
    const reste = new Set(s.cibles), message = scene.querySelector(".message"), fleche = scene.querySelector(".suiv"); let t; if (fleche) fleche.hidden = true;
    scene.querySelectorAll("button.photo:not([disabled])").forEach((b) => b.onclick = () => {
      const boite = b.parentNode, cle = boite.dataset.cle, p = SUSPECTS.find((x) => x.cle === cle);
      if (!reste.size || boite.classList.contains("innocent")) return;
      if (!reste.has(cle)) return repondre(s, false);
      reste.delete(cle);
      if (s.coupable) { repondre(s, true); boite.classList.add("coupable"); b.insertAdjacentHTML("beforeend", CERCLE); t = setTimeout(() => aller(s.suivant), calme() ? 0 : 1100); return; }
      boite.classList.add("innocent", "vient"); b.insertAdjacentHTML("beforeend", CROIX); b.setAttribute("aria-label", p.nom + ", innocenté");
      const libres = s.cibles.filter((c) => !reste.has(c)).map((c) => SUSPECTS.find((x) => x.cle === c));
      message.innerHTML = `<v>${libres.map((x) => x.nom).join(" et ")} : innocenté${libres.every((x) => /féminin/.test(x.lignes[1])) ? "e" : ""}${libres.length > 1 ? "s" : ""} !</v>`;
      if (!reste.size) { repondre(s, true); if (fleche) { fleche.hidden = false; fleche.focus({ preventScroll: true }); } }
    });
    nettoyer = () => clearTimeout(t);
  },
  minuteur(s) {
    const texte = scene.querySelector("[role=timer]"), barre = scene.querySelector(".barre em"), fleche = scene.querySelector(".suiv"), fin = Date.now() + s.secondes * 1000;
    const t = setInterval(() => {
      const reste = Math.max(0, fin - Date.now());
      texte.textContent = "00:" + String(Math.ceil(reste / 1000)).padStart(2, "0");
      barre.style.width = 100 - reste / s.secondes / 10 + "%";
      if (!reste) { clearInterval(t); partie.attente = false; sauver(); jouer("minuteur.mp3"); fleche.hidden = false; fleche.focus({ preventScroll: true }); }
    }, 100);
    nettoyer = () => { clearInterval(t); son.pause(); };
  },
  bonus(s) {
    const jeu = ouvrirBonus(scene.querySelector(":scope > .bonus"), s, { calme, muet: () => muet }), credits = document.getElementById("btn-credits");
    credits.addEventListener("click", jeu.pause);
    nettoyer = () => { jeu.arreter(); credits.removeEventListener("click", jeu.pause); };
  },
};

/* ---------- navigation ---------- */
let sceneAvant = null;
function afficherScene() {
  const demande = location.hash.slice(1), id = Object.hasOwn(SCENES, demande) ? demande : DEPART, s = SCENES[id];
  const ailleurs = detour(id);
  if (ailleurs) { location.replace("#" + ailleurs); return; }
  if (nettoyer) { nettoyer(); nettoyer = null; }
  if (partie.retour && !(sceneAvant?.id === partie.retour && SCENES.completer.liens.some((l) => l.vers === id))) partie.retour = false; // on ne reste en « retour à la fiche » que sur la page choisie
  if (id === "completer") { partie.fini = true; ILE.ajouter(CLE); }
  if (!partie.retour && !["accueil", "avertissement", "perdu", "bonus"].includes(id)) partie.page = partie.fini ? "completer" : id;
  sauver();
  document.getElementById("btn-accueil").hidden = id === "accueil"; ILE.bouton(id === "bonus");
  document.getElementById("btn-liste").hidden = id === "completer" || !partie.fini;
  if (fenetre.open) fenetre.close();
  finirTexte?.();
  // l'ancienne page reste un instant par-dessus et s'efface en fondu ; le tableau de liège, lui, ne bouge pas
  const ancienne = document.createElement("div");
  ancienne.className = "ancienne type-" + sceneAvant?.type; ancienne.inert = true;
  scene.querySelectorAll(".ancienne, .fantome").forEach((x) => x.remove());
  ancienne.append(...[...scene.childNodes].filter((n) => !n.matches?.("#liege")));
  scene.className = "type-" + s.type + (sceneAvant ? "" : " premiere");
  scene.insertAdjacentHTML("beforeend", RENDU[s.type](s));
  ACTIONS[s.type]?.(s);
  tendre(); grandir();
  if (["note", "mur"].includes(s.type)) parler(id);
  if (sceneAvant) { scene.append(ancienne); setTimeout(() => ancienne.remove(), 500); }
  sceneAvant = s;
  if (!scene.contains(document.activeElement) || document.activeElement === document.body) scene.focus({ preventScroll: true });
  const prochaine = SCENES[s.suivant]; // images de la page suivante, chargées d'avance
  if (prochaine) for (const f of new Set(JSON.stringify([prochaine, SUSPECTS[prochaine.qui]]).match(/[\w-]+\.webp/g))) new Image().src = img(f);
}
function aller(id) { if (location.hash === "#" + id) afficherScene(); else location.hash = id; }
function ouvrir(html, genre = "") { document.getElementById("fenetre-contenu").innerHTML = html; fenetre.className = genre; fenetre.showModal(); fenetre.scrollTop = 0; }

document.addEventListener("click", (e) => {
  finirTexte?.();
  const b = e.target.closest("[data-vers],[data-loupe],[data-infos],[data-fiche]"); if (!b) return;
  if (b.dataset.fiche) { partie.retour = sceneAvant.id; sauver(); return aller(b.dataset.fiche); }
  if (b.dataset.vers) return aller(b.dataset.vers);
  if (b.dataset.loupe) return ouvrir(`<img src="${img(b.dataset.loupe)}" alt="${b.dataset.alt}">`, "agrandi");
  const p = SUSPECTS[b.dataset.infos]; ouvrir(`<h2>${p.nom}</h2><div class="fiche"><div><img src="${img(p.photo)}" alt="${p.alt}">${identite(p)}</div><img src="${img(p.caryotype)}" alt="Caryotype de ${p.nom}"></div>`, "agrandi");
});
document.addEventListener("keydown", (e) => {
  if (fenetre.open || e.repeat || e.altKey || e.ctrlKey || e.metaKey || e.target.matches("input")) return;
  const b = e.key === "ArrowRight" ? scene.querySelector(":scope > .suiv:not([hidden])") : e.key === "ArrowLeft" ? scene.querySelector(":scope > .prec") : null;
  if (b) b.click();
});
fenetre.addEventListener("click", (e) => { const r = fenetre.getBoundingClientRect(), dehors = e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
  if (e.target.closest(".fermer") || e.target === fenetre && dehors) fenetre.close(); });
document.getElementById("btn-credits").onclick = () => ouvrir(`<h2>Sources et crédits</h2>${DROITS}${AVERTISSEMENT}<ul class="credits">${CREDITS.map((c) => `<li><strong>${c.quoi}</strong><br>${c.source}</li>`).join("")}</ul>
  <p>Polices : Just Another Hand (licence libre Apache), Cutive Mono et Roboto (licence libre SIL Open Font). Ta progression reste dans ce navigateur : rien n'est envoyé. Vous êtes ayant droit et souhaitez le retrait d'une image ? Signalez-le sur la page GitHub du projet : elle sera retirée.</p>`);
document.getElementById("btn-accueil").onclick = () => aller("accueil");
document.getElementById("btn-liste").onclick = () => aller("completer");
document.getElementById("btn-son").onclick = (e) => { muet = !muet; if (muet) son.pause(); e.target.textContent = "Son : " + (muet ? "coupé" : "activé"); };
const btnAnim = document.getElementById("btn-anim");
const reglerAnim = (non) => { document.documentElement.classList.toggle("calme", non); btnAnim.textContent = "Animations : " + (non ? "coupées" : "activées"); };
btnAnim.onclick = () => { const non = !document.documentElement.classList.contains("calme"); reglerAnim(non); finirTexte?.(); if (non) tendre();
  try { localStorage.setItem(CLE + "-calme", non ? "1" : ""); } catch { /* stockage indisponible */ } };
try { reglerAnim(!!localStorage.getItem(CLE + "-calme")); } catch { /* idem */ }

let echelle = 1;
function ajuster() {
  const racine = document.documentElement, pied = document.querySelector("footer"), v = window.visualViewport, pivote = racine.classList.contains("pivote"); // voir plein-ecran.js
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
