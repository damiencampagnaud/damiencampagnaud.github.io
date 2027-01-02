/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/apocalypse/ */
"use strict";
const scene = document.getElementById("scene");
const cadre = document.getElementById("cadre");
const fenetre = document.getElementById("fenetre");
const DEPART = "accueil";
const img = (f) => "images/" + f;

/* ---------- partie en cours, gardée uniquement dans le navigateur de l'élève ---------- */
const CLE = "apocalypse";
scene.dataset.lot = "RGFtaWVuIENhbXBhZ25hdWQsIGFwb2NhbHlwc2UsIDIwMjY=";
/* Chaque test se fait d'une traite. « suite » : questions réussies d'affilée dans chaque test.
   attente : erreur au premier test, les 10 secondes doivent s'écouler ; mort : erreur au deuxième test, il faut réussir la résurrection ;
   ressuscite : l'élève a déjà eu sa seconde chance ; une nouvelle erreur (mort = "fin") ou une résurrection ratée ramène juste avant la sortie du laboratoire ;
   virus : l'élève a trouvé que l'agent inconnu est un virus, l'hologramme ne grésille plus ;
   coffre : le coffre de la voiture est ouvert, il le reste ; notes : l'élève relit un document pour trouver le code, il reviendra au coffre ;
   soin : la morsure est soignée, on ne le refait pas après une mort ;
   retour : l'élève est revenu compléter sa fiche ; fini : tout est réussi, le sommaire reste accessible partout. */
const TESTS = { un: ["q1", "q2", "q3", "q4"], deux: ["c1", "c2", "i1", "i2", "i3", "i4", "i5", "i6", "m1", "m2", "m3", "m4", "m5"], vie: ["r1", "r2", "r3"] };
const MORT = ["mort1", "mort2", "ressusciter", ...TESTS.vie], AVANT_SORTIE = "bien-joue";
const LIBRES = ["accueil", "avertissement"]; // pages toujours permises
const CARREFOURS = ["s0", "recherche", "danger", "compris", "bien-joue", "certitude", "bravo"]; // d'où l'on revient au sommaire quand on complète sa fiche
const vierge = () => ({ page: "", vues: [], suite: { un: 0, deux: 0, vie: 0 }, attente: false, mort: false, ressuscite: false, retour: false, notes: false, coffre: false, soin: false, virus: false, fini: false });
/* ancienne page gardée par le navigateur, sans ile.js : l'activité marche quand même */
window.ILE ||= { contient: () => false, ajouter() {}, encart: () => "", bouton() {} };
let partie = vierge();
try { partie = { ...partie, ...JSON.parse(localStorage.getItem(CLE)) }; } catch { /* stockage indisponible */ }
if (partie.fini) ILE.ajouter(CLE); // activité finie avant la création de l'île des mini-jeux
const sauver = () => { try { localStorage.setItem(CLE, JSON.stringify(partie)); } catch { /* idem */ } };
const testDe = (id) => Object.keys(TESTS).find((t) => TESTS[t].includes(id));
function reprendreAvantSortie() { partie.suite.deux = partie.suite.vie = 0; partie.mort = partie.ressuscite = false; partie.page = AVANT_SORTIE; }
function noter(id, bon) {
  const t = testDe(id);
  if (bon) {
    partie.suite[t] = Math.max(partie.suite[t], TESTS[t].indexOf(id) + 1);
    if (t === "vie" && partie.suite.vie === TESTS.vie.length) { partie.mort = false; partie.ressuscite = true; partie.suite.deux = partie.suite.vie = 0; }
  } else if (t === "un") { partie.suite.un = 0; partie.attente = true; }
  else if (t === "deux") { partie.suite.deux = partie.suite.vie = 0; partie.mort = partie.ressuscite ? "fin" : true; }
  else reprendreAvantSortie(); // résurrection ratée
  sauver();
}
/* ce qu'il reste à réussir avant d'avoir fini : première question du test incomplet ; vide si tout est réussi */
const manque = () => { const t = ["un", "deux"].find((t) => partie.suite[t] < TESTS[t].length); return !t ? "" : partie.page ? TESTS[t][0] : DEPART; };
/* page à afficher à la place de celle demandée, si l'élève essaie de contourner une étape */
function detour(id) {
  if (LIBRES.includes(id)) return "";
  if (id === "course") return partie.fini || ILE.contient(CLE) ? "" : manque() || "bravo"; // avant les pénalités : un jeu ouvert le reste, même pendant une mort
  if (partie.attente) return id === "boucle" ? "" : "boucle";
  if (partie.mort && !(partie.mort === "fin" ? MORT.slice(0, 2) : MORT).includes(id)) return "mort1";
  if (!partie.mort && MORT.includes(id)) return "accueil";
  if (id === "coffre" && partie.coffre) return "coffre-ouvert";
  if (id === "coffre-ouvert" && !partie.coffre) return "coffre";
  if (id === "soin" && partie.soin) return "soigne";
  if (["bravo", "completer"].includes(id) && !partie.fini) return manque(); // la fin se mérite : les deux tests réussis
  const t = testDe(id);
  return t && TESTS[t].indexOf(id) > partie.suite[t] ? TESTS[t][0] : "";
}

/* typographie française : ne pas couper « micro-organismes », ni isoler « ? ! : » en début de ligne */
const typo = (t) => t.replace(/(\p{L})-(?=\p{L})/gu, "$1-\u2060").replace(/ ([?!:;»…])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/(\d) (?=(?:µm|millions|espèces|secondes))/g, "$1\u00a0");
const SANS_TYPO = ["type", "fond", "image", "schema", "vignette", "photo", "vers", "suivant", "precedent", "faux", "forme", "fichier", "affiche", "video", "son", "de", "retour", "teinte"];
(function soigner(o) {
  for (const k in o) {
    if (SANS_TYPO.includes(k)) continue;
    if (typeof o[k] === "string") { if (/[ '’-]/.test(o[k]) && !/\.(webp|jpg|png|mp4)$/.test(o[k])) o[k] = typo(o[k]); } else if (o[k] && typeof o[k] === "object") soigner(o[k]);
  }
})(SCENES);
for (const [id, s] of Object.entries(SCENES)) s.id = id;
/* « Pages » des boutons : [texte, page]. La page ne doit pas être touchée par la typographie. */
const versPage = (v) => v.replace(/\u2060/g, "");

/* ---------- petits composants ---------- */
const FLECHE = `<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="28"/><path d="M19 32h25M34 21l11 11-11 11"/></svg>`;
const retourListe = (v) => !CARREFOURS.includes(v) ? v : partie.retour ? "completer" : partie.notes ? "coffre" : v;
const suivant = (s) => s.suivant ? `<button type="button" class="fleche suiv" data-vers="${retourListe(s.suivant)}" aria-label="Page suivante">${FLECHE}</button>` : "";
const precedent = (s) => s.precedent ? `<button type="button" class="fleche prec" data-vers="${retourListe(s.precedent)}" aria-label="Page précédente">${FLECHE}</button>` : "";
const fond = (s, cls = "") => `<img class="fond ${s.zoom ? "zoom" : ""} ${cls}" src="${img(s.fond || LABO)}" alt="">` + (s.teinte ? `<div class="teinte ${s.teinte}"></div>` : "");
const melanger = (t) => { t = [...t]; for (let i = t.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [t[i], t[j]] = [t[j], t[i]]; } return t; };
const boutons = (liste) => liste?.length ? `<div class="choix">${liste.map(([t, v]) => `<button type="button" class="bouton" data-vers="${versPage(v)}">${t}</button>`).join("")}</div>` : "";
const bandeau = (s, cls = "") => `<div class="bandeau panneau ${cls} ${s.grand ? "grand" : ""}">${precedent(s)}<div class="dit"><p>${s.texte}</p>${boutons(s.choix)}</div>${suivant(s)}</div>`;
const scientifique = (s) => s.perso ? `<img class="perso ${s.zoom ? "decale" : ""}" src="${img("scientifique.webp")}" alt="Scientifique en combinaison de protection">` : "";
const masqueVideo = `<video class="boucle-video" src="video/masque.mp4" poster="${img("masque.webp")}" loop muted playsinline aria-label="Deux personnes de profil qui soufflent. Sans masque, l'air part loin devant la personne. Avec un masque, il reste près de son visage."></video>`;

/* rectangle qui entoure un contour « x,y x,y … » */
function contour(points) {
  const p = points.split(" ").map((q) => q.split(",").map(Number)), xs = p.map((q) => q[0]), ys = p.map((q) => q[1]);
  const x = Math.min(...xs), y = Math.min(...ys);
  return { x, y, l: Math.max(...xs) - x, h: Math.max(...ys) - y };
}
const zone = (z) => { const c = contour(z.forme), id = "z" + c.x + "-" + c.y;
  return `<button type="button" class="zone ${partie.vues.includes(z.vers) ? "vue" : ""} ${c.x < 200 ? "bord-g" : c.x + c.l > 1180 ? "bord-d" : ""} ${c.l < 60 ? "petite" : ""}" data-zone="${z.vers}" style="left:${c.x}px;top:${c.y}px;width:${c.l}px;height:${c.h}px" aria-label="${z.nom}">
    <svg viewBox="${c.x} ${c.y} ${c.l} ${c.h}" aria-hidden="true">${z.vignette ? `<clipPath id="${id}"><polygon points="${z.forme}"/></clipPath><image href="${img(z.vignette)}" x="${c.x}" y="${c.y}" width="${c.l}" height="${c.h}" preserveAspectRatio="xMidYMid slice" clip-path="url(#${id})" opacity=".8"/>` : ""}<polygon class="trace" points="${z.forme}"/></svg><span class="nom">${z.nom}</span></button>`; };

/* textes à trous : « … [mot] … » */
const mots = (t) => [...t.matchAll(/\[([^\]]+)\]/g)].map((m) => m[1]);
const complet = (t) => t.replace(/\[([^\]]+)\]/g, "<r>$1</r>");

/* ---------- types de pages ---------- */
const RENDU = {
  titre: (s) => `<img class="fond" src="${img(VILLE)}" alt="Une autoroute vide devant une ville abandonnée">
    <div class="titre-jeu panneau"><h1>${s.titre}</h1></div>
    <div class="signature panneau"><p>${s.auteur}<br>${s.college}</p></div>
    <div class="depart">${partie.page ? `<p>${partie.fini ? "Tu as déjà tout terminé !" : "Une partie est déjà commencée"}</p><button type="button" class="bouton fort" data-vers="${partie.page}">Reprendre</button><button type="button" class="bouton neuve">Nouvelle partie</button>`
      : `<button type="button" class="bouton fort start" data-vers="${s.suivant}">Start</button>`}</div>`,
  avertissement: (s) => `<img class="fond flou" src="${img(VILLE)}" alt=""><div class="page panneau avert"><h1>Avant de commencer</h1>${AVERTISSEMENT}<button type="button" class="bouton fort" data-vers="${s.suivant}">J'ai compris, c'est parti !</button></div>`,
  video: (s) => `<img class="fond flou" src="${img(VILLE)}" alt=""><div class="page panneau lecteur"><video controls preload="metadata" playsinline poster="${img(s.affiche)}" src="video/${s.fichier}" aria-label="${s.titre}"></video></div>${precedent(s)}${suivant(s)}`,
  mission: (s) => `<img class="fond flou" src="${img(VILLE)}" alt=""><div class="page panneau mission"><h1>${s.titre}</h1>${s.texte}</div>${precedent(s)}${suivant(s)}`,
  dialogue: (s) => fond(s) + scientifique(s) + (s.photo ? `<img class="photo" src="${img(s.photo)}" alt="${s.alt}">` : "") + bandeau(s),
  lieu: (s) => fond(s) + (s.zones.some((z) => z.forme === HOLO_CENTRE) ? `<div class="halo"></div>` : "") + s.zones.map(zone).join("") + bandeau(s, s.bas ? "" : "haut"),
  coffre: (s) => fond(s) + bandeau({ texte: s.texte }, "haut") + `<div class="digicode panneau"><h2>${s.titre}</h2><ol>${s.indices.map((t) => `<li><span>${t}</span></li>`).join("")}</ol>
    <div class="roues" role="group" aria-label="Code à ${s.code.length} chiffres">${[...s.code].map((c, i) => `<div class="roue"><button type="button" tabindex="-1" aria-hidden="true" data-pas="1">▲</button><b role="spinbutton" tabindex="0" aria-label="Chiffre ${i + 1}" aria-valuemin="0" aria-valuemax="9"></b><button type="button" tabindex="-1" aria-hidden="true" data-pas="-1">▼</button></div>`).join("")}</div>
    <p class="message" role="status">${s.aide}</p><div class="relire" hidden>${s.relire.map(([t, v]) => `<button type="button" class="bouton" data-notes="${v}">${t}</button>`).join("")}</div><button type="button" class="bouton fort verifier">Ouvrir le coffre</button></div>`,
  surprise: (s) => fond(s) + `<div class="surgit" hidden><img src="${img(s.image)}" alt="${s.alt}"></div>${suivant(s)}`,
  minuteur: (s) => fond(s) + scientifique(s) + `<div class="chrono panneau"><strong role="timer">00:${String(s.secondes).padStart(2, "0")}</strong><i><em></em></i></div>` + bandeau(s),
  question: (s) => {
    const rep = (s.fixe ? s.reponses.map((r, i) => [r, i]) : melanger(s.reponses.map((r, i) => [r, i]))).map(([r, i]) => `<button type="button" class="reponse" data-r="${i}">${r}</button>`).join("");
    const reponses = `<div class="reponses n${s.reponses.length} ${s.reponses.every((r) => r.length < 18) ? "courtes" : ""}">${rep}</div>`;
    if (s.perso) return fond(s) + scientifique(s) + `<div class="bandeau panneau quiz"><div class="dit"><p>${s.question}</p>${reponses}</div></div>`;
    return fond(s, "flou") + `<div class="page panneau question ${s.image || s.video ? "avec-image" : ""}">${s.titre ? `<h1>${s.titre}</h1>` : ""}${s.image || s.video ? `<h2>${s.question}</h2>${s.video ? masqueVideo : `<img src="${img(s.image)}" alt="${s.alt}">`}` : `<p class="enonce">${s.question}</p>`}${reponses}</div>`; },
  "choix-image": (s) => fond(s, "flou") + `<div class="page panneau choix-image"><h1>${s.titre}</h1><div class="images">${melanger(s.images.map((r, i) => [r, i])).map(([[f, alt], i]) => `<button type="button" class="reponse" data-r="${i}"><img src="${img(f)}" alt="${alt}"></button>`).join("")}</div></div>`,
  synthese: (s) => fond(s, "flou") + `<div class="page panneau synthese"><div class="images">${s.images.map(([f, alt, t]) => `<figure><img src="${img(f)}" alt="${alt}"><figcaption>${t}</figcaption></figure>`).join("")}</div><p>${s.texte}</p></div>${suivant(s)}`,
  masque: (s) => fond(s, "flou") + `<div class="page panneau masque">${masqueVideo}<p>${s.texte}</p></div>${suivant(s)}`,
  document: (s) => fond(s, "flou") + `<div class="page panneau document"><h1>${s.titre}</h1><div class="colonnes ${s.film ? "avec-film" : ""}"><div class="${s.gauche ? "" : "illustre"}">${s.gauche || `<img src="${img(s.image)}" alt="${s.alt}"><div class="legende">${s.legende}</div>`}</div><div>${s.film ? filmInfection(s.film) : ""}${s.texte}</div></div>
    <button type="button" class="fermer-doc" data-vers="${retourListe(s.suivant)}" aria-label="Fermer le document">×</button></div>`,
  annonce: (s) => fond(s, "flou") + `<div class="page panneau annonce"><h1>${s.titre}</h1><p>${s.texte}</p>${boutons(partie.mort === "fin" && s.boutonsFin || s.boutons)}${s.id === "bravo" ? ILE.encart(CLE) : ""}</div>`,
  tableau: (s) => { const t = SCENES.tableau, cartes = s.fini ? [] : melanger(t.lignes.flatMap((l) => l.slice(1)));
    const carte = (c) => `<button type="button" class="carte" aria-pressed="false">${c}</button>`;
    return fond(s, "flou") + (s.fini ? "" : `<div class="reserve g">${cartes.slice(0, 6).map(carte).join("")}</div><div class="reserve d">${cartes.slice(6).map(carte).join("")}</div>`) +
      `<div class="tableau ${s.fini ? "fini" : ""}"><div class="coin"></div>${t.colonnes.map((c, i) => `<div class="tete ${t.images[i] ? "" : "inconnu"}">${t.images[i] ? `<img src="${img(t.images[i])}" alt="">` : `<i aria-hidden="true"></i>`}<span>${c}</span></div>`).join("")}${t.lignes.map((l, i) => `<div class="ligne">${l[0]}</div>` + l.slice(1).map((c, j) => s.fini ? `<div class="case">${c}</div>` : `<button type="button" class="case" data-attendu="${c}" data-nom="${t.colonnes[j].replace("<br>", " ")}, ${l[0]}"></button>`).join("")).join("")}</div>` +
      (s.fini ? `<div class="commandes"><button type="button" class="bouton fort" data-vers="${retourListe(s.suivant)}">${s.bouton}</button></div>`
        : `<p class="message" role="status">${s.aide}</p><div class="commandes"><button type="button" class="bouton" data-vers="${s.retour}">↩ Retour</button><button type="button" class="bouton recommencer">Tout enlever</button><button type="button" class="bouton fort verifier">Vérification</button><button type="button" class="bouton fort ok" data-vers="${s.suivant}" hidden>Identification</button></div>`); },
  enquete: (s) => { const t = SCENES.tableau, corr = SCENES.comparer.correspond, n = corr.length; // le tableau rempli, à comparer avec la colonne de l'agent ; « cases » ajoute les champignons
    const tete = (nom, image, score) => `<div class="tete ${image ? "" : "inconnu"}">${image ? `<img src="${img(image)}" alt="">` : `<i aria-hidden="true"></i>`}<span>${nom}</span>${score == null ? "" : `<b class="score" ${s.cases ? "" : "hidden"}>${score} sur ${n}</b>`}</div>`;
    const choix = (c, nom, v) => `<button type="button" class="case" aria-pressed="false" data-juste="${v}" aria-label="${(nom + " : " + c).replace(/<br>/g, " ")}">${c}</button>`;
    return fond(s, "flou") + `<div class="tableau enquete ${s.cases ? "large" : ""}"><div class="coin"></div>${[0, 1].map((j) => tete(t.colonnes[j], t.images[j], corr.filter((l) => l[j]).length)).join("")}${s.cases ? tete(s.colonne, s.image) : ""}${tete(t.colonnes[2])}${t.lignes.map((l, i) => `<div class="ligne">${l[0]}</div>`
      + [0, 1].map((j) => s.cases ? `<div class="case ${corr[i][j] ? "bon" : "ecarte"}">${l[j + 1]}</div>` : choix(l[j + 1], t.colonnes[j] + ", " + l[0], corr[i][j])).join("") + (s.cases ? choix(s.cases[i], "Champignon, " + l[0], 1) : "") + `<div class="case agent">${l[3]}</div>`).join("")}</div>
      <p class="message" role="status">${s.aide}</p><div class="commandes"><button type="button" class="bouton fort verifier">Vérifier</button>${s.question ? `<form class="ecrire" novalidate hidden><label>${s.question} <input maxlength="20" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="..."></label><button class="bouton fort">Valider</button></form>` : `<button type="button" class="bouton fort ok" data-vers="${s.suivant}" hidden>${s.bouton}</button>`}</div>`; },
  trous: (s) => fond(s, "flou") + `<div class="page panneau trous ${s.petit ? "petit" : ""}"><h1>${s.titre}</h1><div class="texte">${s.texte.replace(/\[([^\]]+)\]/g, (m, t) => `<button type="button" class="case" data-attendu="${t}" data-nom="Trou" style="min-width:${Math.max(6, t.length + 2) * .6}em"></button>`)}</div>
    <div class="reserve">${melanger(mots(s.texte)).map((c) => `<button type="button" class="carte" aria-pressed="false">${c}</button>`).join("")}</div>
    <p class="message" role="status">Remplis les blancs avec les bonnes réponses.</p><button type="button" class="bouton fort verifier">Vérifier</button></div>${precedent(s)}${suivant(s)}`,
  soin(s) { // avec « de » : le soin déjà terminé, à relire
    const vu = s.de && SCENES[s.de], t = vu || s;
    const objet = ([f, nom, detail]) => `<img src="${img(f)}" alt="" draggable="false"><b>${nom}</b> <small>${detail}</small>`;
    const utile = (o) => t.questions.some((q) => q.objet === o[1]);
    const cases = (g) => vu ? t.objets.filter((o) => o[3] === g.cle).map((o) => `<div class="case pleine ${utile(o) ? "bon" : ""}">${objet(o)}</div>`).join("")
      : `<button type="button" class="case" data-attendu="${g.cle}" data-nom="${g.nom}"></button>`.repeat(g.places);
    return fond(t, "flou") + `<div class="page panneau trousse ${vu ? "choix traitee" : ""}"><h1>${vu ? t.fini.titre : t.titre}</h1>`
      + (vu ? "" : `<div class="reserve">${melanger(t.objets).map((o) => `<button type="button" class="carte" data-vaut="${o[3]}" aria-pressed="false">${objet(o)}</button>`).join("")}</div>`)
      + `<div class="groupes">${t.groupes.map((g) => `<section class="${g.cle} ${vu && t.objets.some((o) => o[3] === g.cle && utile(o)) ? "remede" : ""}"><h2>${g.nom}</h2><p>${g.texte}</p><div class="places">${cases(g)}</div></section>`).join("")}</div>
      <p class="message" role="status">${vu ? t.fini.texte : t.aide}</p>${vu ? "" : `<button type="button" class="bouton fort verifier">Vérifier</button>`}</div>${suivant(s)}`;
  },
  recap: (s) => fond(s, "flou") + `<div class="page panneau trous recap ${s.petit ? "petit" : ""}"><h1>${s.titre || SCENES[s.de[0]].titre}</h1><div class="texte">${s.de.map((d) => complet(SCENES[d].texte)).join("")}</div></div>${precedent(s)}${suivant(s)}`,
  memory: (s) => fond(s, "flou") + `<div class="page panneau page-memory"><h1>${s.titre}</h1><p class="message" role="status">${s.texte}</p><div class="memory p${s.paires}">${melanger(PAIRES.slice(0, s.paires).flatMap(([f, alt, mot], i) => [[i, alt, `<img src="${img(f)}" alt="">`, ""], [i, mot.replace(/<[^>]+>/g, ""), `<strong>${mot}</strong>`, "mot"]]))
    .map(([i, nom, contenu, genre]) => `<button type="button" class="memo" data-p="${i}" data-nom="${nom}"><span class="tourne"><span class="dos"><img src="${img("logo-site.svg")}" alt=""></span><span class="face ${genre}">${contenu}</span></span></button>`).join("")}</div></div>${precedent(s)}${suivant(s)}`,
  course: (s) => `<canvas class="ecran-course" role="img" aria-label="${s.description}"></canvas>
    <p class="score-course" aria-live="off" hidden>Score <b>0</b> <small>Record <i>0</i></small></p>
    <div class="page panneau menu-course"><div class="jouer"><h1>${s.titre}</h1><p class="message" role="status">${s.texte}</p>
      <ul class="fioles">${s.fioles.map(([, nom]) => `<li>${nom}</li>`).join("")}</ul>
      <button type="button" class="bouton fort lancer">${s.bouton}</button><p class="aide-course">${s.aide}</p></div>
      <div class="records"><h2>${s.records}</h2><ol></ol><p class="pseudo"></p><button type="button" class="changer">${s.changer}</button></div></div>${precedent(s)}`,
  completer: (s) => fond(s, "flou") + `<div class="page panneau completer"><h1>${s.titre}</h1><p>${s.texte}</p><div class="liens">${s.liens.map((l) => `<button type="button" class="reponse lien" data-fiche="${l.vers}"><strong>${l.nom}</strong>${l.detail}<small>${l.fiche}</small></button>`).join("")}</div>${ILE.encart(CLE)}</div>${precedent(s)}`,
};

/* ---------- sons et réglages ---------- */
let muet = false;
const son = new Audio();
/* Safari n'autorise le son qu'après un clic : le premier clic « ouvre » le lecteur, sans rien faire entendre, pour que le cri puisse partir plus tard */
addEventListener("click", () => { son.src = "sons/minuteur.mp3"; son.muted = true; son.play().catch(() => {}).then(() => { son.pause(); son.muted = false; }); }, { once: true, capture: true });
const jouer = (f) => { if (muet) return; son.src = "sons/" + f; son.play().catch(() => {}); };
let nettoyer = null; // arrête minuteurs et écouteurs quand on quitte la page
/* tant que le virus n'est pas identifié, l'hologramme se dérègle : tremblements, puis parfois une extinction. Un calque posé sur le film montre l'image éteinte ou des bandes décalées ; jamais plus de trois éclats par seconde. */
const HOLOS = [[343.5, 113.5, 98], [28.5, 193.5, 27], [658.5, 193.5, 27]]; // centre et rayon, dans le calque
const toile = document.createElement("canvas"), eteint = new Image(), copie = document.createElement("canvas"); toile.width = 1032; toile.height = 338; copie.width = 860; copie.height = 282;
let deregle = false;
function brouiller(force, lumiere) {
  const c = toile.getContext("2d"), v = film, k = v.videoWidth / 1280; c.setTransform(1.5, 0, 0, 1.5, 0, 0); c.clearRect(0, 0, 688, 225.4);
  // une seule copie du film par image, jamais une par bande : chaque copie pèse un film entier, et l'iPhone fermait la page (31 décembre 2026)
  if (force) copie.getContext("2d").drawImage(v, 296 * k, 205.3 * k, 688 * k, 225.4 * k, 0, 0, 860, 282);
  for (const [x, y, r] of HOLOS) {
    c.save(); c.beginPath(); c.arc(x, y, r, 0, 7); c.clip();
    for (let h = y - r; force && h < y + r;) { const e = r * (.04 + Math.random() * .16), d = Math.random() < .55 ? (Math.random() - .5) * force * r * .5 : 0; if (d) c.drawImage(copie, (x - r) * 1.25, h * 1.25, 2 * r * 1.25, e * 1.25, x - r + d, h, 2 * r, e); h += e; }
    c.globalAlpha = 1 - lumiere; c.drawImage(eteint, 0, 0, 688, 225.4);
    c.globalAlpha = .28 * force; c.fillStyle = "#04161c"; for (let h = y - r; h < y + r; h += 4) c.fillRect(x - r, h, 2 * r, 1.6);
    c.restore();
  }
}
async function gresiller() {
  const actif = () => film?.src.includes("labo-") && !partie.virus && !calme(), attendre = (s) => new Promise((f) => setTimeout(f, s * 1000)), hasard = (a, b) => a + Math.random() * (b - a);
  if (deregle || !actif()) return;
  deregle = true; eteint.src ||= img("labo-holo-eteint.webp"); films.append(toile);
  const etapes = async (liste) => { for (const [force, lumiere, s] of liste) { if (!actif()) return; if (film.readyState > 1 && eteint.complete) brouiller(force, lumiere); await attendre(s); } };
  const trembler = (n) => etapes(Array.from({ length: n }, () => [hasard(.4, 1), hasard(.78, .92), .05]));
  while (actif()) {
    await etapes([[0, 1, hasard(2, 4.5)]]);
    await trembler(hasard(5, 11) | 0);
    if (Math.random() < .6) { await etapes([[1, .5, .06], [.8, .2, .06], [0, 0, hasard(.7, 1.8)], [1, .3, .09], [.6, .12, .3], [1, .6, .08]]); await trembler(7); }
  }
  toile.remove(); deregle = false;
}
function calme() { return document.documentElement.classList.contains("calme") || matchMedia("(prefers-reduced-motion:reduce)").matches; }

/* laboratoire et extérieurs animés : un film en boucle passe sous la page et continue d'une page à l'autre. L'image fixe reste affichée tant qu'il ne tourne pas, et quand les animations sont coupées. */
const FILMS = { [EQUIPE]: "labo-equipe.mp4", [LABO]: "labo-vide.mp4", [DESERT]: "desert.mp4", [NUIT]: "nuit.mp4" }, films = document.createElement("div"), lecteurs = {};
films.id = "films"; films.ariaHidden = "true"; cadre.prepend(films);
let film = null; // celui de la page affichée
function animerLabo() {
  const fixe = scene.querySelector(":scope > .fond"), nom = fixe && !fixe.classList.contains("flou") && !calme() && !navigator.connection?.saveData && FILMS[fixe.getAttribute("src").split("/").pop()];
  const avant = film, v = nom ? (lecteurs[nom] ??= Object.assign(document.createElement("video"), { src: "video/" + nom, muted: true, loop: true, playsInline: true, preload: "auto", disablePictureInPicture: true })) : null;
  film = v; if (v) gresiller();
  const surFilm = (oui) => { scene.classList.toggle("film", oui); fixe?.classList.toggle("animee", oui); };
  const ranger = () => setTimeout(() => Object.values(lecteurs).forEach((x) => { if (x !== film) { x.pause(); x.className = ""; } }), 700);
  if (!v) { surFilm(false); ranger(); return; }
  if (!v.isConnected) films.append(v);
  const zoom = fixe.classList.contains("zoom"), memeLieu = avant?.src.includes("labo-") && v.src.includes("labo-");
  toile.className = zoom ? "zoom" : "";
  if (v === avant) { v.classList.toggle("zoom", zoom); surFilm(!v.paused); if (!v.paused) return; }
  else if (memeLieu) { avant.classList.toggle("zoom", zoom); surFilm(true); v.currentTime = avant.currentTime; } // le virus garde la même position quand l'équipe entre ou sort
  else { surFilm(false); v.currentTime = 0; } // autre lieu : l'image fixe, qui est la première du film, attend qu'il démarre
  v.play().then(() => { if (film !== v) return; Object.values(lecteurs).forEach((x) => { if (memeLieu) x.classList.remove("dessus"); else x.className = ""; }); v.className = "visible" + (memeLieu && avant !== v ? " dessus" : "") + (zoom ? " zoom" : ""); surFilm(true); ranger(); })
    .catch(() => { if (film === v) { film = null; surFilm(false); ranger(); } }); // lecture refusée (économie d'énergie) : l'image fixe reste
}

/* le texte s'écrit au fil de la parole : la partie pas encore dite est masquée sans toucher au texte, donc les lecteurs d'écran lisent tout et rien ne se décale */
let finirTexte = null;
const lus = new Set(); // pages déjà lues : le texte s'affiche d'un coup
function parler(id) {
  const p = scene.querySelector(":scope > .bandeau p");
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

/* ---------- étiquettes à glisser dans des cases (tableau et textes à trous) ----------
   On peut glisser, ou cliquer l'étiquette puis la case. Deux étiquettes au même texte sont interchangeables. */
function etiquettes({ gagne: quandGagne, erreur }) {
  const cartes = [...scene.querySelectorAll(".carte")], cases = [...scene.querySelectorAll("button.case")];
  const message = scene.querySelector(".message"), verifier = scene.querySelector(".verifier"), aide = message.innerHTML;
  let pose = cases.map(() => null), prise = null, gagne = false;
  const afficher = () => {
    cartes.forEach((c) => { c.classList.toggle("posee", pose.includes(c)); c.setAttribute("aria-pressed", c === prise); });
    cases.forEach((b, i) => {
      const c = pose[i];
      b.className = "case" + (c ? " pleine" : "") + (prise ? " attend" : "") + (prise && c === prise ? " choisie" : "") + (gagne ? " bon" : "");
      b.innerHTML = c ? c.innerHTML : "";
      b.setAttribute("aria-label", `${b.dataset.nom} ${b.dataset.nom === "Trou" ? i + 1 : ""} : ${c ? c.textContent : "vide"}`);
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
  const recommencer = scene.querySelector(".recommencer");
  if (recommencer) recommencer.onclick = () => { pose = cases.map(() => null); prise = null; message.innerHTML = aide; message.classList.remove("alerte"); afficher(); };
  verifier.onclick = () => {
    prise = null; afficher();
    const bons = pose.map((c, i) => (c?.dataset.vaut ?? c?.textContent) === cases[i].dataset.attendu);
    gagne = bons.every(Boolean); message.classList.toggle("alerte", !gagne);
    if (gagne) { afficher(); verifier.hidden = true; if (recommencer) recommencer.hidden = true; quandGagne(message); return; }
    cases.forEach((b, i) => { if (pose[i]) b.classList.add(bons[i] ? "bon" : "mauvais"); });
    message.textContent = pose.includes(null) ? "Il reste des cases vides." : erreur;
  };
  afficher();
}

/* ---------- comportements ---------- */
const repondre = (s) => scene.querySelectorAll(".reponse").forEach((b) => b.onclick = () => { const bon = s.bonnes.includes(+b.dataset.r); noter(s.id, bon); aller(bon ? s.suivant : s.faux); });
const filmInfection = (f) => `<div class="infection"><div class="ecran"><video class="boucle-video" src="video/${f.fichier}.mp4" poster="${img(f.fichier + ".webp")}" muted loop playsinline disablepictureinpicture preload="${calme() ? "none" : "auto"}" aria-label="${f.alt}"></video>
  ${f.noms.map(([t, x, y]) => `<span class="nom-film" style="left:${x}%;top:${y}%" aria-hidden="true">${t}</span>`).join("")}
  <button type="button" class="agrandir" aria-label="Agrandir l'animation" aria-pressed="false"></button></div>
  <div class="etapes">${f.etapes.map(([t], i) => `<button type="button" class="etape"><b>${i + 1}</b>${t}</button>`).join("")}</div></div>`;
/* noms et étapes suivent le film ; un clic sur une étape y va directement. Animations coupées : une image fixe par étape. */
function suivreFilm(f) {
  const boite = scene.querySelector(".infection"), v = boite.querySelector("video"), noms = boite.querySelectorAll(".nom-film"), etapes = boite.querySelectorAll(".etape");
  const maj = () => { const t = calme() && !v.currentTime ? f.etapes[2][3] : v.currentTime; // l'image fixe montre l'étape 3
    f.noms.forEach(([, x, y, de, a, x2, y2, fin], i) => { noms[i].classList.toggle("la", t >= de && t < a); if (fin) { const k = Math.min(1, t / fin); noms[i].style.left = x + (x2 - x) * k + "%"; noms[i].style.top = y + (y2 - y) * k + "%"; } });
    const e = Math.max(0, f.etapes.findIndex((x) => t >= x[1] && t < x[2])); etapes.forEach((b, i) => b.setAttribute("aria-current", i === e ? "step" : "false")); };
  // certains serveurs ne savent pas lire un film à partir du milieu : dans ce cas on le charge en entier d'abord
  const placer = (t) => { v.currentTime = t; lancerBoucle(); };
  const sauter = async (t) => {
    if (v.seekable.length && v.seekable.end(0) > t) return placer(t);
    try { v.src = URL.createObjectURL(await (await fetch(v.src)).blob()); } catch { /* page ouverte sans serveur : le film se lit directement */ }
    v.addEventListener("loadedmetadata", () => placer(t), { once: true }); v.preload = "auto"; v.load();
  };
  ["timeupdate", "seeked", "emptied", "loadeddata", "play"].forEach((x) => v.addEventListener(x, maj));
  etapes.forEach((b, i) => b.onclick = () => sauter(f.etapes[i][calme() ? 3 : 1] + .01));
  const grand = boite.querySelector(".agrandir");
  v.onclick = grand.onclick = () => { const oui = boite.classList.toggle("grand"); grand.setAttribute("aria-pressed", oui); grand.setAttribute("aria-label", oui ? "Réduire l'animation" : "Agrandir l'animation"); };
  maj(); lancerBoucle();
}
const lancerBoucle = () => { const v = scene.querySelector(".boucle-video"); if (v && !calme()) v.play().catch(() => {}); };
let codeRegle = [0, 0, 0, 0]; // chiffres réglés sur le coffre, gardés quand l'élève va relire un document
const ACTIONS = {
  titre() { const b = scene.querySelector(".neuve"); if (b) b.onclick = () => { partie = vierge(); codeRegle = [0, 0, 0, 0]; sauver(); aller("avertissement"); }; },
  video() { const v = scene.querySelector("video"); v.muted = muet; },
  lieu() { scene.querySelectorAll(".zone").forEach((b) => b.onclick = () => { const v = b.dataset.zone; if (!partie.vues.includes(v)) { partie.vues.push(v); sauver(); } aller(v); }); },
  coffre(s) {
    const roues = [...scene.querySelectorAll(".roue b")], message = scene.querySelector(".message"), ouvrir = scene.querySelector(".verifier");
    const tourner = (i, n) => { codeRegle[i] = (n + 10) % 10; roues[i].textContent = codeRegle[i]; roues[i].setAttribute("aria-valuenow", codeRegle[i]); };
    roues.forEach((r, i) => {
      tourner(i, codeRegle[i]);
      r.parentNode.querySelectorAll("button").forEach((b) => b.onclick = () => tourner(i, codeRegle[i] + +b.dataset.pas));
      r.onkeydown = (e) => { const pas = { ArrowUp: 1, ArrowDown: -1 }[e.key];
        if (pas) tourner(i, codeRegle[i] + pas); else if (/^[0-9]$/.test(e.key)) { tourner(i, +e.key); (roues[i + 1] || ouvrir).focus(); } else return;
        e.preventDefault(); };
    });
    scene.querySelectorAll("[data-notes]").forEach((b) => b.onclick = () => { partie.notes = true; sauver(); aller(b.dataset.notes); });
    let attente;
    ouvrir.onclick = () => {
      if (codeRegle.join("") === s.code) { partie.coffre = true; sauver(); aller(s.suivant); return; }
      message.textContent = s.erreur; message.classList.add("alerte"); scene.querySelector(".relire").hidden = false;
      let reste = s.secondes; const texte = ouvrir.textContent; ouvrir.disabled = true; // courte attente : on relit, on n'essaie pas au hasard
      const dire = () => { ouvrir.textContent = `Bloqué ${reste} s`; }; dire();
      attente = setInterval(() => { if (--reste) return dire(); clearInterval(attente); ouvrir.disabled = false; ouvrir.textContent = texte; }, 1000);
    };
    nettoyer = () => clearInterval(attente);
  },
  question(s) { repondre(s); lancerBoucle(); },
  "choix-image": repondre,
  masque: lancerBoucle,
  document(s) { if (s.film) suivreFilm(s.film); },
  surprise(s) {
    const boite = scene.querySelector(".surgit"), fleche = scene.querySelector(".suiv"); fleche.hidden = true;
    son.src = "sons/" + s.son; son.preload = "auto";
    const t = setTimeout(() => {
      const doux = calme(); // animations coupées : apparition lente et sans cri
      boite.hidden = false; boite.classList.toggle("doux", doux); fleche.hidden = false;
      if (!doux) jouer(s.son); // le premier clic a pu charger un autre son entre-temps
    }, s.secondes * 1000);
    nettoyer = () => { clearTimeout(t); son.pause(); };
  },
  minuteur(s) {
    const texte = scene.querySelector(".chrono strong"), barre = scene.querySelector(".chrono em"), fleche = scene.querySelector(".suiv"), fin = Date.now() + s.secondes * 1000;
    fleche.hidden = true;
    const t = setInterval(() => {
      const reste = Math.max(0, fin - Date.now());
      texte.textContent = "00:" + String(Math.ceil(reste / 1000)).padStart(2, "0");
      barre.style.width = 100 - reste / s.secondes / 10 + "%";
      if (!reste) { clearInterval(t); partie.attente = false; sauver(); jouer("minuteur.mp3"); fleche.hidden = false; }
    }, 100);
    nettoyer = () => { clearInterval(t); son.pause(); };
  },
  tableau(s) {
    if (s.fini) return;
    etiquettes({ erreur: s.erreur, gagne: (m) => { m.textContent = ""; const b = scene.querySelector(".ok"); b.hidden = false; b.focus({ preventScroll: true }); } });
  },
  enquete(s) {
    const cases = [...scene.querySelectorAll("button.case")], message = scene.querySelector(".message"), verifier = scene.querySelector(".verifier"), suite = scene.querySelector(".ok, .ecrire");
    cases.forEach((b) => b.onclick = () => { b.classList.remove("mauvais"); b.setAttribute("aria-pressed", b.classList.toggle("choisie")); });
    verifier.onclick = () => {
      const pris = (b) => b.classList.contains("choisie"), faux = cases.filter((b) => pris(b) && b.dataset.juste === "0"), manque = cases.some((b) => !pris(b) && b.dataset.juste === "1");
      message.classList.toggle("alerte", !!faux.length || manque);
      if (faux.length || manque) { faux.forEach((b) => { b.classList.replace("choisie", "mauvais"); b.setAttribute("aria-pressed", false); }); message.textContent = faux.length ? s.erreur : s.manque; return; }
      cases.forEach((b) => { b.disabled = true; b.className = "case " + (s.cases || b.dataset.juste === "0" ? "ecarte" : "bon"); });
      scene.querySelectorAll(".score").forEach((x) => { x.hidden = false; });
      message.innerHTML = s.juste; verifier.hidden = true; suite.hidden = false; (suite.querySelector("input") || suite).focus({ preventScroll: true });
    };
    if (s.question) suite.onsubmit = (e) => { // l'élève écrit lui-même la réponse : majuscules, article et point final sont acceptés
      e.preventDefault();
      const mot = suite.querySelector("input").value.toLowerCase().replace(/[^a-zà-ÿ ]/g, "").trim().replace(/^(un|le|des|les) +/, "");
      if (mot === s.reponse) return aller(s.suivant);
      message.classList.add("alerte"); message.textContent = s.rate; suite.querySelector("input").select();
    };
  },
  soin(s) {
    if (s.de) return;
    const fleche = scene.querySelector(".suiv"); fleche.hidden = true;
    etiquettes({ erreur: s.erreur, gagne: (m) => { // tout est rangé : l'élève répond aux questions en cliquant sur un objet
      const boite = scene.querySelector(".trousse"), cases = [...boite.querySelectorAll(".case")];
      let n = 0;
      const neutre = () => cases.forEach((b) => { if (!b.classList.contains("bon")) b.className = "case pleine"; });
      const dire = (q) => { boite.querySelector("h1").innerHTML = q.titre; m.innerHTML = q.texte; m.classList.remove("alerte"); };
      cases.forEach((b) => { b.className = "case pleine"; b.onclick = () => {
        const q = s.questions[n];
        if (!q || b.classList.contains("bon")) return;
        neutre();
        if (b.querySelector("b").textContent !== q.objet) { b.classList.add("mauvais"); m.innerHTML = q.rate; m.classList.add("alerte"); return; }
        b.classList.add("bon"); b.closest("section").classList.add("remede"); n++;
        if (s.questions[n]) { dire(s.questions[n]); m.focus({ preventScroll: true }); return; }
        dire(s.fini); boite.classList.add("traitee"); partie.soin = true; sauver(); fleche.hidden = false; fleche.focus({ preventScroll: true });
      }; });
      boite.classList.add("choix"); dire(s.questions[0]); m.tabIndex = -1; m.focus({ preventScroll: true });
    } });
  },
  trous(s) {
    const fleche = scene.querySelector(".suiv"); fleche.hidden = true;
    etiquettes({ erreur: "Pas encore : les mots en rouge ne sont pas à leur place.", gagne: (m) => { m.textContent = "C'est juste ! Note-le, puis continue avec la flèche."; fleche.hidden = false; } });
  },
  memory(s) {
    const cartes = [...scene.querySelectorAll(".memo")], message = scene.querySelector(".message"), fleche = scene.querySelector(".suiv");
    let levees = [], coups = 0, attente; fleche.hidden = true;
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
      if (!cartes.every((x) => x.matches(".trouvee"))) return;
      message.textContent = `Bravo ! ${s.paires} paires en ${coups} coups.`; fleche.hidden = false;
      if (testDe(s.id)) noter(s.id, true);
    });
    nommer(); nettoyer = () => clearTimeout(attente);
  },
  course(s) {
    const q = (c) => scene.querySelector(c), menu = q(".menu-course"), canvas = q(".ecran-course"), compteur = q(".score-course"), lancer = q(".lancer"), fleche = q(".prec");
    let record = 0;
    s.fioles.forEach(([genre], i) => scene.querySelectorAll(".fioles li")[i].prepend(DESSIN()[genre].cloneNode()));
    scene.querySelectorAll(".fioles canvas").forEach((c, i) => c.getContext("2d").drawImage(DESSIN()[s.fioles[i][0]], 0, 0));
    if (!pseudo) tirerPseudo();
    const tableau = () => {
      const l = RECORDS.lire(); record = l[0]?.score || 0;
      q(".records ol").innerHTML = l.map((r) => `<li class="${r.nom === pseudo ? "moi" : ""}"><span></span><b>${r.score}</b></li>`).join("") || `<li class="vide">${s.vide}</li>`;
      scene.querySelectorAll(".records li span").forEach((e, i) => { e.textContent = l[i].nom; });
      q(".pseudo").innerHTML = s.pseudo + " <b></b>"; q(".pseudo b").textContent = pseudo;
    };
    const montrer = (oui) => { menu.hidden = !oui; compteur.hidden = oui; fleche.hidden = !oui; if (oui) tableau(); };
    const course = creerCourse(canvas, (quoi, n) => {
      if (BIPS[quoi] && !muet) bip(BIPS[quoi], quoi === "fin" ? "sawtooth" : "square");
      if (quoi === "score") { q(".score-course b").textContent = n; q(".score-course i").textContent = Math.max(record, n); }
      if (quoi === "pause") { q("h1").textContent = s.pause; q(".message").innerHTML = ""; lancer.textContent = s.reprendre; montrer(true); lancer.focus(); }
      if (quoi === "fin") {
        const n = course.score(), mieux = n > record, f = course.j.sang + course.j.rares; RECORDS.ajouter(pseudo, n);
        lancer.disabled = true; // un appui de trop ne doit pas relancer la course tout de suite
        attente = setTimeout(() => {
          q(".fioles").hidden = true; const o = course.j.touche; q("h1").textContent = o?.trou || o?.cable ? s.perdu : s.fin; q(".message").innerHTML = `${o?.trou ? s.chute : o?.cable ? s.choc : o?.plonge ? s.attrape : s.mordu} <r>${course.metres()}\u00a0mètres</r>.<br>${f} fiole${f > 1 ? "s" : ""} ramassée${f > 1 ? "s" : ""}. Score : <j>${n}</j>${mieux ? `<br><v>${s.nouveau}</v>` : ""}`;
          lancer.textContent = s.rejouer; montrer(true);
          attente = setTimeout(() => { lancer.disabled = false; lancer.focus({ preventScroll: true }); }, 450);
        }, 650);
      }
    }, { calme });
    let attente = 0;
    const jouer = () => { montrer(false); scene.focus({ preventScroll: true }); if (course.j.etat === "pause") course.reprendre(); else { tableau(); course.demarrer(); } };
    lancer.onclick = jouer;
    q(".changer").onclick = () => { const avant = pseudo; tirerPseudo(); if (course.j.etat === "fin") RECORDS.renommer(avant, pseudo); tableau(); };
    const SAUTS = [" ", "ArrowUp", "Enter"];
    const touche = (e) => {
      if (course.j.etat !== "course" || fenetre.open || e.target.closest("footer")) return;
      if (SAUTS.includes(e.key)) { e.preventDefault(); if (!e.repeat) course.appuyer(); }
      if (e.key === "Escape") course.pause();
      if (e.key.startsWith("Arrow")) e.stopPropagation(); // les flèches ne changent pas de page pendant la course
    };
    const relache = (e) => { if (SAUTS.includes(e.key)) course.relacher(); };
    const doigt = (e) => { if (course.j.etat === "course") { e.preventDefault(); course.appuyer(); } }, leve = () => course.relacher();
    const absent = () => { if (document.hidden) course.pause(); }, pause = () => course.pause();
    canvas.addEventListener("pointerdown", doigt); canvas.addEventListener("contextmenu", (e) => e.preventDefault());
    addEventListener("keydown", touche, true); addEventListener("keyup", relache, true); addEventListener("pointerup", leve); addEventListener("pointercancel", leve);
    document.addEventListener("visibilitychange", absent); addEventListener("blur", pause); document.getElementById("btn-credits").addEventListener("click", pause);
    nettoyer = () => {
      course.arreter(); clearTimeout(attente);
      removeEventListener("keydown", touche, true); removeEventListener("keyup", relache, true); removeEventListener("pointerup", leve); removeEventListener("pointercancel", leve);
      document.removeEventListener("visibilitychange", absent); removeEventListener("blur", pause); document.getElementById("btn-credits").removeEventListener("click", pause);
    };
    tableau();
  },
  completer() { scene.querySelectorAll("[data-fiche]").forEach((b) => b.onclick = () => { partie.retour = true; sauver(); aller(b.dataset.fiche); }); },
};

/* ---------- navigation ---------- */
let scenePrecedente = null;
function afficherScene() {
  const demande = location.hash.slice(1), id = SCENES[demande] ? demande : DEPART, s = SCENES[id];
  if (partie.mort === "fin" && id === AVANT_SORTIE) reprendreAvantSortie();
  const ailleurs = detour(id);
  if (ailleurs) { location.replace("#" + ailleurs); return; }
  if (nettoyer) { nettoyer(); nettoyer = null; }
  if (["completer", "accueil", "bravo"].includes(id)) partie.retour = false;
  if (id === "coffre" || id === "completer" || CARREFOURS.includes(id)) partie.notes = false;
  if (id === "bravo") { partie.fini = true; ILE.ajouter(CLE); }
  if (["identifie", AVANT_SORTIE, "danger"].includes(id)) partie.virus = true;
  if (!["accueil", "avertissement", "perdu", "course"].includes(id)) partie.page = partie.fini ? "completer" : id;
  sauver();
  document.getElementById("btn-accueil").hidden = id === "accueil"; ILE.bouton(id === "course");
  document.getElementById("btn-liste").hidden = id === "completer" || !partie.fini;
  if (fenetre.open) fenetre.close();
  finirTexte?.();
  // l'ancienne page reste un instant par-dessus et s'efface en fondu
  const ancienne = document.createElement("div"), avant = scenePrecedente;
  ancienne.className = "ancienne"; ancienne.inert = true;
  scene.querySelectorAll(".ancienne, .fantome").forEach((x) => x.remove());
  scene.querySelectorAll("video").forEach((v) => v.pause());
  const memePerso = avant?.perso && s.perso && !avant.zoom === !s.zoom;
  const souffle = () => scene.querySelector(".perso")?.getAnimations().find((a) => a.animationName === "respire");
  const temps = memePerso ? souffle()?.currentTime : null; // le scientifique continue de respirer d'une page à l'autre
  ancienne.append(...scene.childNodes);
  scenePrecedente = s;
  scene.className = "type-" + s.type + (memePerso ? " meme-perso" : "");
  scene.innerHTML = RENDU[s.type](s);
  ACTIONS[s.type]?.(s);
  animerLabo();
  if (["dialogue", "minuteur", "lieu", "coffre"].includes(s.type)) parler(id);
  if (temps != null && souffle()) souffle().currentTime = temps;
  if (avant && s.type !== "surprise") { scene.append(ancienne); setTimeout(() => ancienne.remove(), 700); }
  scene.focus({ preventScroll: true });
  [s.suivant, s.faux, ...(s.zones || []).map((z) => z.vers)].forEach((v) => { const n = SCENES[v]; [n?.fond, n?.image].forEach((f) => { if (f) new Image().src = img(f); }); });
}
function aller(id) { if (location.hash === "#" + id) afficherScene(); else location.hash = id; }
function ouvrir(html) { document.getElementById("fenetre-contenu").innerHTML = html; fenetre.showModal(); }

document.addEventListener("click", (e) => { finirTexte?.(); const b = e.target.closest("[data-vers]"); if (b) aller(b.dataset.vers); });
document.addEventListener("keydown", (e) => {
  if (fenetre.open || e.repeat || e.altKey || e.ctrlKey || e.metaKey || e.target.matches("input, video")) return;
  const b = e.key === "ArrowRight" ? scene.querySelector(".suiv:not([hidden])") : e.key === "ArrowLeft" ? scene.querySelector(".prec") : e.key === "Escape" ? scene.querySelector(".grand .agrandir") || scene.querySelector(".fermer-doc") : null;
  if (b) b.click();
});
fenetre.addEventListener("click", (e) => { const r = fenetre.getBoundingClientRect(), dehors = e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
  if (e.target.closest(".fermer") || e.target === fenetre && dehors) fenetre.close(); });
document.getElementById("btn-credits").onclick = () => ouvrir(`<h2>Sources et crédits</h2>${DROITS}${AVERTISSEMENT}<ul class="credits">${CREDITS.map((c) => `<li><strong>${c.quoi}</strong><br>${c.source || "Auteur non identifié. Si c'est vous, signalez-le : l'image sera créditée ou retirée."}</li>`).join("")}</ul>
  <p>Polices : Orbitron et Roboto (licence libre SIL Open Font). Ta progression reste dans ce navigateur : rien n'est envoyé. Vous êtes ayant droit et souhaitez le retrait d'une image ? Signalez-le sur la page GitHub du projet : elle sera retirée.</p>`);
document.getElementById("btn-accueil").onclick = () => aller("accueil");
document.getElementById("btn-liste").onclick = () => aller("completer");
document.getElementById("btn-son").onclick = (e) => { muet = !muet; if (muet) son.pause(); scene.querySelectorAll("video[controls]").forEach((v) => { v.muted = muet; }); e.target.textContent = "Son : " + (muet ? "coupé" : "activé"); };
const btnAnim = document.getElementById("btn-anim");
const reglerAnim = (non) => { document.documentElement.classList.toggle("calme", non); btnAnim.textContent = "Animations : " + (non ? "coupées" : "activées"); };
btnAnim.onclick = () => { const non = !document.documentElement.classList.contains("calme"); reglerAnim(non);
  animerLabo();
  finirTexte?.(); const v = scene.querySelector(".boucle-video"); if (v) { if (calme()) v.load(); else lancerBoucle(); }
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
  scene.style.transform = films.style.transform = `scale(${echelle})`;
  cadre.style.width = 1280 * echelle + "px"; cadre.style.height = 720 * echelle + "px";
}
addEventListener("resize", ajuster);
window.visualViewport?.addEventListener("resize", ajuster);
addEventListener("orientationchange", () => [100, 400, 900].forEach((t) => setTimeout(() => { scrollTo(0, 0); ajuster(); }, t))); // sur iPhone, la bonne taille n'est connue qu'un peu après la rotation
new ResizeObserver(ajuster).observe(document.documentElement);
addEventListener("hashchange", afficherScene);
ajuster(); afficherScene();
