/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/nouveaux-alleles/ */
"use strict";
const scene = document.getElementById("scene");
const cadre = document.getElementById("cadre");
const fenetre = document.getElementById("fenetre");
const DEPART = "accueil";
const img = (f) => "images/" + (f.endsWith(".gif") && calme() ? f.replace(".gif", ".jpg") : f); // animations coupées : chaque GIF a son image fixe en .jpg

/* ---------- partie en cours, gardée uniquement dans le navigateur de l'élève ---------- */
const CLE = "nouveaux-alleles";
scene.dataset.lot = "RGFtaWVuIENhbXBhZ25hdWQsIG5vdXZlYXV4LWFsbGVsZXMsIDIwMjY=";
// attente : erreur au test, le minuteur doit aller au bout avant de recommencer ; suite : questions du test réussies d'affilée (une erreur la remet à zéro) ; retour : l'élève est revenu compléter sa fiche ; fini : tout est réussi, le sommaire (page « completer ») reste accessible partout
const vierge = () => ({ page: "", vues: [], essais: {}, ok: {}, rate: "", suite: 0, attente: false, retour: false, fini: false });
/* ancienne page gardée par le navigateur, sans ile.js : l'activité marche quand même */
window.ILE ||= { contient: () => false, ajouter() {}, encart: () => "", bouton() {} };
let partie = vierge();
try { partie = { ...partie, ...JSON.parse(localStorage.getItem(CLE)) }; } catch { /* stockage indisponible */ }
if (partie.fini) ILE.ajouter(CLE); // activité finie avant la création de l'île des mini-jeux
const sauver = () => { try { localStorage.setItem(CLE, JSON.stringify(partie)); } catch { /* idem */ } };
function noter(id, bon) { // compte les essais jusqu'à la première réussite
  if (!partie.ok[id]) { partie.essais[id] = (partie.essais[id] || 0) + 1; if (bon) partie.ok[id] = true; }
  partie.rate = bon ? "" : id;
  if (QUIZ.includes(id)) { partie.suite = bon ? Math.max(partie.suite, QUIZ.indexOf(id) + 1) : 0; partie.attente = !bon; }
  sauver();
}
const QUIZ = ["q1", "q2", "q3", "q4", "q5"];
for (const [id, s] of Object.entries(SCENES)) s.id = id;
let muet = false;
const carillon = new Audio(); // son du minuteur
let nettoyer = null; // arrête le minuteur quand on quitte la page

/* typographie française : ne pas couper « super-pouvoirs », ni isoler « ? ! : » en début de ligne */
const typo = (t) => t.replace(/(\p{L})-(?=\p{L})/gu, "$1-\u2060").replace(/ ([?!:;»])/g, "\u00a0$1").replace(/« /g, "«\u00a0");
for (const s of Object.values(SCENES)) {
  for (const o of [s, s.fictif, s.reel]) if (o?.texte) o.texte = typo(o.texte);
  if (s.reel) s.reel.contexte = typo(s.reel.contexte || "");
  if (s.consigne) s.consigne = typo(s.consigne);
  if (s.question) { s.question = typo(s.question); s.reponses = s.reponses.map(typo); }
}

/* ---------- petits composants ---------- */
const FLECHE = `<svg viewBox="0 0 72 62" aria-hidden="true"><path d="M14 19h22V7c0-5 5-7 9-4l24 23c3 3 3 7 0 10L45 59c-4 3-9 1-9-4V43H14C6 43 2 37 2 31s4-12 12-12z"/></svg>`;
const RETOUR = `<svg viewBox="0 0 72 62" aria-hidden="true"><path d="M58 19H36V7c0-5-5-7-9-4L3 26c-3 3-3 7 0 10l24 23c4 3 9 1 9-4V43h22c8 0 12-6 12-12s-4-12-12-12z"/><path d="M19 23l-6 6 6 6M14 29h15c7 0 7 10 0 10h-7" class="creux"/></svg>`;
const retourListe = (v) => partie.retour && ["labo", "cabinet"].includes(v) ? "completer" : v; // un document ramène à la liste
const suivant = (s, cls = "") => s.suivant ? `<button class="fleche suiv ${cls}" data-vers="${retourListe(s.suivant)}" aria-label="Page suivante">${FLECHE}</button>` : "";
const precedent = (s) => s.precedent ? `<button class="fleche prec" data-vers="${s.precedent}" aria-label="Page précédente">${RETOUR}</button>` : "";
const fond = (f, cls = "") => `<img class="fond ${cls}" src="${img(f)}" alt="">` + (f === LABO && !cls ? ECRANS : "");
const ECRANS = `<svg class="ecrans" viewBox="0 0 1280 720" aria-hidden="true"><clipPath id="grand-ecran"><polygon points="677,64 938,12 953,247 690,264"/></clipPath>
  <linearGradient id="balayage" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fd8ff" stop-opacity="0"/><stop offset=".85" stop-color="#9fd8ff" stop-opacity=".35"/><stop offset="1" stop-color="#e8f7ff" stop-opacity=".7"/></linearGradient>
  <g clip-path="url(#grand-ecran)"><rect class="balayage" x="660" y="-60" width="310" height="60" fill="url(#balayage)" transform="rotate(-8 815 130)"/></g>
  <polygon class="lueur l1" points="760,386 834,386 800,452 727,449"/><polygon class="lueur l2" points="356,305 437,306 432,341 352,339"/><polygon class="lueur l3" points="1190,330 1201,330 1201,381 1191,381"/><polygon class="lueur l1" points="1239,327 1253,327 1254,388 1240,386"/></svg>`;
const lignes = (t) => t.split("<br>").map((l) => `<span>${l}</span>`).join("");
const indice = (s) => { const r = s.indice && SCENES[partie.rate]?.relire; return r ? `<span class="indice">À relire : ${r}</span>` : ""; };
const bandeau = (s) => `<div class="bandeau ${s.enHaut ? "haut" : ""} ${s.grand ? "grand" : ""}">${precedent(s)}<p>${lignes(s.texte)}${indice(s)}</p>${suivant(s)}</div>`;
const melanger = (t) => { t = [...t]; for (let i = t.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [t[i], t[j]] = [t[j], t[i]]; } return t; };
const etiquette = (t) => `<h2 class="etiquette"><span>${t}</span></h2>`;
/* personnages vivants : l'image, plus ce qui bouge par-dessus, en pixels de l'image.
   œil : [couleur de la paupière, contour de l'œil, ligne des cils, épaisseur des cils] ; copie : zone de l'image dédoublée pour les flammes */
const VIVANTS = {
  "izuku.png": { t: [692, 1476], yeux: [
    ["#fdd5b5", "M275 336Q286 317 304 314Q336 308 357 328Q362 345 360 362Q354 388 341 400Q318 408 296 405Q278 399 272 378Q269 354 275 336Z", "M272 370Q312 408 359 370", 8],
    ["#fdd5b5", "M413 338Q424 317 446 312Q476 309 495 336Q499 352 497 374Q490 397 472 404Q446 408 428 399Q414 387 410 366Q409 350 413 338Z", "M411 370Q454 408 498 369", 8]] },
  "aizawa.png": { t: [572, 1236], yeux: [
    ["#b89478", "M220 210L225 197L246 190L255 195L253 206L240 212Z", "M221 210L253 206", 4],
    ["#a48a72", "M297 205L300 191L338 186L342 201L326 206Z", "M298 204L326 207L341 201", 4]] },
  "izuku-hero.png": { t: [583, 900], yeux: [
    ["#fdd9bf", "M218 292Q222 274 240 267Q262 265 270 282Q272 300 264 312Q246 320 226 315Q217 306 218 292Z", "M217 296Q242 320 271 296", 6],
    ["#b47e66", "M302 284Q311 270 328 266Q347 270 352 290Q353 305 342 314Q324 319 307 312Q300 300 302 284Z", "M301 296Q327 320 355 294", 6]] },
  "uraraka.png": { t: [492, 507], yeux: [
    ["#fbdccb", "M311 160Q313 142 330 137Q345 139 349 156Q349 167 336 170Q318 170 311 160Z", "M311 159Q330 175 350 157", 4],
    ["#fbdccb", "M362 163Q365 152 378 150Q388 153 388 162Q384 175 372 178Q361 175 362 163Z", "M362 167Q374 181 387 165", 4]] },
  "all-might.png": { t: [842, 946], eclat: [423, 211] },
  "all-might-bras.png": { t: [814, 1306], eclat: [420, 201] },
  "todoroki.png": { t: [826, 710], copie: [["580,0 826,0 826,200 790,260 740,300 690,305 650,250 585,200", "700px 295px"]] },
  "bakugo.png": { t: [1096, 966], copie: [["10,80 372,80 385,200 340,270 485,330 485,480 470,600 330,640 10,570", "250px 400px"], ["758,125 985,125 985,335 758,335", "840px 250px"]] },
};
const vivant = (f, cls, alt) => { const v = VIVANTS[f], [l, h] = v.t, image = `<image href="${img(f)}" width="${l}" height="${h}"/>`, nom = f.replace(".png", "");
  return `<svg class="vivant ${cls}" viewBox="0 0 ${l} ${h}" role="img" aria-label="${alt}">${image}
    ${v.yeux ? `<g class="paupieres">${v.yeux.map(([peau, oeil, cils, e]) => `<path d="${oeil}" fill="${peau}"/><path d="${cils}" fill="none" stroke="#17100f" stroke-width="${e}" stroke-linecap="round"/>`).join("")}</g>` : ""}
    ${v.eclat ? `<path class="eclat" style="transform-origin:${v.eclat[0]}px ${v.eclat[1]}px" transform="translate(${v.eclat})" d="M0-20Q2-2 20 0Q2 2 0 20Q-2 2-20 0Q-2-2 0-20Z"/>` : ""}
    ${(v.copie || []).map(([zone, base], i) => `<clipPath id="${nom}-${i}"><polygon points="${zone}"/></clipPath><g class="flamme f${i}" style="transform-origin:${base}"><g clip-path="url(#${nom}-${i})">${image}</g></g>`).join("")}</svg>`; };
const PERSOS = {
  izuku: vivant("izuku.png", "perso p-izuku", "Izuku Midoriya"),
  aizawa: vivant("aizawa.png", "perso p-aizawa", "Shota Aizawa"),
  duo: vivant("all-might-bras.png", "perso p-allmight", "All Might") + vivant("izuku.png", "perso p-izuku duo", "Izuku Midoriya"),
};
const P = `<i class="P">P</i>`, N = `<i class="N">N</i>`;
const geno = (g) => `<span class="geno">(${g ? ` ${g[0] === "P" ? P : N}//${g[1] === "P" ? P : N} ` : `<i class="vide"></i>//<i class="vide"></i>`})</span>`;
const pheno = (p) => `<span class="geno">[${p ? ` ${p === "P" ? P : N} ` : `<i class="vide"></i>`}]</span>`;
const gamete = (p) => `<span class="geno">(${p ? ` ${p === "P" ? P : N} ` : `<i class="vide large"></i>`})</span>`;
const oeuf = (g) => geno(g) + pheno(g ? (g.includes("P") ? "P" : "N") : "");

function arbre(champs) {
  const cle = (id, g, p) => champs
    ? `<label>Génotype <input id="g-${id}" data-id="${id}" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="12" placeholder="(  //  )"></label><span>Phénotype ${pheno(p)}</span>`
    : `<span>Génotype ${geno("")}</span><span>Phénotype ${pheno("")}</span>`;
  const membre = (id, image, alt, nom, lien, alter, p) => `<div class="membre ${id}"><div class="portrait"><img src="${img(image)}" alt="${alt}"></div>
      <div class="identite"><strong>${nom}</strong> (${lien})<small>Alter : ${alter}</small><div class="genes">${cle(id, "", p)}</div></div></div>`;
  return `<div class="arbre">
    <svg class="liens" viewBox="0 0 800 700" aria-hidden="true"><path d="M196 268v64h408v-64M400 332v68"/></svg>
    ${membre("mere", "inko.png", "Inko Midoriya", "Inko Midoriya", "mère", "attraction mineure d'objets", "P")}
    ${membre("pere", "hisashi.png", "Silhouette de Hisashi Midoriya", "Hisashi Midoriya", "père", "crache du feu", "P")}
    ${membre("enfant", "izuku-enfant.png", "Izuku Midoriya enfant", "Izuku Midoriya", "enfant", "zéro", "N")}
  </div>`;
}

/* etape : 0 vide, 1 parents, 2 gamètes, 3 fécondations, "jeu" = exercice, "calcul" = rempli et cliquable */
function tableau(etape) {
  const reel = etape === "jeu" || etape === "calcul", n = reel ? 9 : etape;
  const parent = (nom, image, alt) => n < 1 ? "" : `<div class="tete">${reel ? `<img src="${img(image)}" alt="${alt}">` : nom}</div>
    <div><small>Génotype :</small>${geno(reel ? "PN" : "")}</div><div><small>Phénotype :</small>${pheno(reel ? "P" : "")}</div>`;
  const g = (a) => n < 2 ? "" : gamete(reel ? a : "");
  const c = (i, x) => etape === "jeu" ? `<button type="button" class="case" data-case="${i}" aria-label="Case ${i + 1} : vide"></button>` : etape === "calcul" ? `<button type="button" class="case" data-case="${i}" aria-pressed="false">${oeuf(x)}</button>` : `<div class="case">${n < 3 ? "" : oeuf(reel ? x : "")}</div>`;
  return `<div class="tableau">
    <div class="titre-tab">TABLEAU<br>DE<br>CROISEMENT</div><div class="parent1">${parent("PARENT<br>1", "inko.png", "Inko, la mère")}</div>
    <div class="parent2">${parent("PARENT<br>2", "hisashi.png", "Hisashi, le père")}</div>
    <div class="gam mot">${n < 2 ? "" : "GAMÈTES<br>PRODUITS"}</div><div class="gam">${g("P")}</div><div class="gam">${g("N")}</div>
    <div class="gam">${g("P")}</div>${c(0, "PP")}${c(1, "PN")}
    <div class="gam">${g("N")}</div>${c(2, "PN")}${c(3, "NN")}
  </div>`;
}

const duoTitre = (s) => `<div class="ecran-titre ${s.fin ? "fin" : ""}">
  <div class="affiche"><div class="bande"></div>
    <img class="ua g" src="${img("logo-ua.png")}" alt=""><img class="ua d" src="${img("logo-ua.png")}" alt="">
    ${vivant("all-might.png", "t-allmight", "All Might")}${vivant("aizawa.png", "t-aizawa", "Shota Aizawa")}
    <div class="ecusson"><div><h1>${s.titre}</h1></div></div>
    ${s.fin ? vivant("izuku-hero.png", "t-hero", "Izuku en costume de héros") : `<p class="t-haut">${s.haut}</p><p class="t-bas">${s.bas}</p>`}
  </div>
  ${!s.fin && partie.page ? `<div class="bas-titre reprise"><p>${partie.fini ? "Tu as déjà tout terminé !" : "Une partie est déjà commencée"}</p><button type="button" class="bouton" data-vers="${partie.page}">Reprendre</button><button type="button" class="bouton neuve">Nouvelle partie</button></div>` : `<div class="bas-titre">${precedent(s)}<p>${s.slogan}${s.signature ? `<small>${s.signature}</small>` : ""}</p>${s.bonus ? `<button type="button" class="bouton dore" data-vers="${s.bonus.vers}">${s.bonus.texte}</button>` : ""}${suivant(s)}</div>`}</div>`;

const immeubles = () => { // silhouette de ville derrière la problématique
  let d = "M0 330"; const h = [120, 60, 150, 95, 180, 70, 130, 40, 165, 90, 140, 55, 175, 100, 60, 150];
  h.forEach((v, i) => { d += `V${v}H${(i + 1) * 80}`; }); return `<svg class="ville" viewBox="0 0 1280 330" preserveAspectRatio="none" aria-hidden="true"><path d="${d}V330z"/></svg>`;
};

/* bilan de fin : essais par notion */
function bilanEleve() {
  const faites = Object.values(SCENES).filter((s) => s.notion).map((s) => {
    const n = partie.essais[s.id] || 0, ok = !!partie.ok[s.id];
    return { notion: s.notion, relire: s.relire, etat: !n ? "rien" : ok && n === 1 ? "top" : "revoir", texte: !n ? "pas fait" : `${ok ? "✓ " : ""}${n} essai${n > 1 ? "s" : ""}${ok ? "" : ", non réussi"}` };
  });
  const aRelire = faites.filter((l) => l.etat !== "top").map((l) => l.relire), num = [...new Set(aRelire.filter((t) => t.startsWith("Document")).join().match(/\d/g))].sort();
  const relire = [num.length ? `Document${num.length > 1 ? "s" : ""} ${num.join(", ").replace(/, (\d)$/, " et $1")}` : "", ...aRelire.filter((t) => !t.startsWith("Document")).map((t) => t[0].toUpperCase() + t.slice(1))].filter(Boolean);
  return { lignes: faites, score: faites.filter((l) => l.etat === "top").length, revoir: [...new Set(relire)] };
}
addEventListener("beforeprint", () => {
  const b = bilanEleve(), z = document.getElementById("imprimer");
  z.innerHTML = `<h1>L'apparition de nouveaux allèles</h1><p>Prénom et classe : <strong></strong></p><p>Date : ${new Date().toLocaleDateString("fr-FR", { dateStyle: "long" })}</p><p>Réussi du premier coup : <b>${b.score} sur ${b.lignes.length}</b></p>
    <table><thead><tr><th>Notion</th><th>Résultat</th></tr></thead><tbody>${b.lignes.map((l) => `<tr><td>${l.notion}</td><td>${l.texte}</td></tr>`).join("")}</tbody></table><p>À revoir : ${b.revoir.join(", ") || "rien, bravo !"}</p>`;
  z.querySelector("strong").textContent = document.getElementById("prenom")?.value || "……………………………………";
});

/* rectangle qui entoure un contour « x,y x,y … » */
function contour(points) {
  const p = points.split(" ").map((q) => q.split(",").map(Number)), xs = p.map((q) => q[0]), ys = p.map((q) => q[1]);
  const x = Math.min(...xs), y = Math.min(...ys);
  return { x, y, l: Math.max(...xs) - x, h: Math.max(...ys) - y };
}

/* bulles du cabinet, dessinées en coordonnées de la scène : le docteur parle, la mère pense à sa famille */
const NUAGE = [[800, 112, 62, 54], [852, 76, 66, 50], [928, 70, 70, 50], [986, 104, 60, 52], [958, 152, 72, 48], [880, 158, 76, 46], [815, 150, 56, 42], [890, 110, 96, 62], [886, 217, 13, 11], [868, 233, 7, 6]];
const nuage = (plus) => NUAGE.map(([x, y, l, h]) => `<ellipse cx="${x}" cy="${y}" rx="${l + plus}" ry="${h + plus}"/>`).join("");
const vignette = (f, x, y, l, h) => `<image href="${img(f)}" x="${x}" y="${y}" width="${l}" height="${h}"/>`;
const BULLES = {
  parole: `<g class="bulle" style="transform-origin:368px 244px"><path class="papier" stroke="#8d8088" stroke-width="1.5" stroke-linejoin="round" d="M410 104H596Q614 104 614 122V170Q614 188 596 188H450L368 244L412 188H410Q392 188 392 170V122Q392 104 410 104Z"/>
    ${vignette("yeux.jpg", 404, 116, 110, 60)}${vignette("cheveux.jpg", 522, 116, 80, 60)}</g>`,
  pensee: `<g class="bulle" style="transform-origin:868px 240px"><g transform="translate(868 240) scale(.72) translate(-868 -240)"><g fill="#8d8088">${nuage(2)}</g><g class="papier">${nuage(0)}</g><path d="M836 116v10h120v-10M896 126v12" fill="none" stroke="#7a1f45" stroke-width="4"/>
    ${vignette("inko.png", 778, 28, 112, 112)}${vignette("hisashi.png", 924, 44, 68, 72)}${vignette("izuku-enfant.png", 871, 136, 50, 64)}</g></g>`,
};

/* ---------- types de pages ---------- */
const RENDU = {
  avertissement: (s) => `<div class="avert"><h1>Avant de commencer</h1><div>${AVERTISSEMENT}</div><button class="bouton" data-vers="${s.suivant}">J'ai compris, c'est parti !</button></div>${precedent(s)}`,
  titre: duoTitre,
  video: (s) => `<div class="ecran-titre"><div class="affiche sobre"><img class="ua g" src="${img("logo-ua.png")}" alt=""><img class="ua d" src="${img("logo-ua.png")}" alt="">
      <div class="lecteur"><button class="lancer" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4l14 8-14 8z"/></svg>Lancer la vidéo<small>Elle est hébergée par ${s.nom}.</small></button></div></div>
      <div class="bas-titre">${precedent(s)}<p>${s.titre}</p>${suivant(s)}${s.accueil ? `<button class="bouton maison" data-vers="accueil">Accueil</button>` : ""}</div></div>`,
  problematique: (s) => `<div class="probleme">${immeubles()}
      ${vivant("all-might-bras.png", "h1", "All Might")}${vivant("uraraka.png", "h2", "Ochaco Uraraka")}${vivant("todoroki.png", "h3", "Shoto Todoroki")}${vivant("bakugo.png", "h4", "Katsuki Bakugo")}<img class="h5" src="${img("izuku-action.png")}" alt="Izuku Midoriya">
      <div class="colonne">${etiquette("Problématique")}<p class="grande-question">${s.texte}</p><button class="reponse next" data-vers="${s.suivant}">Next</button></div></div>`,
  dialogue: (s) => fond(s.fond) + (PERSOS[s.perso] || "") + bandeau(s),
  exploration: (s) => fond(s.fond) + s.zones.map((z, i) => { const c = z.forme ? contour(z.forme) : z;
      return `<button class="zone ${partie.vues.includes(z.vers || z.fenetre) ? "vue" : ""} ${z.forme ? "decoupe" : ""} ${c.y > 480 ? "nom-haut" : c.y + c.h > 600 ? "nom-milieu" : ""} ${z.bulle || ""}" data-i="${i}" style="left:${c.x}px;top:${c.y}px;width:${c.l}px;height:${c.h}px" aria-label="${z.nom}">
        ${z.forme ? `<svg viewBox="${c.x} ${c.y} ${c.l} ${c.h}" aria-hidden="true">${z.lumiere ? `<defs><linearGradient id="faisceau" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff8dc" stop-opacity=".75"/><stop offset="1" stop-color="#fff8dc" stop-opacity=".12"/></linearGradient></defs><polygon class="lumiere" points="${z.lumiere}"/>` : ""}<polygon class="trace" points="${z.forme}"/>${BULLES[z.bulle] || ""}</svg>` : ""}<span class="nom">${z.nom}</span></button>`; }).join("") +
      `<p class="consigne">${s.consigne}</p>${precedent(s)}${suivant(s)}`,
  drosophiles: (s) => fond("fond-labo.jpg", "zoom") + `<div class="doc gauche">${s.texte}</div>
      <figure class="ecran"><img src="${img("drosophiles.jpg")}" alt="À gauche, tête de drosophile normale avec des antennes. À droite, tête de drosophile mutante avec des pattes à la place des antennes."><figcaption><span class="orange">Drosophile<br>normale</span><b>Drosophile<br>mutante</b></figcaption></figure>${suivant(s)}`,
  schema: (s) => fond("fond-labo.jpg", "zoom") + `<div class="schema"><div class="calque"><img src="${img("schema-mutation.png")}" alt="Une mutation dans une cellule du corps n'est transmise qu'à quelques cellules. Une mutation dans une cellule des gonades peut passer dans un gamète, puis à un enfant après la fécondation.">
      ${s.bulles.map((b, i) => `<button type="button" class="point pt${i}" aria-label="${b}"><span>${b}</span></button>`).join("")}</div></div><p class="legende">${s.texte}</p>${suivant(s)}`,
  comparaison: (s) => { const c = (x, t) => `<div class="cote ${t}"><span class="genre">${t === "fictif" ? "Fictif" : "Réel"}</span>${x.contexte ? `<div class="photo" tabindex="0"><img src="${img(x.image)}" alt="${x.alt}"><p>${x.contexte}</p></div>` : `<img src="${img(x.image)}" alt="${x.alt}">`}<div class="fiche"><strong>Nom : ${x.nom}</strong><p>${x.texte}</p></div></div>`;
    return fond("fond-labo.jpg", "sombre") + (s.titre ? etiquette(s.titre) : "") + `<div class="compare ${s.titre ? "avec-titre" : ""}">${c(s.fictif, "fictif")}${c(s.reel, "reel")}</div>${precedent(s)}${suivant(s)}
    <p class="aide-mot">${s.titre ? "<strong>Alter</strong> : nom des super-pouvoirs dans My Hero Academia. <strong>Symptôme</strong> : caractère lié à une maladie, qui permet de la déceler." : ""}</p>`; },
  question: (s) => fond(s.fond, "flou") + `<div class="quiz">${s.bonnes.length > 1 ? `<div class="tete-quiz">${etiquette(s.etiquette)}<button type="button" class="bouton valider" hidden>Valider</button></div>` : etiquette(s.etiquette)}
      <p class="grande-question">${s.question}</p><div class="reponses">${melanger(s.reponses.map((r, i) => [r, i])).map(([r, i]) => `<button type="button" class="reponse" data-r="${i}" ${s.bonnes.length > 1 ? 'aria-pressed="false"' : ""}>${r}</button>`).join("")}</div></div>`,
  minuteur: (s) => fond(s.fond) + PERSOS[s.perso] + `<p class="soupir" aria-hidden="true">Pfff…</p><div class="chrono"><svg viewBox="0 0 360 280" aria-hidden="true"><path d="M150 0l32 52 60-38-14 60 72-12-46 48 106 32-104 18 44 60-76-20 2 62-48-44-40 62-18-66-66 34 16-56-70 6 48-48-48-52 68 4-14-58 58 34z"/></svg><strong role="timer">00:${String(s.secondes).padStart(2, "0")}</strong><i><em></em></i></div>
      <div class="choix" hidden><button class="bouton" data-vers="${s.gauche[1]}">← ${s.gauche[0]}</button><button class="bouton" data-vers="${s.droite[1]}">${s.droite[0]} →</button></div>` + bandeau(s),
  radio: (s) => fond("fond-cabinet.jpg", "flou") + `<div class="deux"><div class="doc">${s.texte}</div><img src="${img("radio-pied.jpg")}" alt="Radiographie d'un pied"></div>${suivant(s)}`,
  savaistu: (s) => fond("fond-docteur.jpg") + `<div class="doc bulle"><h2>${s.titre}</h2>${s.texte}<h2>${s.chute}</h2></div><div class="doc photos"><img src="${img("yeux.jpg")}" alt="Différentes couleurs d'yeux"><img src="${img("cheveux.jpg")}" alt="Différentes couleurs de cheveux"></div>${suivant(s)}`,
  arbre: (s) => fond(APPART) + `<form class="page-arbre" novalidate>${arbre(true)}
      <div class="rappels">${etiquette("À compléter")}<p>Complète les génotypes de l'arbre généalogique de la famille Midoriya.</p><p>On note les génotypes comme ceci : <strong>( // )</strong></p><ul><li><r>P</r><r>allèle dominant, portant la mutation</r></li><li><v>N</v><v>allèle récessif, ne portant pas la mutation</v></li></ul>
      <div class="retour-arbre" role="status" hidden></div><button class="bouton">Valider</button><button type="button" class="bouton ok" data-vers="${s.suivant}" hidden>Next →</button></div>${precedent(s)}</form>`,
  tableau: (s) => fond(APPART) + vivant("all-might.png", "perso p-tab", "All Might") + tableau(s.etape) + bandeau(s),
  exercice: (s) => fond(APPART) + `<div class="reserve"><p class="commandes-texte">${s.aide}</p><div class="cartes">${["PP", "PP", "PN", "PN", "NN", "NN"].map((g, i) => `<button type="button" class="carte" data-carte="${i}" data-g="${g}" aria-label="Carte ${g[0]}//${g[1]}" aria-pressed="false">${oeuf(g)}</button>`).join("")}</div><div class="commandes"><button type="button" class="bouton recommencer">↺ Recommencer</button><button type="button" class="bouton verifier">Vérifier</button></div></div>` + tableau("jeu") + bandeau(s),
  calcul: (s) => fond(APPART) + `<form class="reserve compte" novalidate><p>${s.consigne}</p><div class="fraction"><label><input name="n" inputmode="numeric" maxlength="2" autocomplete="off" aria-label="Nombre d'enfants sans super-pouvoir"></label><span>enfant(s) sur</span><label><input name="t" inputmode="numeric" maxlength="2" autocomplete="off" aria-label="Nombre total de cases"></label></div><button class="bouton verifier">Vérifier</button></form>` + tableau("calcul") + bandeau(s),
  resultats: (s) => { const b = bilanEleve();
    return fond("fond-ua.jpg", "flou") + `<div class="quiz resultats">${etiquette(s.titre)}<div class="colonnes"><table><tbody>${b.lignes.map((l) => `<tr class="${l.etat}"><th scope="row">${l.notion}</th><td>${l.texte}</td></tr>`).join("")}</tbody></table>
      <div class="synthese"><p class="score"><strong>${b.score}</strong> sur ${b.lignes.length}<br>du premier coup</p><h3>À revoir</h3>${b.revoir.length ? `<ul>${b.revoir.map((r) => `<li>${r}</li>`).join("")}</ul>` : "<p>Rien, bravo !</p>"}
      <label class="prenom">Prénom et classe<input id="prenom" maxlength="40" autocomplete="off"></label><button type="button" class="bouton imprimer">Imprimer mon bilan</button></div></div></div>${precedent(s)}${suivant(s)}`; },
  completer: (s) => fond("fond-ua.jpg", "flou") + `<div class="quiz completer">${etiquette(s.titre)}<p>${s.texte}</p><div class="liens">${s.liens.map((l) => `<button type="button" class="reponse lien" data-fiche="${l.avant && !partie.ok[l.avant] ? l.avant : l.vers}"><strong>${l.nom}</strong>${l.detail}<small>${l.fiche}</small></button>`).join("")}</div>${partie.fini ? ILE.encart(CLE) : ""}</div>${precedent(s)}${suivant(s)}`,
  bilan: (s) => fond("fond-ua.jpg", "flou") + `<div class="quiz bilan">${etiquette("Bilan de la journée")}${s.texte}</div>${suivant(s)}`,
};

/* ---------- mémory : les caractères réels sont dessinés, pas de photo de patient dans un jeu ---------- */
const trait = (d, couleur, e, bord = 6) => `<path d="${d}" fill="none" stroke="#120a10" stroke-width="${e + bord}" stroke-linecap="round" stroke-linejoin="round"/><path d="${d}" fill="none" stroke="${couleur}" stroke-width="${e}" stroke-linecap="round" stroke-linejoin="round"/>`;
const MAIN = "M56 78L42 34M68 74L62 20M81 74L82 14M94 76L102 22M104 84L120 42M56 100L26 78", oeil = (x, c) => `<path d="M${x - 32} 65Q${x} 28 ${x + 32} 65Q${x} 98 ${x - 32} 65Z" fill="#fff" stroke="#120a10" stroke-width="4"/><circle cx="${x}" cy="64" r="16" fill="${c}"/><circle cx="${x}" cy="64" r="7" fill="#120a10"/><circle cx="${x + 5}" cy="58" r="3.5" fill="#fff"/><path d="M${x - 30} 40Q${x} 18 ${x + 30} 40" fill="none" stroke="#120a10" stroke-width="5" stroke-linecap="round"/>`;
const DESSINS = {
  doigts: `${trait(MAIN, "#fdd5b5", 11)}<path d="M50 72Q80 60 110 78Q112 112 98 124H62Q48 108 50 72Z" fill="#fdd5b5" stroke="#120a10" stroke-width="3"/>${`<path d="${MAIN}" fill="none" stroke="#fdd5b5" stroke-width="11" stroke-linecap="round"/>`}`,
  poils: `<path d="M40 60q-10-4-9 8t11 11M120 60q10-4 9 8t-11 11" fill="#fdd5b5" stroke="#120a10" stroke-width="4"/><path d="M42 56Q42 24 80 24Q118 24 118 56Q120 122 80 122Q40 122 42 56Z" fill="#fdd5b5" stroke="#120a10" stroke-width="4"/>
    <path d="M44 74l9 3 2 8 9-1 6 5q10-4 20 0l6-5 9 1 2-8 9-3Q117 122 80 122Q43 122 44 74Z" fill="#7b4a2c"/><path d="M42 58Q34 14 80 10Q126 14 118 58Q114 40 100 36Q80 42 60 36Q46 40 42 58Z" fill="#7b4a2c" stroke="#120a10" stroke-width="4" stroke-linejoin="round"/>
    <path d="M52 44l3 9M62 40l2 9M73 41l1 8M87 41l-1 8M98 40l-2 9M108 44l-3 9M50 66l6 6M110 66l-6 6M60 76l3 6M100 76l-3 6M54 92l5 8M106 92l-5 8M66 106l3 8M94 106l-3 8M80 108v8" stroke="#4a2814" stroke-width="3.5" stroke-linecap="round"/>
    <path d="M56 57q8-6 16 0M88 57q8-6 16 0" fill="none" stroke="#4a2814" stroke-width="5" stroke-linecap="round"/><circle cx="65" cy="67" r="5"/><circle cx="95" cy="67" r="5"/><path d="M76 80q4 4 8 0" fill="none" stroke="#120a10" stroke-width="3.5" stroke-linecap="round"/><path d="M68 97q12 10 24 0Z" fill="#e58f86" stroke="#120a10" stroke-width="3" stroke-linejoin="round"/>`,
  ecorce: `${trait("M56 78L40 36M40 36L26 22M44 48L24 46M68 74L62 22M64 40L50 14M82 74L86 12M85 36L74 14M96 78L112 30M108 42L126 34M112 30L108 10M104 88L132 66M120 76L138 82", "#8a5a33", 9)}<path d="M50 72Q80 60 110 78Q112 112 98 124H62Q48 108 50 72Z" fill="#8a5a33" stroke="#120a10" stroke-width="3"/><path d="M62 82q8 14 2 32M78 78q8 18 2 40M94 84q4 14-2 30" fill="none" stroke="#5a3518" stroke-width="4" stroke-linecap="round"/>`,
  yeux: oeil(42, "#8b9097") + oeil(118, "#2fa3c4"),
  muscle: `<path d="M12 118V88Q34 44 70 56Q84 60 90 72L92 48Q82 42 84 28Q86 12 104 12Q126 12 126 32Q126 42 120 50Q134 84 126 104Q118 122 92 120Q52 116 12 118Z" fill="#fdd5b5" stroke="#120a10" stroke-width="5" stroke-linejoin="round"/><path d="M90 72Q88 86 76 90M36 74Q52 62 68 70M92 28h16M92 38h14M22 104Q56 98 84 106" fill="none" stroke="#c98d68" stroke-width="5" stroke-linecap="round"/>`,
  os: `<g transform="rotate(-24 80 66)">${trait("M40 66H120M30 56h.1M30 76h.1M130 56h.1M130 76h.1", "#dff1fb", 20)}<path d="M34 66H126" stroke="#dff1fb" stroke-width="20"/><path d="M84 52l-9 9 10 6-9 12" fill="none" stroke="#120a10" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/><path d="M82 40l3-12M96 42l9-9M66 94l-7 9M80 92l-1 12" stroke="#b3262e" stroke-width="5" stroke-linecap="round"/></g>`,
};
RENDU.memory = (s) => fond("fond-ua.jpg", "flou") + etiquette(s.titre) + `<div class="memory">${melanger(s.paires.flatMap((p, i) => [
    [i, "fictif", "Alter", p.nom, p.pouvoir, `<img src="${img(p.image)}" alt="">`], [i, "reel", "Réel", p.reel, p.caractere, `<svg viewBox="0 0 160 130">${DESSINS[p.dessin]}</svg>`]]))
    .map(([i, cote, genre, nom, detail, dessin]) => `<button type="button" class="memo ${cote}" data-p="${i}" data-nom="${genre} : ${nom}, ${detail}"><span class="tourne"><span class="dos">?</span><span class="face"><b class="genre">${genre}</b>${dessin}<strong>${nom}</strong><small>${detail}</small></span></span></button>`).join("")}</div>
  <div class="bandeau">${precedent(s)}<p>${lignes(s.texte)}</p>${suivant(s)}</div>`;

/* ---------- réactions ---------- */
function calme() { return document.documentElement.classList.contains("calme") || matchMedia("(prefers-reduced-motion:reduce)").matches; }
function joie() { // All Might saute de joie devant le panneau de gauche, puis disparaît
  if (calme()) return;
  const d = document.createElement("div"); d.className = "joie"; d.ariaHidden = "true";
  d.innerHTML = `<svg class="rayons" viewBox="0 0 360 280"><path d="M150 0l32 52 60-38-14 60 72-12-46 48 106 32-104 18 44 60-76-20 2 62-48-44-40 62-18-66-66 34 16-56-70 6 48-48-48-52 68 4-14-58 58 34z"/></svg><p>Plus ultra !</p>${vivant("all-might-bras.png", "sauteur", "")}`;
  d.onanimationend = (e) => { if (e.target === d) d.remove(); };
  scene.append(d);
}

/* le texte s'écrit au fil de la parole : la partie pas encore dite est masquée sans toucher au texte, donc les lecteurs d'écran lisent tout et rien ne se décale */
let finirTexte = null;
const lus = new Set(); // pages déjà lues : le texte s'affiche d'un coup
function parler(id) {
  const p = scene.querySelector(":scope > .bandeau p");
  if (!p || lus.has(id) || calme() || !CSS.highlights) return;
  lus.add(id);
  const noeuds = [], w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT); while (w.nextNode()) noeuds.push(w.currentNode);
  const lettres = noeuds.flatMap((n) => [...n.data].map((c, i) => [n, i, c])); // toutes les lettres sont du plan de base : un caractère = une position
  let t = 550; const quand = lettres.map(([, , c], i) => { const a = t; t += 24 + (/[.?!,]/.test(c) && !/[.?!]/.test(lettres[i + 1]?.[2] || "") ? 190 : 0); return a; });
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

/* ---------- comportements ---------- */
const ACTIONS = {
  titre() {
    const b = scene.querySelector(".neuve");
    if (b) b.onclick = () => { partie = vierge(); sauver(); aller("avertissement"); };
  },
  completer() {
    scene.querySelectorAll("[data-fiche]").forEach((b) => b.onclick = () => { partie.retour = true; sauver(); aller(b.dataset.fiche); });
  },
  memory(s) {
    const cartes = [...scene.querySelectorAll(".memo")], message = scene.querySelector(".bandeau p");
    let levees = [], coups = 0, attente;
    const nommer = () => cartes.forEach((c, i) => c.setAttribute("aria-label", `Carte ${i + 1}, ` + (c.matches(".levee,.trouvee") ? c.dataset.nom : "face cachée")));
    const cacher = () => { clearTimeout(attente); levees.forEach((c) => c.classList.remove("levee")); levees = []; nommer(); };
    cartes.forEach((c) => c.onclick = () => {
      if (c.matches(".trouvee") || levees.length < 2 && levees.includes(c)) return;
      if (levees.length === 2) cacher();
      c.classList.add("levee"); levees.push(c); nommer();
      if (levees.length < 2) return;
      coups++;
      if (levees[0].dataset.p !== levees[1].dataset.p) { attente = setTimeout(cacher, 1600); return; }
      levees.forEach((x) => x.classList.replace("levee", "trouvee")); levees = []; nommer();
      message.innerHTML = lignes(s.paires[c.dataset.p].mot);
      if (cartes.every((x) => x.matches(".trouvee"))) message.innerHTML += `<span class="gagne">Plus ultra ! ${s.paires.length} paires en ${coups} coups.</span>`;
    });
    nommer(); nettoyer = () => clearTimeout(attente);
  },
  resultats() { scene.querySelector(".imprimer").onclick = () => print(); },
  calcul(s) {
    const form = scene.querySelector("form"), cases = [...scene.querySelectorAll("button.case")], message = scene.querySelector(".bandeau p"), fleche = scene.querySelector(".suiv");
    let gagne = false;
    fleche.hidden = !partie.ok[s.id];
    cases.forEach((b) => b.onclick = () => { if (gagne) return; const c = b.getAttribute("aria-pressed") !== "true"; b.setAttribute("aria-pressed", c); b.classList.toggle("choisie", c); });
    form.onsubmit = (e) => {
      e.preventDefault(); if (gagne) return;
      const choix = cases.flatMap((b, i) => b.classList.contains("choisie") ? [i] : []), n = form.n.value.trim(), t = form.t.value.trim();
      if (!choix.length || !n || !t) { message.textContent = "Sélectionne une ou plusieurs cases et complète les deux nombres."; return; }
      gagne = String(choix) === String(s.cases) && +n === s.cases.length && +t === s.sur;
      noter(s.id, gagne);
      if (!gagne) { message.textContent = "Pas encore... Regarde bien les phénotypes."; return; }
      message.textContent = "Oui, c'est bien ça ! Clique sur la flèche pour l'expliquer à Midoriya.";
      cases.forEach((b, i) => { b.classList.remove("choisie"); b.classList.toggle("bon", s.cases.includes(i)); });
      [form.n, form.t].forEach((x) => { x.readOnly = true; x.className = "bon"; });
      form.querySelector(".verifier").hidden = true; fleche.hidden = false; joie();
    };
  },
  video(s) {
    scene.querySelector(".lancer").onclick = () => {
      scene.querySelector(".lecteur").innerHTML = `<iframe src="${s.url}" title="${s.titre}" allow="autoplay; fullscreen; encrypted-media" allowfullscreen></iframe>`;
    };
  },
  exploration(s) {
    if (s.consigneFin) { // la flèche n'apparaît qu'une fois tous les documents ouverts
      const fini = s.zones.every((z) => partie.vues.includes(z.vers || z.fenetre));
      scene.querySelector(".suiv").hidden = !fini;
      if (fini) scene.querySelector(".consigne").textContent = s.consigneFin;
    }
    scene.querySelectorAll(".zone").forEach((b) => b.onclick = () => {
      const z = s.zones[b.dataset.i];
      const cle = z.vers || z.fenetre; if (!partie.vues.includes(cle)) { partie.vues.push(cle); sauver(); }
      if (z.vers) aller(z.vers);
      else { b.classList.add("vue"); ouvrir(`<h2>Arbre généalogique de la famille Midoriya</h2>${arbre(false)}`, "large"); }
    });
  },
  question(s) {
    const repondre = (bon) => { noter(s.id, bon); aller(bon ? s.suivant : s.faux); };
    const boutons = [...scene.querySelectorAll(".reponse")], valider = scene.querySelector(".valider");
    if (!valider) { boutons.forEach((b) => b.onclick = () => repondre(s.bonnes.includes(+b.dataset.r))); return; }
    const choisis = () => boutons.filter((b) => b.getAttribute("aria-pressed") === "true").map((b) => +b.dataset.r).sort();
    boutons.forEach((b) => b.onclick = () => {
      b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") !== "true");
      valider.hidden = !choisis().length;
    });
    valider.onclick = () => repondre(String(choisis()) === String(s.bonnes));
  },
  minuteur(s) {
    const texte = scene.querySelector(".chrono strong"), barre = scene.querySelector(".chrono em"), fin = Date.now() + s.secondes * 1000;
    carillon.src = "sons/" + s.son; carillon.preload = "auto";
    const t = setInterval(() => {
      const reste = Math.max(0, fin - Date.now());
      texte.textContent = "00:" + String(Math.ceil(reste / 1000)).padStart(2, "0");
      barre.style.width = 100 - reste / s.secondes / 10 + "%";
      if (!reste) { clearInterval(t); partie.attente = false; sauver(); if (!muet) carillon.play().catch(() => {}); scene.querySelector(".choix").hidden = false; }
    }, 100);
    nettoyer = () => { clearInterval(t); carillon.pause(); };
  },
  arbre(s) {
    const form = scene.querySelector("form"), retour = form.querySelector(".retour-arbre"), ok = form.querySelector(".ok"), valider = form.querySelector(".bouton:not(.ok)");
    const propre = (v) => v.toUpperCase().replace(/[\s()]/g, "").replace(/[/|]+/g, "//");
    form.onsubmit = (e) => {
      e.preventDefault();
      let justes = 0;
      const champs = [...form.querySelectorAll("input")];
      champs.forEach((c) => { const bon = s.reponses[c.dataset.id].includes(propre(c.value)); c.className = bon ? "bon" : "mauvais"; c.setAttribute("aria-invalid", !bon); justes += bon; });
      const gagne = justes === champs.length;
      if (champs.every((c) => propre(c.value))) noter(s.id, gagne);
      retour.hidden = false;
      retour.innerHTML = `<img src="${img(gagne ? "izuku-content.gif" : "izuku-triste.gif")}" alt=""><strong>${gagne ? "WIN" : "TRY AGAIN"}</strong>`;
      ok.hidden = !gagne; valider.hidden = gagne;
      if (gagne) { champs.forEach((c) => c.readOnly = true); ok.focus(); form.querySelector(".enfant").classList.add("content"); }
    };
    if (partie.ok[s.id]) { // déjà réussi : l'arbre complété reste visible
      form.querySelectorAll("input").forEach((c) => { c.value = `( ${s.reponses[c.dataset.id][0]} )`; c.className = "bon"; c.readOnly = true; });
      ok.hidden = false; valider.hidden = true;
    }
  },
  exercice(s) {
    const cartes = [...scene.querySelectorAll(".carte")], cases = [...scene.querySelectorAll("button.case")], attendu = ["PP", "PN", "PN", "NN"];
    const message = scene.querySelector(".bandeau p"), fleche = scene.querySelector(".suiv"), verifier = scene.querySelector(".verifier");
    let pose = [null, null, null, null], prise = null, gagne = false; // pose[i] = carte placée dans la case i
    const afficher = () => {
      cartes.forEach((c) => { c.classList.toggle("posee", pose.includes(c)); c.setAttribute("aria-pressed", c === prise); });
      cases.forEach((b, i) => {
        const c = pose[i];
        b.className = "case" + (c ? " pleine" : "") + (prise ? " attend" : "") + (prise && c === prise ? " choisie" : "") + (gagne ? " bon" : "");
        b.innerHTML = c ? c.innerHTML : "";
        b.setAttribute("aria-label", `Case ${i + 1} : ${c ? c.dataset.g.split("").join("//") : "vide"}`);
      });
      fleche.hidden = !gagne && !partie.ok[s.id]; verifier.hidden = gagne;
    };
    const placer = (c, i) => { // si la carte vient d'une autre case, les deux cartes sont échangées
      const origine = pose.indexOf(c), delogee = pose[i];
      if (origine >= 0) pose[origine] = delogee === c ? null : delogee;
      pose[i] = c; prise = null; afficher();
    };
    const retirer = (c) => { pose = pose.map((x) => x === c ? null : x); prise = null; afficher(); };
    const recommencer = () => { pose = [null, null, null, null]; prise = null; gagne = false; message.innerHTML = lignes(s.texte); afficher(); };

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
        if (!e.buttons) { finir(); return; } // bouton relâché hors de la fenêtre : la carte reprend sa place
        const [x, y] = PIVOT.point(e), dx = x - depart[0], dy = y - depart[1];
        if (!fantome) {
          if (Math.hypot(dx, dy) < 8) return;
          const r = PIVOT.boite(el), o = PIVOT.boite(scene);
          fantome = document.createElement("div");
          fantome.className = "carte fantome"; fantome.innerHTML = carteDe().innerHTML;
          fantome.style.left = (r.left + r.width / 2 - o.left) / echelle - 88 + "px"; fantome.style.top = (r.top + r.height / 2 - o.top) / echelle - 47 + "px";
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
        else if (prise) retirer(prise);           // deuxième clic sur la même carte : retour à gauche
        else if (pose[i]) { prise = pose[i]; afficher(); }
      });
    });
    scene.querySelector(".recommencer").onclick = recommencer;
    verifier.onclick = () => {
      prise = null; afficher();
      const bons = pose.map((c, i) => c?.dataset.g === attendu[i]);
      if (!pose.includes(null)) noter(s.id, bons.every(Boolean));
      if (bons.every(Boolean)) { gagne = true; message.textContent = "Bravo, le tableau est juste ! Clique sur la flèche pour continuer."; afficher(); joie(); return; }
      cases.forEach((b, i) => b.classList.add(bons[i] ? "bon" : pose[i] ? "mauvais" : "case"));
      message.textContent = pose.includes(null) ? "Il reste des cases vides : place une carte dans chacune des 4 cases." : "Pas encore... Les cases en rouge sont à revoir : déplace leurs cartes.";
    };
    afficher();
  },
};

/* ---------- bonus « Copie conforme » : tout est dans bonus.js ---------- */
RENDU.copie = () => `<div class="copie"></div>`;
ACTIONS.copie = (s) => {
  const jeu = COPIE.ouvrir(scene.querySelector(".copie"), JSON.parse(typo(JSON.stringify(s))), { immobile: calme, muet: () => muet }), credits = document.getElementById("btn-credits");
  credits.addEventListener("click", jeu.pause); nettoyer = () => { credits.removeEventListener("click", jeu.pause); jeu.arreter(); };
};
const JEUX = ["memory", "copie"]; // facultatifs, ouverts une fois l'activité finie ou avec le code de l'île

/* ---------- navigation ---------- */
let scenePrecedente = null;
function afficherScene() {
  const id = decodeURIComponent(location.hash.slice(1)), s = SCENES[id] || SCENES[DEPART];
  if (QUIZ.includes(id) && partie.attente) { location.replace("#echec"); return; } // pas de retour au test avant la fin du minuteur
  if (JEUX.includes(id) && !partie.fini && !ILE.contient(CLE)) { location.replace(partie.page ? "#completer" : "#accueil"); return; }
  if (id === "fin" && !partie.fini && JEUX.includes(scenePrecedente?.id) && partie.page !== "fin") { location.replace("#" + (partie.page || "accueil")); return; } // entré par le code : il retrouve sa place, sans passer par « Winner »
  if (QUIZ.indexOf(id) > partie.suite) { location.replace("#q1"); return; } // le test se fait d'une traite, depuis le début
  if (nettoyer) { nettoyer(); nettoyer = null; }
  if (["completer", "accueil"].includes(s.id)) { partie.retour = false; sauver(); }
  if (s.id === "completer" && !partie.fini && Object.values(SCENES).every((x) => !x.notion || partie.ok[x.id])) { partie.fini = true; ILE.ajouter(CLE); sauver(); }
  document.getElementById("btn-accueil").hidden = s.id === "accueil"; ILE.bouton(JEUX.includes(s.id));
  document.getElementById("btn-liste").hidden = s.id === "completer" || !(partie.fini || partie.retour);
  if (fenetre.open) fenetre.close();
  finirTexte?.();
  // l'ancienne page reste un instant par-dessus et s'efface en fondu
  const ancienne = document.createElement("div"), avant = scenePrecedente;
  ancienne.className = "ancienne"; ancienne.inert = true;
  scene.querySelectorAll(".ancienne, iframe").forEach((x) => x.remove());
  const souffle = () => scene.getAnimations({ subtree: true }).filter((a) => a.animationName === "respire" && a.effect.target.matches(".perso"));
  const temps = souffle()[0]?.currentTime; // le personnage continue son mouvement d'une page à l'autre
  scene.querySelectorAll(".perso").forEach((p) => { p.style.transform = getComputedStyle(p).transform; });
  ancienne.append(...scene.childNodes);
  scenePrecedente = s;
  if (SCENES[id] && !["accueil", "avertissement", "bonus", ...JEUX].includes(id)) { partie.page = partie.fini || partie.retour ? "completer" : id; sauver(); }
  scene.className = "type-" + s.type + (avant && s.perso && avant.perso === s.perso ? " meme-perso" : "") + (avant?.type === "tableau" && s.type === "tableau" ? " meme-tableau" : "");
  scene.innerHTML = RENDU[s.type](s);
  ACTIONS[s.type]?.(s);
  if (["dialogue", "minuteur", "tableau"].includes(s.type)) parler(s.id);
  if (temps != null && /meme-/.test(scene.className)) souffle().forEach((a) => { a.currentTime = temps; });
  if (avant) { scene.append(ancienne); setTimeout(() => ancienne.remove(), 900); }
  scene.focus({ preventScroll: true });
  [s.suivant, s.faux].forEach((v) => { const f = SCENES[v]?.fond; if (f) new Image().src = img(f); });
}
function aller(id) { location.hash = id; }
function ouvrir(html, cls = "") { document.getElementById("fenetre-contenu").innerHTML = html; fenetre.className = cls; fenetre.showModal();
  const grand = fenetre.querySelector(".arbre"); // l'arbre entier doit tenir dans l'écran
  const [l, h] = PIVOT.taille();
  if (grand) grand.style.zoom = Math.min(1, (h * .9 - 72 - fenetre.querySelector("h2").offsetHeight) / 666, (l * .96 - 72) / 800);
}

document.addEventListener("click", (e) => { finirTexte?.(); const b = e.target.closest("[data-vers]"); if (b) aller(b.dataset.vers); });
document.addEventListener("keydown", (e) => {
  if (fenetre.open || e.repeat || e.altKey || e.ctrlKey || e.metaKey || e.target.matches("input")) return;
  const b = e.key === "ArrowRight" ? scene.querySelector(".suiv:not([hidden])") : e.key === "ArrowLeft" ? scene.querySelector(".prec") : null;
  if (b) b.click();
});
fenetre.addEventListener("click", (e) => { const r = fenetre.getBoundingClientRect(), dehors = e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
  if (e.target.closest(".fermer") || e.target === fenetre && dehors) fenetre.close(); });
document.getElementById("btn-credits").onclick = () => ouvrir(`<h2>Sources et crédits</h2>${DROITS}${AVERTISSEMENT}<ul class="credits">${CREDITS.map((c) => `<li><strong>${c.quoi}</strong><br>${c.source || "Auteur non identifié. Si c'est vous, signalez-le : l'image sera créditée ou retirée."}</li>`).join("")}</ul>
  <p>Polices : Bangers et Roboto (licence libre SIL Open Font). Ta progression reste dans ce navigateur : rien n'est envoyé. Vous êtes ayant droit et souhaitez le retrait d'une image ? Signalez-le sur la page GitHub du projet : elle sera retirée.</p>`);
document.getElementById("btn-accueil").onclick = () => aller("accueil");
document.getElementById("btn-liste").onclick = () => aller("completer");
document.getElementById("btn-son").onclick = (e) => { muet = !muet; if (muet) carillon.pause(); e.target.textContent = "Son : " + (muet ? "coupé" : "activé"); };
const btnAnim = document.getElementById("btn-anim");
const reglerAnim = (non) => { document.documentElement.classList.toggle("calme", non); btnAnim.textContent = "Animations : " + (non ? "coupées" : "activées"); };
btnAnim.onclick = () => { const non = !document.documentElement.classList.contains("calme"); reglerAnim(non);
  scene.querySelectorAll("img").forEach((i) => { const g = i.src.match(/(classe|aizawa-sourire|izuku-triste|izuku-content)\.(gif|jpg)$/); if (g) i.src = img(g[1] + ".gif"); });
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
