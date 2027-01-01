/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Moteur de l'activité. Les textes sont dans contenu.js, les positions dans geo.js. */
"use strict";
{
const $ = id => document.getElementById(id);
const CLE = "voyage-continents-2", DEBUT = PERIODES[0].de, calme = matchMedia("(prefers-reduced-motion:reduce)");
document.body.dataset.lot = "RGFtaWVuIENhbXBhZ25hdWQsIGxhLXZpZS1lbi1tb3V2ZW1lbnQsIDIwMjY=";
const per = id => PERIODES.find(p => p.id === id);
const especesDe = e => [...new Set(e.gisements.flatMap(g => GISEMENTS[g].especes))];
const etapeDe = g => ETAPES.find(e => e.gisements.includes(g));
const LIEU = {}; for (const g in GISEMENTS) GISEMENTS[g].especes.forEach(x => { LIEU[x] ??= g; });   // espèce -> son premier gisement (Mesosaurus en a deux)
const VUES = {}; ETAPES.forEach(e => (e.vitrines || []).forEach(v => { VUES[v.id] = { v, e }; }));   // identifiant de vitrine -> vitrine, étape
const fichier = age => "cartes/" + String(age).replace(".", "_") + ".webp";
const dodo = ms => new Promise(r => setTimeout(r, ms));
const melange = t => { const a = t.map((x, i) => i); do for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } while (a.length > 2 && a.every((x, i) => x === i)); return a; };
const dateTxt = a => a === 0 ? "Aujourd'hui" : a < 1 ? "−" + Math.round(a * 1000) * 1000 / 1000 + "\u00a0000\u00a0ans" : "−" + Math.round(a) + "\u00a0Ma";
const latTxt = l => l === 0 ? "sur l'équateur" : Math.abs(Math.round(l)) + "° " + (l > 0 ? "nord" : "sud") + (Math.abs(l) <= 6 ? ", près de l'équateur" : "");
/* Images d'une espèce (images.js) : f = ce qu'on a trouvé (fossile, squelette, moulage…), r et n = reconstitutions, n étant la nôtre */
const imagesDe = (x, genre) => IMAGES[x].filter(i => (i[0][0] === "f") === (genre === "f"));
const vignette = x => { const R = imagesDe(x, "r"), i = R.find(i => i[0] === "r") || R[0] || imagesDe(x, "f")[0]; return i ? `especes/${x}-${i[0]}.webp` : "especes/sans-image.svg"; };

/* Espaces insécables devant la ponctuation française, pour tous les textes de contenu.js */
{ const net = t => t.replace(/ ([:;!?»%])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/(\d) (?=(\d{3}|Ma|ans|cm|km|m)\b)/g, "$1\u00a0");
  const passe = o => { for (const k in o) typeof o[k] === "string" ? o[k] = net(o[k]) : o[k] && typeof o[k] === "object" && passe(o[k]); };
  [ETAPES, GISEMENTS, ESPECES, QUIZ, ENIGMES, MOT_FINAL, MODES, TEXTES, EXTINCTIONS].forEach(passe); }

/* ---------- Progression (reste dans le navigateur) ---------- */
const neuf = () => ({ mode: "classique", i: 0, max: 0, plat: false, aide: false, passe: [], vus: [], sites: [], enigmes: [], quiz: [], fini: false });
let etat = neuf();
try { etat = Object.assign(etat, JSON.parse(localStorage.getItem(CLE) || "{}")); } catch (e) {}
etat.vus = etat.vus.filter(x => ESPECES[x]);      // une espèce retirée du jeu ne compte plus
const garde = () => { try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch (e) {} };
const prof = () => location.hash === "#prof";       // mode enseignant : tout est débloqué
if (!etat.passe.length && etat.max) etat.passe = Array.from({ length: etat.max + 1 }, (_, i) => i);     // anciennes parties
/* Mode classique : une étape s'ouvre quand le quiz et l'énigme de toutes les précédentes sont réussis. Mode exploration : tout est ouvert depuis la frise */
const classique = () => etat.mode !== "exploration" && !prof();
const reussie = e => etat.quiz.includes(e.id) && etat.enigmes.includes(e.id);
const limite = () => { const k = ETAPES.findIndex(e => !e.final && !reussie(e)); return k < 0 ? ETAPES.length - 1 : k; };      // la dernière étape ouverte
const ouvert = i => prof() || (classique() ? i <= limite() : etat.passe.includes(i));
const ajoute = (liste, x) => { if (!etat[liste].includes(x)) { etat[liste].push(x); garde(); } };

/* ---------- Fenêtre unique ---------- */
const dlg = $("dlg"), corps = $("corps");
function fenetre(html, petit) {
  corps.innerHTML = html; dlg.classList.toggle("petit", !!petit);
  if (!dlg.open) dlg.showModal();
  dlg.scrollTop = 0;
}
$("fermer").onclick = () => dlg.close();
dlg.addEventListener("click", e => { if (e.target === dlg) dlg.close(); });
dlg.addEventListener("close", () => { if (!$("jeu").hidden) majInfos(); });

/* ---------- Accueil ---------- */
const TITRES = { explications: "Comment ça marche ?", aide: "Aide", sources: "Sources et crédits" };
document.querySelectorAll("[data-texte]").forEach(b => b.onclick = () => {
  const k = b.dataset.texte; let h = `<h2>${TITRES[k]}</h2>` + TEXTES[k];
  if (k === "sources") h += "<h3>Images des espèces (Wikimedia Commons)</h3><ul>" + Object.entries(ESPECES).map(([x, e]) =>
    `<li><strong>${e.nom}</strong> : ${IMAGES[x].filter(i => i[1] !== "Reconstitution 3D").map(([, g, cr, page]) => page ? `<a href="${page}" target="_blank" rel="noopener">${g.toLowerCase()}, ${cr}</a>` : g.toLowerCase() + ", " + cr).join(" ; ") || "reconstitution faite pour ce site"}</li>`).join("") +
    "</ul><h3>Les grandes extinctions</h3><p>" + SOURCE_EXTINCTIONS + "</p><h3>Le globe</h3><p>Le globe utilise les mêmes cartes que le planisphère, enroulées sur une sphère. Les positions des gisements ont été comparées au service scientifique GPlates (modèle PALEOMAP) : l'écart est de 0,2° au plus. Avant −300 Ma, les roches renseignent bien sur la latitude, mais la longitude reste une estimation : les modèles ne sont pas d'accord entre eux.</p><h3>Illustrations des milieux (Wikimedia Commons)</h3><ul>" + ETAPES.filter(e => e.ecosysteme && e.ecosysteme.credit).map(e => `<li><strong>${e.nom}</strong> : ${e.ecosysteme.credit}</li>`).join("") + "</ul>";
  if (k === "aide") h += `<h3>Pour les profs</h3><p>Le mode classe sert à projeter : on avance sans résoudre les énigmes et les textes sont plus grands.</p><div class="pied"><button class="btn blanc" id="classe" aria-pressed="${prof()}">Mode classe</button><button class="btn discret" id="rebulles">Revoir les bulles d'aide</button></div>`;
  fenetre(h, true);
  if (k === "aide") { $("classe").onclick = () => { history.replaceState(null, "", prof() ? location.pathname + location.search : "#prof"); majClasse(); $("classe").setAttribute("aria-pressed", prof()); };
    $("rebulles").onclick = () => { dlg.close(); if ($("jeu").hidden) $("demarrer").click(); etat.aide = false; setTimeout(bulles, 600); }; }
});
$("parametres").onclick = () => {
  fenetre(`<h2>Paramètres</h2><fieldset class="modes" aria-label="Mode de jeu">${Object.entries(MODES).map(([k, m]) => `<label><input type="radio" name="mode" value="${k}"${(etat.mode === "exploration") === (k === "exploration") ? " checked" : ""}><span><strong>${m.nom}</strong><span>${m.texte}</span></span></label>`).join("")}</fieldset>${prof() ? "<p>Le mode classe est allumé (bouton « Aide ») : pour l'instant, tout est ouvert.</p>" : ""}<div class="pied"><button class="btn" id="fin">Retour à l'accueil</button></div>`, true);
  corps.querySelectorAll("[name=mode]").forEach(r => r.onchange = () => { etat.mode = r.value; garde(); }); $("fin").onclick = () => dlg.close();
};
/* Plein écran. L'iPhone ne le permet pas : les boutons y restent cachés */
const pleins = document.querySelectorAll(".plein");
const majPlein = () => pleins.forEach(b => { const oui = !!document.fullscreenElement; b.hidden = !document.fullscreenEnabled; b.firstElementChild.className = "ic ic-" + (oui ? "reduire" : "plein"); b.lastElementChild.textContent = oui ? "Quitter le plein écran" : "Plein écran"; });
pleins.forEach(b => b.onclick = () => (document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen({ navigationUI: "hide" })).catch(() => {}));
document.addEventListener("fullscreenchange", majPlein); majPlein();
const majClasse = () => { document.body.classList.toggle("classe", prof()); noms(); };
function accueil() {
  quitteCrise();
  $("jeu").hidden = true; $("accueil").hidden = false; document.body.dataset.vue = "accueil";
  document.querySelectorAll(".bandes button").forEach(b => { b.disabled = false; b.classList.remove("ferme", "ici"); });
  const commence = etat.max > 0 || etat.vus.length > 0;
  $("demarrer").textContent = commence ? "Reprendre le voyage" : "Démarrer";
  $("effacer").hidden = !commence;
  instant(220); if (!calme.matches) $("hero").play().then(() => requestAnimationFrame(suitHero), () => {});
}
let essaye = false;
import("./3d/globe3d.js").then(g => { $("hero").parentElement.classList.add("rond"); g.globe($("hero").parentElement, { images: () => $("hero"), auto: calme.matches ? 0 : .2, vers: [22, 45] }); }).catch(() => {});
/* Sur l'accueil, la frise, la date et la couleur suivent le film */
function instant(a) { const p = periodeA(a); $("hdate").textContent = dateTxt(a); $("hper").textContent = p.nom; curseur(a); teinte({ periode: p.id }); }
function suitHero() { if ($("accueil").hidden) return; if (dlg.open) return requestAnimationFrame(suitHero);     // une fenêtre ouverte garde sa couleur
  instant(ageDuFilm($("hero").currentTime)); requestAnimationFrame(suitHero); }
$("demarrer").onclick = () => { $("accueil").hidden = true; $("jeu").hidden = false; document.body.dataset.vue = "jeu"; if (!essaye) { essaye = true; bascule(!etat.plat); setTimeout(bulles, 1400); } $("frise").inert = false; scrollTo(0, 0); ETAPES[etat.i] || (etat.i = 0); const voulu = etat.i; arrive(ouvert(voulu) || !classique() ? voulu : limite()); if (etat.i !== voulu) fermee(voulu); $("hero").pause(); $("filmR").preload = "auto"; ETAPES.forEach(e => { new Image().src = fichier(e.carte); }); };
$("effacer").onclick = () => {
  fenetre(`<h2>Tout effacer ?</h2><p>Le carnet, les lettres et la progression seront perdus sur cet ordinateur.</p><div class="pied"><button class="btn" id="oui">Effacer et recommencer</button><button class="btn blanc" id="non">Garder</button></div>`, true);
  $("non").onclick = () => dlg.close();
  $("oui").onclick = () => { etat = { ...neuf(), mode: etat.mode }; garde(); dlg.close(); accueil(); };
};
$("retour").onclick = accueil;
$("hero").defaultPlaybackRate = $("hero").playbackRate = .6;

/* ---------- Frise à l'échelle ---------- */
const pct = a => (DEBUT - a) / DEBUT * 100;
const TERRE = 4600;
const periodeA = a => PERIODES.find(p => a > p.a) || PERIODES[PERIODES.length - 1];
const surP = p => p.clair ? "#FBFCFB" : "#12110F";          // texte lisible (4,5:1) sur la couleur officielle de la période
{ const pos = (de, a) => `--de:${pct(de)};--l:${pct(a) - pct(de)}`;
  let h = `<p class="h24" id="h24"></p><div class="terre" title="Toute l'histoire de la Terre : 4,6 milliards d'années"><span>Précambrien</span><i class="ici" id="ici"></i></div>
  <div class="zoom"></div><div class="eres">` + ERES.map(e => `<span style="${pos(e.de, e.a)}">${e.nom}</span>`).join("") + `<button class="q" data-p="qua" title="Aller au Quaternaire">Quaternaire</button></div><div class="bandes">`;
  h += PERIODES.map(p => { const l = pct(p.a) - pct(p.de); return `<button data-p="${p.id}" title="Aller à cette période : ${p.nom}, −${String(p.de).replace(".", ",")} à ${p.a ? "−" + String(p.a).replace(".", ",") + " Ma" : "aujourd'hui"}" aria-label="${p.nom}" style="${pos(p.de, p.a)};--c:${p.couleur};--ct:${surP(p)}">${l < 2 ? "" : `<span>${p.nom}</span>`}<i></i></button>`; }).join("");
  h += CRISES.map((c, i) => `<b class="crise" role="button" tabindex="0" data-c="${i}" style="--de:${pct(c.date)}" title="${c.nom} : clique pour la voir sur la carte" aria-label="${c.nom}"></b>`).join("");
  h += `<div class="curseur" id="curseur"></div></div><div class="reperes">` + [500, 450, 400, 350, 300, 250, 200, 150, 100, 50].map(a => `<i style="--de:${pct(a)}">−${a}${a === 500 ? " Ma" : ""}</i>`).join("");
  $("frise").innerHTML = h + `</div><p class="leg"><b></b><span>Extinction<i>, à cliquer</i></span></p>`; }
/* Un nom trop long pour sa bande est abrégé (Sil., Néog.) */
const noms = () => document.querySelectorAll(".bandes>button>span").forEach(s => { s.textContent = s.parentElement.ariaLabel; if (s.offsetWidth > s.parentElement.offsetWidth - 5) s.textContent = s.textContent.match(/^[^aeiouéè]*[aeiouéè]+[^aeiouéè]/)[0] + "."; if (s.offsetWidth > s.parentElement.offsetWidth + 2) s.textContent = ""; });
/* Le trait du curseur est plein ; il ne s'interrompt que s'il passe sur un nom, pour ne pas le rayer */
const coupe = () => { const c = $("curseur").getBoundingClientRect(), x = c.left + c.width / 2; $("curseur").classList.toggle("coupe", [...document.querySelectorAll(".bandes>button>span")].some(s => { const r = s.getBoundingClientRect(); return r.width && x > r.left - 3 && x < r.right + 3; })); };
const mesureNoms = () => { noms(); coupe(); };
new ResizeObserver(mesureNoms).observe(document.querySelector(".bandes")); document.fonts.ready.then(mesureNoms);
/* Un clic sur la frise mène à la période. Si elle a deux étapes, un deuxième clic mène à l'autre */
document.querySelectorAll("#frise [data-p]").forEach(b => b.onclick = () => {
  const L = ETAPES.map((e, k) => k).filter(k => ETAPES[k].periode === b.dataset.p), debut = $("jeu").hidden; if (debut) $("demarrer").click();
  const i = L.includes(etat.i) ? L[(L.indexOf(etat.i) + 1) % L.length] : L[0];
  if (i !== etat.i) voyage(debut && L.includes(etat.i) ? etat.i : i);
});

/* ---------- Carte ---------- */
let enRoute = false, auPresent = false, traits = false;
const ctx = $("trait").getContext("2d");
function dessine(c, age) {                          // contours actuels à un âge donné
  c.clearRect(0, 0, 1200, 600);
  const K = GEO.ages; if (age > K[0]) return;
  let k = 0; while (k < K.length - 2 && age < K[k + 1]) k++;
  const f = (K[k] - age) / (K[k] - K[k + 1]);
  c.beginPath();
  for (const m of GEO.contours) { const A = m[k], B = m[k + 1]; let px, py, leve = true;
    for (let i = 0; i < A.length; i += 2) {
      const loin = Math.abs(A[i] - B[i]) > 260, x = loin ? A[i] : A[i] + (B[i] - A[i]) * f, y = A[i + 1] + (B[i + 1] - A[i + 1]) * f;
      if (leve || Math.abs(x - px) > 120) c.moveTo(x, y); else c.lineTo(x, y);
      px = x; py = y; leve = false; } }
  c.lineJoin = "round"; c.strokeStyle = "#0008"; c.lineWidth = 4; c.stroke(); c.strokeStyle = "#FFF3C9"; c.lineWidth = 1.7; c.stroke();
}
const majTraits = () => { const a = auPresent ? 0 : ETAPES[etat.i].carte; traits && a <= 300 ? dessine(ctx, a) : ctx.clearRect(0, 0, 1200, 600); };
/* Toute l'histoire de la Terre ramenée à une journée de 24 heures */
const heure = a => { if (a === 0) return "minuit pile"; const s = Math.floor(86400 * (1 - a / TERRE)), d = n => String(n).padStart(2, "0");
  return `${s / 3600 | 0} h ${d((s % 3600) / 60 | 0)}` + (a < 5 ? ` min ${d(s % 60)} s` : ""); };
function curseur(a) {
  const x = pct(Math.min(a, DEBUT)), F = $("frise");
  $("curseur").style.setProperty("--de", x); coupe(); $("ici").style.setProperty("--de", (TERRE - a) / TERRE * 100);
  if (F.scrollWidth > F.clientWidth) F.scrollLeft = F.scrollWidth * x / 100 - F.clientWidth / 2;       // petit écran : la frise suit la date
  const t = `Si l'histoire de la Terre durait 24\u00a0h, il serait <b>${heure(a).replace(/ /g, "\u00a0")}</b>`;
  if ($("h24").dataset.t !== t) { $("h24").dataset.t = t; $("h24").innerHTML = t; }
}

const charge = src => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; });

/* ---------- Films : le voyage complet, dans les deux sens ----------
   Chaque film passe par toutes les étapes ; on n'en joue que le morceau utile.
   Si la vidéo n'est pas prête ou refusée, on revient à un simple fondu. */
const TRAJET = [], DEPART = [0];
for (let i = 1; i < ETAPES.length; i++) {
  const m = CARTES.slice(CARTES.indexOf(ETAPES[i - 1].carte), CARTES.indexOf(ETAPES[i].carte) + 1);
  TRAJET.push({ ages: m, d: ETAPES[i].carte === 0 ? 1.2 : [0, 2.2, 2.8, 3.4][m.length - 1] }); DEPART.push(DEPART[i - 1] + TRAJET[i - 1].d);
}
const DUREE = DEPART[ETAPES.length - 1];
function ageDuFilm(t) {
  let k = 0; while (k < TRAJET.length - 1 && t >= DEPART[k + 1]) k++;
  const { ages, d } = TRAJET[k], p = Math.min(1, Math.max(0, (t - DEPART[k]) / d)), n = ages.length - 1, h = (.45 * p + .55 * p * p * (3 - 2 * p)) * n, m = Math.min(n - 1, h | 0);
  return ages[m] + (ages[m + 1] - ages[m]) * (h - m);
}
function suit(v) {
  $("date").textContent = dateTxt(v); curseur(v);
  const p = periodeA(v);                    // la période affichée suit la date
  if (!auPresent && !$("carte").classList.contains("suivi") && $("periode").textContent !== p.nom) {
    $("periode").textContent = p.nom; $("ere").textContent = p.ere; teinte({ periode: p.id });
    document.querySelectorAll(".bandes button").forEach(b => b.classList.toggle("ici", b.dataset.p === p.id)); }
  traits && v <= 300 ? dessine(ctx, v) : ctx.clearRect(0, 0, 1200, 600);
}
/* Laisse défiler le film v jusqu'à l'instant t1 (ou s'arrête s'il se bloque) */
const jusque = (v, t1) => new Promise(fin => { let vu = -1, quand = 0; const pas = h => { const t = v.currentTime;
  if (t !== vu) { vu = t; quand = h; }
  if (t >= t1 - .03 || v.ended || h - quand > 3000) return fin();
  suit(ageDuFilm(v === $("filmA") ? t : DUREE - t)); requestAnimationFrame(pas); }; requestAnimationFrame(pas); });
const cale = (v, t) => new Promise(r => {            // place le film au bon instant
  if (v.error || v.networkState === 3) return r(false);
  const ok = () => { v.removeEventListener("seeked", ok); r(true); };
  const va = () => { if (Math.abs(v.currentTime - t) < .01 && v.readyState >= 2) return r(true); v.addEventListener("seeked", ok); v.currentTime = t; };
  if (v.readyState >= 1) va(); else { v.addEventListener("loadedmetadata", va, { once: true }); v.preload = "auto"; v.load(); }
});
async function deplace(i, j, max, pendant, depuis) { // de l'étape i (ou de l'instant depuis, dans le film) à l'étape j, en max secondes au plus
  const avant = j > i, v = $(avant ? "filmA" : "filmR"), t0 = depuis ?? (avant ? DEPART[i] : DUREE - DEPART[i]), t1 = avant ? DEPART[j] : DUREE - DEPART[j];
  const but = fichier(ETAPES[j].carte), pret = charge(but), vite = Math.min(16, Math.max(1, (t1 - t0) / max));
  let joue = !calme.matches && i !== j && await Promise.race([cale(v, t0), dodo(3000).then(() => false)]);
  if (joue) { v.playbackRate = vite; joue = await v.play().then(() => true, () => false); }
  $("carte").classList.add("voyage"); pendant && pendant(joue ? (t1 - t0) / vite : calme.matches ? 0 : .9);
  if (joue) { v.classList.add("on");
    await jusque(v, t1);
    v.pause(); await pret; $("c1").src = but; await $("c1").decode().catch(() => {}); v.classList.remove("on");
  } else { await pret; const B = $("c2"); B.src = but; await B.decode().catch(() => {});
    if (!calme.matches) { B.style.transition = "opacity .8s"; B.style.opacity = 1; await dodo(850); }
    $("c1").src = but; await $("c1").decode().catch(() => {}); B.style.transition = ""; B.style.opacity = 0; }
  $("carte").classList.remove("voyage");
}

/* Mode classique : la période demandée n'est pas encore ouverte */
function fermee(i) {
  const k = limite(), e = ETAPES[k], ici = etat.i === k, reste = etat.quiz.includes(e.id) ? "l'énigme" : etat.enigmes.includes(e.id) ? "le petit quiz" : "le petit quiz et l'énigme";
  fenetre(`<h2>${ETAPES[i].nom}, période fermée</h2><p>En mode classique, les périodes s'ouvrent une par une. Il te reste à réussir <strong>${reste}</strong> de cette étape : ${nomPer(e)}.</p><div class="pied"><button class="btn" id="go">${ici ? (etat.quiz.includes(e.id) ? "Ouvrir l'énigme" : "Commencer le petit quiz") : "Aller à : " + e.nom}</button><button class="btn blanc" id="fin">Retour à la carte</button></div>`, true);
  $("go").onclick = () => ici ? epreuve(e) : voyage(k); $("fin").onclick = () => dlg.close();
}
const epreuve = e => etat.quiz.includes(e.id) || !classique() ? enigme(e) : $("quiz").onclick();      // ce qu'il reste à réussir pour avancer
async function voyage(i) {
  if (enRoute) return; if (classique() && !ouvert(i)) return fermee(i);
  const de = auPresent ? ETAPES.length - 1 : etat.i, fini = per(ETAPES[de].periode).a, debut = per(ETAPES[i].periode).de, v = $("filmA");
  /* En avançant, on s'arrête à chaque extinction traversée, sauf en mode exploration ; après = celle où l'on est déjà arrêté */
  const apres = arret !== null && debut <= CRISES[crise].date ? crise : -1, t0 = apres < 0 ? undefined : tempsDe(EXTINCTIONS[apres].age);
  const k = etat.mode === "exploration" ? -1 : CRISES.findIndex((c, n) => n > apres && fini >= c.date && debut <= c.date);
  quitteCrise(apres >= 0); enRoute = true; dlg.open && dlg.close(); auPresent = false; bloque(true);
  if (k < 0) { await deplace(de, i, 6, null, t0); enRoute = false; return arrive(i); }
  const d = t0 ?? DEPART[de], t1 = tempsDe(EXTINCTIONS[k].age);
  if (t1 > d + .05 && !calme.matches && await Promise.race([cale(v, d), dodo(3000).then(() => false)])) {
    v.playbackRate = Math.max(1, (t1 - d) / 6);
    if (await v.play().then(() => true, () => false)) { $("carte").classList.add("voyage"); v.classList.add("on"); await jusque(v, t1); v.pause(); $("carte").classList.remove("voyage"); } }
  enRoute = false; extinction(k, i);
}
const bloque = b => ["recule", "avance", "present", "contours", "quiz"].forEach(x => { $(x).disabled = b; });

function arrive(i) {
  etat.i = i; etat.max = Math.max(etat.max, i); ajoute("passe", i); garde(); auPresent = fouilles = false; bloque(false);
  const e = ETAPES[i], p = per(e.periode); teinte(e);
  $("ere").textContent = e.final ? "Fin du voyage" : p.ere;
  $("periode").innerHTML = e.nom + (e.precision ? ` <small>${e.precision}</small>` : "");
  $("date").textContent = dateTxt(e.carte); curseur(Math.max(e.carte, p.a));     // la carte de −65 Ma illustre la fin du Crétacé (−66 Ma)
  $("c1").src = fichier(e.carte); $("c1").alt = `Planisphère : position des continents, ${dateTxt(e.carte)}`; $("c2").style.opacity = 0;
  $("monde").textContent = e.monde;
  const av = ETAPES[i - 1], ap = ETAPES[i + 1];
  $("recule").hidden = !av; $("avance").hidden = !ap && !e.final;
  if (av) $("recule").innerHTML = `<i class="ic ic-gauche"></i><span><small>Reculer dans le temps</small>${av.nom}, ${dateTxt(av.carte)}</span>`;
  if (e.final) $("avance").innerHTML = `<span><small>Dernière énigme</small>Le mot mystère</span><i class="ic ic-droite"></i>`;
  $("present").hidden = $("contours").hidden = $("quiz").hidden = !!e.final;
  $("present").setAttribute("aria-pressed", false); $("present").lastElementChild.textContent = "Et aujourd'hui ?";
  $("contours").disabled = e.carte > 300; $("contours").title = e.carte > 300 ? "Disponible à partir de −300 Ma" : "";
  document.querySelectorAll(".bandes button").forEach(b => {
    b.classList.toggle("ici", b.dataset.p === e.periode); });
  marqueurs(); majTraits(); majInfos();
  if (!e.final) setTimeout(() => import("./3d/milieux3d.js").then(m => m.precharge(e.id)).catch(() => {}), 1500);     // la vitrine se charge en avance
}
const L_ = p => ETAPES.some((e, k) => e.periode === p && ouvert(k));
function majInfos() {
  const e = ETAPES[etat.i], n = Object.keys(ESPECES).length;
  $("compte").textContent = `${etat.vus.length}/${n}`;
  $("quiz").firstElementChild.className = "ic ic-" + (etat.quiz.includes(e.id) ? "valide" : "quiz");
  /* Le bouton pour avancer : en mode classique, il dit d'abord ce qu'il reste à réussir */
  const ap = ETAPES[etat.i + 1], reste = classique() && !reussie(e) && [!etat.quiz.includes(e.id) && "petit quiz", !etat.enigmes.includes(e.id) && "énigme"].filter(Boolean).join(" et ");
  if (ap) $("avance").innerHTML = reste ? `<span><small>Pour ouvrir : ${ap.nom}</small>${reste[0].toUpperCase() + reste.slice(1)}</span><i class="ic ic-cadenas"></i>` : `<span><small>Avancer dans le temps</small>${ap.nom}${ap.carte ? ", " + dateTxt(ap.carte) : ""}</span><i class="ic ic-droite"></i>`;
  /* Sur la frise : un trait qui avance avec les espèces vues, une coche quand l'énigme est résolue */
  document.querySelectorAll(".bandes button").forEach(b => { const E = ETAPES.filter(x => x.periode === b.dataset.p && !x.final), l = E.flatMap(especesDe), v = l.filter(x => etat.vus.includes(x)).length, ok = E.some(x => ENIGMES[x.id]) && E.every(x => !ENIGMES[x.id] || etat.enigmes.includes(x.id)), s = v > 1 ? "s" : "";
    const f = classique() && !L_(b.dataset.p); b.classList.toggle("ferme", !L_(b.dataset.p));
    b.classList.toggle("resolu", ok); b.title = f ? `${per(b.dataset.p).nom} : période fermée. Réussis d'abord les quiz et les énigmes des périodes d'avant` : `${per(b.dataset.p).nom} : ${v} espèce${s} vue${s} sur ${l.length}${ok ? ", énigme résolue" : ""}. Clique pour y aller`; });
  $("progres").innerHTML = cases(); $("progres").setAttribute("aria-label", `Lettres gagnées : ${etat.enigmes.length} sur ${Object.keys(ENIGMES).length}`);
  document.querySelectorAll(".site").forEach(b => b.classList.toggle("vu", b.dataset.x[0] === "@" ? etat.sites.includes(b.dataset.x) : GISEMENTS[b.dataset.x].especes.every(x => etat.vus.includes(x))));
}
/* ---------- Le globe : les mêmes cartes, enroulées sur une sphère ---------- */
let rond = null, G3;
const fin = g => GEO.fin[g] || GEO.fin[GISEMENTS[g].especes[0]];      // le point d'un gisement sur la carte finale
const reperes = () => { const e = ETAPES[etat.i];
  return [...document.querySelectorAll("#points [data-x]")].map(el => { const x = el.dataset.x; if (e.final) return { el, px: fin(x), point: true };
    const g = lieuDe(x), s = GEO.sites[g]; return { el, px: auPresent ? s.a : s.p, eco: x[0] === "@", groupe: g }; }); };
async function bascule(b) {
  if (b && !rond) { try { G3 ||= await import("./3d/globe3d.js"); $("carte").classList.add("rond");
      rond = G3.globe($("carte"), { images: () => [$("filmA"), $("filmR")].find(v => v.classList.contains("on")) || $("c1"), trait: () => traits && $("trait"), points: $("points"), fils: $("fils"), revers: $("revers"), dit: l => { $("lecture").textContent = l === null ? "" : `Sous le curseur : ${latTxt(l)}`; } }); rond.poser(crise !== null ? causes() : reperes()); }
    catch (err) { console.warn("Globe indisponible :", err); $("carte").classList.remove("rond"); rond = null; $("vglobe").disabled = true; } }
  else if (!b && rond) { rond.ferme(); rond = null; $("carte").classList.remove("rond"); $("fils").setAttribute("viewBox", "0 0 1200 600"); if (crise !== null) extinction(crise, arret); else { marqueurs(); majInfos(); } }
  $("vglobe").setAttribute("aria-pressed", !!rond); $("vplat").setAttribute("aria-pressed", !rond); $("centre").hidden = !rond;
  if (etat.plat !== !rond) { etat.plat = !rond; garde(); }      // le choix est gardé pour la prochaine visite
}
$("vglobe").onclick = () => bascule(true); $("vplat").onclick = () => bascule(false); $("centre").onclick = () => rond && rond.centre();
/* Carte ancienne : un repère vert par écosystème (@vitrine). « Et aujourd'hui ? » : un repère par gisement */
let fouilles = false;
const reperesDe = e => fouilles ? e.gisements : e.vitrines.map(v => "@" + v.id);
const lieuDe = x => x[0] === "@" ? VUES[x.slice(1)].v.lieu : x;
const nomDe = x => x[0] === "@" ? VUES[x.slice(1)].v.nom : GISEMENTS[x].pays.replace(/ \(.*/, "");
const imageDe = x => x[0] === "@" ? `milieux/v-${x.slice(1)}.webp` : vignette(GISEMENTS[x].especes[0]);
const montreRepere = x => x[0] === "@" ? ecosysteme(x.slice(1)) : gisement(x);
/* À plat : chaque image essaie les places autour de son point et garde la meilleure : près de lui, sans toucher une autre image, cacher un point ni croiser un fil */
function places() {
  const L = reperesDe(ETAPES[etat.i]), eco = !fouilles, h = eco ? 176 : 116, l = L.map(x => Math.max(eco ? 150 : 124, nomDe(x).length * 12 + 10));
  const Q = L.map(x => { const s = GEO.sites[lieuDe(x)]; return auPresent ? s.a : s.p; }), B = [], cote = (a, b, c) => Math.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]));
  const croise = (a, b, c, d) => cote(a, b, c) !== cote(a, b, d) && cote(c, d, a) !== cote(c, d, b), dans = (b, i, p, m = 10) => Math.abs(b[0] - p[0]) < l[i] / 2 + m && Math.abs(b[1] - p[1]) < h / 2 + m;
  const choix = Q.map((q, i) => { const C = []; for (let r = 0; r < 5; r++) for (let k = 0; k < 24; k++) { const a = k / 12 * Math.PI, c = Math.cos(a), t = Math.sin(a), d = Math.min((l[i] / 2) / Math.abs(c), (h / 2) / Math.abs(t)) + 14 + r * 26, b = [q[0] + c * d, q[1] + t * d];
    if (b[0] > l[i] / 2 && b[0] < 1200 - l[i] / 2 && b[1] > h / 2 + 4 && b[1] < 596 - h / 2) C.push({ b, prix: d + 40 * t + 150 * Math.max(0, Math.hypot((b[0] - 600) / 600, (b[1] - 300) / 300) - .8) }); } return C; });
  const gene = (i, b) => Q.reduce((s, q, j) => { if (j === i) return s; const o = B[j]; if (dans(b, i, q)) s += 300; if (!o) return s;
    if (Math.abs(b[0] - o[0]) < (l[i] + l[j]) / 2 + 6 && Math.abs(b[1] - o[1]) < h + 6) s += 3000; if (dans(o, j, Q[i])) s += 300; return croise(Q[i], b, q, o) ? s + 400 : s; }, 0);
  for (let t = 0; t < 8; t++) Q.forEach((q, i) => { let m = 1e9; for (const c of choix[i]) { const p = c.prix + gene(i, c.b); if (p < m) { m = p; B[i] = c.b; } } });
  return Object.fromEntries(L.map((x, i) => [x, { b: B[i], q: Q[i] }]));
}
function fils() { if (rond) return; const P = Object.entries(places());
  $("fils").innerHTML = P.map(([, { q, b }]) => `<line x1="${b[0]}" y1="${b[1]}" x2="${q[0]}" y2="${q[1]}"/>`).join("") + P.map(([x, { q }]) => `<circle cx="${q[0]}" cy="${q[1]}" r="8"${x[0] === "@" ? ' class="eco"' : ""}/>`).join(""); }
function marqueurs() {
  const e = ETAPES[etat.i], z = $("points");
  if (e.final) {
    $("fils").innerHTML = ""; $("liste").innerHTML = "";
    z.innerHTML = Object.keys(GISEMENTS).map(x => { const G = GISEMENTS[x], s = fin(x), p = per(etapeDe(x).periode), t = `${G.nom}, ${G.pays} (${p.nom})`; return `<button class="point" data-x="${x}" title="${t}" aria-label="${t}" style="left:${s[0] / 12}%;top:${s[1] / 6}%;background:${p.couleur}"></button>`; }).join("");
  } else {
    const V = reperesDe(e), P = places();
    z.innerHTML = V.map(x => { const { b } = P[x]; return `<button class="site${x[0] === "@" ? " eco" : ""}" data-x="${x}" style="left:${b[0] / 12}%;top:${b[1] / 6}%"><img src="${imageDe(x)}" alt=""><span>${nomDe(x)}</span></button>`; }).join("");
    $("liste").innerHTML = V.map(x => `<button class="${x[0] === "@" ? "eco" : ""}" data-x="${x}"><img src="${imageDe(x)}" alt="">${nomDe(x)}</button>`).join("");
    fils();
  }
  rond && rond.poser(reperes());
  document.querySelectorAll("#points [data-x],#liste [data-x]").forEach(b => b.onclick = () => montreRepere(b.dataset.x));
}
$("contours").onclick = () => { traits = !traits; $("contours").setAttribute("aria-pressed", traits); majTraits(); };
$("present").onclick = async () => {
  if (enRoute) return; enRoute = true; bloque(true);
  const e = ETAPES[etat.i], vers = !auPresent;
  $("fils").style.opacity = 0;
  const fin = ETAPES.length - 1; if (vers) { fouilles = true; marqueurs(); }      // les gisements prennent leur place ancienne, puis voyagent
  auPresent = vers;
  await deplace(vers ? etat.i : fin, vers ? fin : etat.i, 4.5, d => {
    if (rond) { $("carte").classList.add("suivi"); return rond.poser(reperes(), d); }
    $("points").style.setProperty("--d", d + "s"); $("carte").classList.add("suivi");     // les vignettes suivent les continents
    const P = places(); document.querySelectorAll(".site").forEach(b => { const q = P[b.dataset.x].b; b.style.left = q[0] / 12 + "%"; b.style.top = q[1] / 6 + "%"; }); });
  await dodo(calme.matches ? 0 : 150); $("carte").classList.remove("suivi");
  if (!vers) { fouilles = false; marqueurs(); }
  enRoute = false; bloque(false); $("contours").disabled = !vers && e.carte > 300;
  fils(); majInfos(); $("fils").style.opacity = ""; majTraits();
  $("present").setAttribute("aria-pressed", vers); $("present").lastElementChild.textContent = vers ? "Retour à " + dateTxt(e.carte) : "Et aujourd'hui ?";
  $("date").textContent = vers ? "Aujourd'hui" : dateTxt(e.carte); curseur(vers ? 0 : e.carte);
  $("monde").textContent = vers ? "Voici où l'on trouve les fossiles aujourd'hui. Clique sur un lieu pour ouvrir leurs fiches." : e.monde;
};
$("recule").onclick = () => voyage(etat.i - 1);
$("avance").onclick = () => { const e = ETAPES[etat.i]; if (e.final) return final(); prof() || (classique() ? reussie(e) : etat.enigmes.includes(e.id)) ? voyage(etat.i + 1) : epreuve(e); };

/* ---------- Fiches : espèce et écosystème ---------- */
/* L'animal (vue à plat de notre modèle 3D) à côté d'un humain, ou d'une main s'il est petit, sur une règle graduée. MESURES : largeur et hauteur de la vue, en mètres.
   AVEC_HUMAIN : moins d'un mètre, mais comparés à l'humain entier (choix de Damien) */
const AVEC_HUMAIN = ["actinodon", "meganeura", "seymouria", "mesosaurus", "archaeopteryx", "compsognathus"];
const HUMAIN = { m: MESURES.humain, nom: "1,75 m" }, MAIN = { m: MESURES.main, nom: "main : 18 cm" };
function echelle(x) {
  const E = ESPECES[x], m = MESURES[x], haut = E.sens === "haut";
  if (!m && E.max == null) return `<p>${E.taille[0].toUpperCase() + E.taille.slice(1)}</p>`;
  const [w, h, vue] = m || (haut ? [E.max * .35, E.max] : [E.max, E.max * .2]), petit = Math.max(w, h) < .95 && !AVEC_HUMAIN.includes(x), R = petit ? MAIN : HUMAIN, q = petit ? "main" : "humain";
  const vu = Math.min(R.m[1], petit ? Math.max(h * 1.15, w * 2.2, .06) : 9), H = Math.max(h, vu), k = Math.min((haut ? 380 : 405) / (R.m[0] + w * 1.1), 190 / H), sol = 14 + H * k, lr = R.m[0] * k;      // un très petit animal : on ne montre que le haut de la main
  const x0 = 12 + lr + Math.max(14, w * k * .08) + (haut ? 48 : 0), L = haut ? h : w, pas = [.001, .002, .005, .01, .02, .05, .1, .2, .5, 1, 2, 5, 10].find(p => p * k >= 11) || 20, n = Math.ceil(L / pas - .15), tous = pas * k >= 30 ? 1 : pas * k >= 15 ? 2 : 5;
  const cm = n * pas < 1, ecrit = i => String(+(i * pas * (cm ? 100 : 1)).toFixed(2)).replace(".", ",");
  let r = ""; for (let i = 0; i <= n; i++) { const g = i % tous === 0, d = i * pas * k, t = ecrit(i) + (i + tous > n ? (cm ? " cm" : " m") : "");
    r += haut ? `<path d="M${x0 - 10} ${sol - d}h${g ? -9 : -5}"/>` + (g ? `<text x="${x0 - 22}" y="${sol - d + 4}" text-anchor="end">${t}</text>` : "") : `<path d="M${x0 + d} ${sol + 8}v${g ? 9 : 5}"/>` + (g ? `<text x="${x0 + d}" y="${sol + 31}" text-anchor="middle">${t}</text>` : ""); }
  r = haut ? `<path d="M${x0 - 10} ${sol}V${sol - n * pas * k}"/>` + r : `<path d="M${x0} ${sol + 8}h${n * pas * k}"/>` + r;
  const W = x0 + Math.max(w, haut ? 0 : n * pas) * k + 26, id = "coupe-" + x, ch = R.m[1] * k;
  return `<svg class="mesure" viewBox="0 0 ${Math.round(W)} ${Math.round(sol + 40)}" role="img" aria-label="${E.nom}, ${E.taille}, à côté ${petit ? "d'une main de 18 cm" : "d'un humain de 1,75 m"}"><clipPath id="${id}"><path d="M0 0H${W}V${sol}H0z"/></clipPath>
    <image class="gabarit" clip-path="url(#${id})" href="especes/${q}-m.webp" x="12" y="${sol - (petit ? vu * k : ch)}" width="${lr}" height="${ch}"/>${m ? `<image href="especes/${x}-m.webp" x="${x0}" y="${sol - h * k}" width="${w * k}" height="${h * k}"/>` : `<rect x="${x0}" y="${sol - h * k}" width="${w * k}" height="${h * k}" rx="4" fill="var(--p)"/>`}
    <path class="sol" d="M4 ${sol}H${W - 4}"/><g class="regle">${r}</g><text x="${12 + lr / 2}" y="${sol + 20}" text-anchor="middle">${R.nom}</text></svg>`;
}
/* La comparaison de taille ; i : sa place dans la loupe, après les images */
const mesure = (x, i, rang = "") => { const E = ESPECES[x], m = MESURES[x], h = echelle(x);
  return `<figure>${h[1] === "p" ? `<div class="cadre">${h}</div>` : `<button class="cadre" data-loupe="${x}" data-i="${i}" aria-label="Agrandir : comparaison de taille, ${E.nom}">${h}</button>`}<figcaption><strong>${E.max == null ? (/ kg/.test(E.taille) ? "Masse : " + E.taille : "Taille") : E.taille}</strong>${rang}${m ? `<br>${m[2] === "dessin" ? "Dessin" : "Modèle 3D"} à l'échelle${m[2] === "dessus" ? ", vu de dessus" : ""}` : ""}</figcaption></figure>`; };
/* Une bande d'images que l'on fait défiler : dans la fiche (petite) ou en grand (loupe, avec la comparaison de taille à la fin) */
const diapos = (x, l, i0 = 0, fin = "", n = l.length + !!fin) => `<div class="galerie"><div class="bande">${l.map(([k, g, cr, page], i) => `<figure><button class="cadre" data-loupe="${x}" data-i="${i0 + i}" aria-label="Agrandir : ${g}, ${ESPECES[x].nom}"><img src="especes/${x}-${k}.webp" alt="${g}, ${ESPECES[x].nom}" loading="lazy"></button><figcaption><strong>${g}</strong>${n > 1 ? ` <span class="rang">${i + 1} sur ${n}</span>` : ""}<br>${cr}${page ? ` <a href="${page}" target="_blank" rel="noopener">Source</a>` : ""}</figcaption></figure>`).join("")}${fin}</div>${n > 1 ? `<button class="defile" data-d="-1" aria-label="Image précédente"><i class="ic ic-gauche"></i></button><button class="defile" data-d="1" aria-label="Image suivante"><i class="ic ic-droite"></i></button>` : ""}</div>`;
const defile = (g, d, net) => { const b = g.querySelector(".bande"), n = b.children.length, i = Math.round(b.scrollLeft / b.clientWidth); b.scrollTo({ left: (i + d + n) % n * b.clientWidth, behavior: net || calme.matches ? "instant" : "smooth" }); };
const loupe = $("loupe");
document.addEventListener("click", e => {
  const f = e.target.closest(".defile"), c = e.target.closest("[data-loupe]");
  if (f) defile(f.closest(".galerie"), +f.dataset.d);
  else if (c && !loupe.open) { const x = c.dataset.loupe, L = [...imagesDe(x, "f"), ...imagesDe(x, "r")], n = L.length + 1; $("corpsLoupe").innerHTML = diapos(x, L, 0, mesure(x, L.length, ` <span class="rang">${n} sur ${n}</span>`)); loupe.showModal(); defile($("corpsLoupe").firstElementChild, +c.dataset.i, true); }
});
$("fermerLoupe").onclick = () => loupe.close();
loupe.addEventListener("keydown", e => { const d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (d) { e.preventDefault(); defile($("corpsLoupe").firstElementChild, d); } });
const teinte = e => { const p = per(e.periode), r = document.documentElement.style; r.setProperty("--p", p.couleur); r.setProperty("--pt", surP(p)); r.setProperty("--pc", lisible(p.couleur)); };
/* La couleur officielle de la période, éclaircie seulement si le texte devenait illisible sur le fond sombre (4,5:1) */
const lisible = h => { const L = c => [.2126, .7152, .0722].reduce((s, k, i) => { const x = c[i] / 255; return s + k * (x <= .04045 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4); }, 0); let c = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  for (let i = 0; i < 40 && (L(c) + .05) / .072 < 4.5; i++) c = c.map(x => x + (255 - x) * .06); return `rgb(${c.map(Math.round)})`; };
const nomPer = e => `<span class="per" style="--pc:${lisible(per(e.periode).couleur)}">${e.nom}${e.precision ? ", " + e.precision : ""}</span>`;
/* Le contenu d'une fiche : fossile, reconstitution, taille, texte, lieu */
function feuille(x) {
  const E = ESPECES[x], g = LIEU[x], G = GISEMENTS[g], s = GEO.sites[g], e = etapeDe(g); ajoute("vus", x);
  const F = imagesDe(x, "f"), R = imagesDe(x, "r"), vide = t => `<figure><div class="cadre"><p>${t}</p></div></figure>`;
  return `<div class="fiche"><header><h2>${E.nom}</h2><em>${E.sci}</em><span class="age">${E.age}</span></header><div class="trio">${F.length ? diapos(x, F) : vide("Aucune photo libre de droits de ce fossile")}${R.length ? diapos(x, R, F.length) : vide("Reconstitution bientôt disponible")}${mesure(x, F.length + R.length)}</div><p class="txt">${E.txt}</p></div>
    <div class="lieu"><div><h3>Son milieu de vie</h3><p>${G.milieu}</p></div><div><h3>Où l'a-t-on trouvé ?</h3><p>${G.nom}</p><div class="ou"><p>Aujourd'hui<b>${G.pays}</b>${latTxt(Math.round(s.lat))}</p><p>Sur la carte, ${dateTxt(e.carte)}<b>${latTxt(s.latp)}</b></p></div></div></div>`;
}
const album = l => `<div class="album">${l.map(x => `<button data-x="${x}"><img src="${vignette(x)}" alt="">${ESPECES[x].nom}</button>`).join("")}</div>`;
const brancheAlbum = () => corps.querySelectorAll(".album [data-x]").forEach(b => { b.onclick = () => espece(b.dataset.x); });
/* Un gisement : ses fossiles, ou directement la fiche s'il n'y en a qu'un */
function gisement(g) {
  const G = GISEMENTS[g]; if (G.especes.length === 1) return espece(G.especes[0]);
  teinte(etapeDe(g)); fenetre(`<div class="fouille"><h2>${G.nom}</h2><p>${G.pays}</p><h3>Fossiles trouvés ici</h3>${album(G.especes)}<h3>Leur milieu de vie</h3><p>${G.milieu}</p></div>`); brancheAlbum();
}
function espece(x) {
  const E = ESPECES[x], g = LIEU[x], e = etapeDe(g); teinte(e);
  const dedans = e.vitrines.find(v => VITRINES[v.id]?.includes(x)), v = dedans || e.vitrines.find(v => v.lieu === g), voisins = GISEMENTS[g].especes.length > 1;
  fenetre(feuille(x) + `
    <div class="pied"><button class="btn" id="vers3d" ${v ? "" : "hidden"}>${dedans && !lente ? "Voir l'animal dans son milieu" : "Voir l'écosystème de l'époque"}</button>${voisins ? `<button class="btn blanc" id="versLieu">Les autres fossiles de ce lieu</button>` : ""}</div>`);
  if (voisins) $("versLieu").onclick = () => gisement(g);
  $("vers3d").onclick = () => ecosysteme(v.id, x);
}
/* Vitrine en 3D : l'écosystème entier en plein écran, un clic sur un animal ouvre son cartel.
   Sans vitrine pour cette période, ou sans 3D sur l'ordinateur, on garde l'illustration. */
const VITRINES = { cam: ["anomalocaris", "opabinia", "hallucigenia", "pikaia", "trilobite", "gogia"] };
/* Qui mange qui : seulement ce que disent déjà les fiches de contenu.js */
const LIENS = { cr2: { mange: [["trex", "triceratops"]], plantes: ["triceratops", "ankylosaurus"], texte: "Certains os de Triceratops portent des traces de dents de T. rex : il en mangeait. Triceratops et Ankylosaurus sont des herbivores : ils mangent des plantes." },
  hitan: { mange: [["basilosaurus", "dorudon"]], plantes: [], texte: "Des os de jeunes Dorudon portent des traces de dents de Basilosaurus : il en mangeait. Basilosaurus mangeait aussi des poissons." } };
/* Les animaux des autres vitrines sont lus dans leur fichier 3d/vitrines/<vitrine>.js */
const animaux = async id => VITRINES[id] ||= Object.keys((await import(`./3d/vitrines/${id}.js`)).milieu.animaux);
Object.keys(VUES).forEach(id => animaux(id).catch(() => {}));
const SUPPOSES = ["qianodus", "ozarkodina", "iowagnathus"];      // connus par leurs dents ou les pièces de leur bouche : le corps du modèle est supposé
/* Depuis une vitrine, la fiche s'ouvre par-dessus : la vitrine reste en place derrière */
const fossile = $("fossile");
function surVitrine(x) {
  $("corpsFossile").innerHTML = feuille(x) + `<div class="pied"><button class="btn" id="retourVitrine">Retour à la vitrine</button></div>`;
  $("retourVitrine").onclick = () => fossile.close(); fossile.showModal(); fossile.scrollTop = 0;
}
$("fermerFossile").onclick = () => fossile.close();
fossile.addEventListener("click", e => { if (e.target === fossile) fossile.close(); });
let vitrine3d = null, choisi = "", lente = false;   // lente : cet appareil ne suit pas en 3D, on montre les images
/* Pendant le chargement, le logo du jeu (icone.svg) se complète : les sept loges de la coquille, puis le D et sa patte */
let logo = ""; fetch("icone.svg").then(r => r.ok ? r.text() : "").then(t => { const [coquille, d, patte] = [...t.matchAll(/ d="([^"]+)"/g)].map(m => m[1]); if (patte) logo = `<svg viewBox="12 8 236 240" aria-hidden="true">${coquille.match(/M[^Z]+Z/g).map(p => `<path class="loge" d="${p}"/>`).join("")}<g class="loge d"><path d="${d}"/><path d="${patte}"/></g></svg>`; }).catch(() => {});
const complete = p => { const L = corps.querySelectorAll("#montage .loge"); L.forEach((l, i) => l.classList.toggle("on", p * L.length > i + .01)); };
/* Échap revient d'abord à la vue d'ensemble, puis ferme */
dlg.addEventListener("cancel", e => { if (vitrine3d && choisi) { e.preventDefault(); corps.querySelector('.bornes [data-v=""]').click(); } });
dlg.addEventListener("close", () => { if (vitrine3d) { vitrine3d.ferme(); vitrine3d = null; } });
async function vitrine(e, debut, seul, site) {      // seul : un animal sur son socle, sans son milieu ; site : l'identifiant de la vitrine
  teinte(e);
  const V = VUES[site]?.v, G = GISEMENTS[V?.lieu], C = e.ecosysteme, B = seul ? [debut] : await animaux(site);
  const M = seul ? {} : site !== e.id ? { "@milieu": ["Le milieu", G.milieu] } : { "@climat": ["Climat", C.climat], "@mer": ["Dans l'eau", C.mer], "@terre": ["Sur terre", C.terre] };
  const Lk = !seul && LIENS[site]; if (Lk) M["@liens"] = ["Qui mange qui ?", Lk.texte];
  fenetre(`<div class="vitrine"><div class="verre" id="verre"></div>
    <header><h2>${nomPer(e)}</h2><p>${seul ? "Modèle seul, sans son milieu" : V.titre + (site === e.id ? ", " + dateTxt(e.carte).replace("−", "il y a ") : "")}</p>${V?.note && !seul ? `<p class="note">${V.note}</p>` : ""}</header>
    <div class="montage" id="montage">${logo}<p role="status">On installe la vitrine</p></div>
    <aside class="cartel3d" id="cartel" aria-live="polite" hidden></aside>
    <div class="zoom3d" id="zoom" role="group" aria-label="Zoom" hidden><button class="btn blanc" data-z="10" aria-label="S'approcher" title="S'approcher">+</button><div><input type="range" id="reglage" min="0" max="100" aria-label="Zoom"></div><button class="btn blanc" data-z="-10" aria-label="S'éloigner" title="S'éloigner">−</button></div>
    <nav class="bornes" aria-label="Que veux-tu voir ?"><button class="btn blanc" data-v="" aria-pressed="true"><i class="ic ic-milieu"></i>Tout voir</button>${B.map(x => `<button class="btn blanc" data-v="${x}">${ESPECES[x].nom}</button>`).join("")}<span></span>${Object.keys(M).map(k => `<button class="btn discret" data-v="${k}">${M[k][0]}</button>`).join("")}</nav></div>`);
  const boite = $("verre"), cartel = $("cartel"), aPlat = () => seul ? espece(debut) : ecosysteme(site, debut, true);
  const choisit = v => {
    corps.querySelectorAll("[data-v]").forEach(b => b.setAttribute("aria-pressed", b.dataset.v === v));
    vitrine3d && vitrine3d.vise(v); vitrine3d && vitrine3d.liens(v === "@liens" ? Lk : null); choisi = v; cartel.hidden = !v; $("zoom").hidden = !v || !!M[v]; if (!v) return;
    if (M[v]) cartel.innerHTML = `<details open><summary><h3>${M[v][0]}</h3></summary><p>${M[v][1]}</p></details>`;
    else { const E = ESPECES[v]; ajoute("vus", v);
      cartel.innerHTML = `<details open><summary><h3>${E.nom}</h3></summary>${E.sci === E.nom ? "" : `<em>${E.sci}</em>`}<p class="mesures"><span class="etiquette p">${E.age}</span><span class="etiquette">${E.taille}</span></p><p>${E.txt}</p><button class="btn blanc" id="versFiche">Voir la fiche</button><small>Garde le clic enfoncé pour tourner autour. Clique à côté pour revenir. ${SUPPOSES.includes(v) ? "Modèle 3D : corps supposé, d'après des animaux voisins." : "Modèle 3D fait d'après les fossiles, couleurs supposées."}</small></details>`;
      $("versFiche").onclick = () => surVitrine(v); }
    cartel.insertAdjacentHTML("afterbegin", `<button class="clore" aria-label="Fermer cette fiche"><i class="ic ic-fermer"></i></button>`); cartel.scrollTop = 0; cartel.firstElementChild.onclick = () => { choisit(""); corps.querySelector('.bornes [data-v=""]').focus(); };
  };
  corps.querySelectorAll("[data-v]").forEach(b => b.onclick = () => choisit(b.dataset.v));
  const reglage = $("reglage"); reglage.oninput = () => vitrine3d?.zoome(+reglage.value);
  corps.querySelectorAll("[data-z]").forEach(b => b.onclick = () => { reglage.value = +reglage.value + +b.dataset.z; reglage.oninput(); });
  try {
    const { ouvre } = await import("./3d/milieux3d.js");
    const v = await ouvre(boite, seul ? "@" + debut : site, { noms: Object.fromEntries(B.map(x => [x, ESPECES[x].nom])), couleur: per(e.periode).couleur, choisit, avance: complete, zoom: z => { reglage.value = z; },
      lent: () => { lente = true; if (!boite.isConnected || !dlg.open) return; fossile.close(); vitrine3d?.ferme(); vitrine3d = null; aPlat(); } });
    if (!boite.isConnected || !dlg.open) return v.ferme();         // fenêtre refermée pendant le chargement
    vitrine3d = v; complete(1); const M3 = $("montage"); M3.classList.add("fini"); setTimeout(() => M3.remove(), calme.matches ? 0 : 700); choisit(B.includes(debut) ? debut : "");
  } catch (err) { console.warn("Vitrine 3D indisponible :", err); lente ||= /WebGL/.test(err); if (boite.isConnected && dlg.open) aPlat(); }
}
async function ecosysteme(id, retour, plat) {
  const { v, e } = VUES[id], C = e.ecosysteme, G = GISEMENTS[v.lieu], tout = id === e.id; teinte(e); ajoute("sites", "@" + id);
  if (await animaux(id).catch(() => null) && !plat && !lente) { if (dlg.open && vitrine3d) return; return vitrine(e, retour, false, id); }
  const betes = VITRINES[id] || G.especes, peinte = tout && C.image;
  fenetre(`<h2>${nomPer(e)} : ${v.titre}</h2>
    <figure class="paysage"><img src="${peinte || `milieux/v-${id}.webp`}" alt="Paysage reconstitué : ${v.titre}"><figcaption>${peinte ? C.credit : "Reconstitution en 3D faite pour ce site, couleurs supposées"}</figcaption></figure>
    <h3>Les animaux de cet écosystème</h3>${album(betes)}
    <div class="contexte">${tout ? `<div><h3>Climat</h3><p>${C.climat}</p></div><div><h3>Dans l'eau</h3><p>${C.mer}</p></div><div><h3>Sur terre</h3><p>${C.terre}</p></div>` : `<div><h3>Le milieu</h3><p>${G.milieu}</p></div>`}</div>
    ${retour ? `<div class="pied"><button class="btn blanc" id="rev">Revenir à ${ESPECES[retour].nom}</button></div>` : ""}`);
  brancheAlbum(); if (retour) $("rev").onclick = () => espece(retour);
}
dlg.addEventListener("close", () => { if (enRoute || $("jeu").hidden) return; teinte(ETAPES[etat.i]); if (crise !== null) document.documentElement.style.setProperty("--pc", "var(--alerte)"); });

/* ---------- Carnet ---------- */
const cases = () => Object.entries(ENIGMES).map(([k, e]) => etat.enigmes.includes(k) ? `<span>${e.lettre}</span>` : `<span class="vide" aria-label="lettre à gagner"></span>`).join("");
const lettresHtml = () => `<div class="lettres">${cases()}</div>`;
$("carnet").onclick = () => {
  fenetre(`<h2>Mon carnet de voyage</h2><h3>Lettres gagnées</h3>${lettresHtml()}<p>À la fin du voyage, remets-les dans l'ordre pour trouver le mot mystère.</p>` + ETAPES.filter(e => !e.final).map(e => {
    const l = especesDe(e);
    return `<h3>${nomPer(e)} : ${l.filter(x => etat.vus.includes(x)).length} sur ${l.length}</h3><div class="album">${l.map(x => etat.vus.includes(x) ? `<button data-x="${x}">${vignette(x) ? `<img src="${vignette(x)}" alt="">` : ""}${ESPECES[x].nom}</button>` : `<button disabled>À découvrir</button>`).join("")}</div>`; }).join(""));
  corps.querySelectorAll("[data-x]").forEach(b => b.onclick = () => espece(b.dataset.x));
};

/* ---------- Petit quiz : sans note, essais illimités ---------- */
$("quiz").onclick = () => {
  const e = ETAPES[etat.i], Q = QUIZ[e.id]; let n = 0;
  const pose = () => { const q = Q[n];
    fenetre(`<h2>${nomPer(e)} : petit quiz</h2><p>Question ${n + 1} sur ${Q.length}. Il n'y a pas de note, tu peux essayer plusieurs fois.</p><h3>${q.q}</h3><div class="rep">${q.r.map((r, i) => `<button data-i="${i}">${r}</button>`).join("")}</div><p class="retour" id="ret" role="status"></p><div class="pied" id="suite"></div>`, true);
    corps.querySelectorAll("[data-i]").forEach(b => b.onclick = () => { const ok = +b.dataset.i === q.ok, R = $("ret");
      b.className = ok ? "juste" : "essai"; R.className = "retour" + (ok ? " ok" : "");
      R.textContent = ok ? "Oui ! " + q.e : "Pas tout à fait. " + q.aide + " Essaie encore.";
      if (ok) { corps.querySelectorAll("[data-i]").forEach(x => x.disabled = true);
        $("suite").innerHTML = `<button class="btn" id="svt">${n < Q.length - 1 ? "Question suivante" : "Terminer"}</button>`; $("svt").focus();
        $("svt").onclick = () => { if (++n < Q.length) return pose(); ajoute("quiz", e.id);
          fenetre(`<h2>L'essentiel à retenir</h2><ul>${Q.map(x => `<li>${x.e}</li>`).join("")}</ul><div class="pied">${classique() && !etat.enigmes.includes(e.id) ? `<button class="btn" id="go">Continuer avec l'énigme</button><button class="btn blanc" id="fin">Retour à la carte</button>` : `<button class="btn" id="fin">Retour à la carte</button>`}</div>`, true); $("fin").onclick = () => dlg.close(); if ($("go")) $("go").onclick = () => enigme(e); }; } }); };
  pose();
};

/* ---------- Énigmes ----------
   Chaque type renvoie { html, init(), verifie() -> true ou message, solution() } */
const TYPES = {
  temps: E => ({
    html: `<div class="regle" aria-hidden="true">${PERIODES.map(p => `<span style="width:${pct(p.a) - pct(p.de)}%;background:${p.couleur};color:${surP(p)}">${p.de - p.a > 40 ? p.nom : ""}</span>`).join("")}</div><input type="range" id="rg" min="${E.min}" max="${E.max}" value="-270" aria-label="Âge en millions d'années"><p class="valeur" id="val">−270 Ma</p>`,
    init() { $("rg").oninput = () => { $("val").textContent = ($("rg").value < 0 ? "−" : "") + Math.abs($("rg").value) + " Ma"; }; },
    verifie() { const d = $("rg").value - E.reponse; return Math.abs(d) <= E.tolerance || (d > 0 ? "C'est trop récent : recule le curseur." : "C'est trop ancien : avance le curseur."); },
    solution() { $("rg").value = E.reponse; $("rg").oninput(); } }),
  taille: E => { const k = 120, sol = 230, [lm, hm] = MESURES.arthropleura, r = lm / ESPECES.arthropleura.max;      // r : le curseur règle le corps, la vue compte aussi les antennes
    const pose = (i, w, h) => { i.setAttribute("width", w * k); i.setAttribute("height", h * k); i.setAttribute("y", sol - h * k); };
    return { html: `<svg class="taille" viewBox="0 0 660 260" role="img" aria-label="Arthropleura à côté d'un humain"><path d="M0 ${sol}h660" stroke="#9C9484" stroke-width="3"/><image href="especes/humain-m.webp" x="${80 - MESURES.humain[0] * k / 2}" y="${sol - 1.75 * k}" width="${MESURES.humain[0] * k}" height="${1.75 * k}"/><text x="80" y="252" text-anchor="middle" font-size="16">1,75 m</text><image id="bete" href="especes/arthropleura-m.webp" x="150"/></svg><input type="range" id="rg" min="${E.min}" max="${E.max}" step="0.1" value="${E.depart}" aria-label="Longueur en mètres"><p class="valeur" id="val"></p>`,
      init() { $("rg").oninput = () => { const v = +$("rg").value; pose($("bete"), v * r, v * r * hm / lm); $("val").textContent = v.toFixed(1).replace(".", ",") + " m"; }; $("rg").oninput(); },
      verifie() { const v = +$("rg").value; return v < E.reponse[0] - .01 ? "Il était plus long que ça !" : v > E.reponse[1] + .01 ? "Pas si grand tout de même." : true; },
      solution() { $("rg").value = 2.3; $("rg").oninput(); } }; },
  paires: E => { const N = E.especes, d = melange(N), lie = {}; let sel = null;
    const maj = () => { corps.querySelectorAll("[data-f]").forEach(b => { b.classList.toggle("pris", sel === b.dataset.f || b.dataset.f in lie); b.querySelector(".num").textContent = b.dataset.f in lie ? N.indexOf(b.dataset.f) + 1 : ""; });
      corps.querySelectorAll("[data-r]").forEach(b => { const f = N.find(x => lie[x] === b.dataset.r); b.classList.toggle("pris", !!f); b.querySelector(".num").textContent = f ? N.indexOf(f) + 1 : ""; }); };
    return { html: `<div class="paires"><strong>Fossiles</strong><div class="tuiles">${N.map((x, i) => `<button class="tuile" data-f="${x}"><b class="num"></b><img src="especes/${x}-f.webp" alt="Fossile ${i + 1}"></button>`).join("")}</div><strong>Animaux reconstitués</strong><div class="tuiles">${d.map(i => `<button class="tuile" data-r="${N[i]}"><b class="num"></b><img src="especes/${N[i]}-${imagesDe(N[i], "r")[0][0]}.webp" alt="Reconstitution">${ESPECES[N[i]].nom}</button>`).join("")}</div></div>`,
      init() { corps.querySelectorAll("[data-f]").forEach(b => b.onclick = () => { sel = b.dataset.f; delete lie[sel]; maj(); });
        corps.querySelectorAll("[data-r]").forEach(b => b.onclick = () => { if (!sel) { sel = N.find(x => !(x in lie)); if (!sel) return; } for (const k in lie) if (lie[k] === b.dataset.r) delete lie[k]; lie[sel] = b.dataset.r; sel = null; maj(); }); },
      verifie() { if (Object.keys(lie).length < N.length) return "Associe d'abord tous les fossiles."; const faux = N.filter(x => lie[x] !== x); if (!faux.length) return true; faux.forEach(x => delete lie[x]); maj(); return `${N.length - faux.length} bonne(s) paire(s) sur ${N.length}. J'ai libéré les autres.`; },
      solution() { N.forEach(x => lie[x] = x); maj(); } }; },
  ordre: E => { const I = E.items || E.cartes, d = melange(I); let suite = [];
    const maj = () => corps.querySelectorAll("[data-o]").forEach(b => { const n = suite.indexOf(+b.dataset.o); b.classList.toggle("pris", n >= 0); b.querySelector(".num").textContent = n >= 0 ? n + 1 : ""; });
    const cadre = a => { const [x, y, w, h] = E.cadre; return `<svg viewBox="${x} ${y} ${w} ${h}" style="width:100%;height:auto" role="img" aria-label="Carte"><image href="${fichier(a)}" width="1200" height="600"/></svg>`; };
    return { html: `<div class="tuiles">${d.map(i => `<button class="tuile" data-o="${i}"><b class="num"></b>${E.items ? `<img src="especes/${I[i].img}.webp" alt="">${I[i].t}<small>${I[i].s}</small>` : cadre(I[i])}</button>`).join("")}</div>`,
      init() { corps.querySelectorAll("[data-o]").forEach(b => b.onclick = () => { const i = +b.dataset.o; suite = suite.includes(i) ? suite.filter(x => x !== i) : [...suite, i]; maj(); }); },
      verifie() { if (suite.length < I.length) return "Clique sur toutes les images, dans l'ordre."; let n = 0; while (suite[n] === n) n++; if (n === I.length) return true; suite = suite.slice(0, n); maj(); return n ? `Le début est juste (${n}). Continue à partir de là.` : "Ce n'est pas le bon départ. Recommence."; },
      solution() { suite = I.map((x, i) => i); maj(); } }; },
  tri: E => { const d = melange(E.items), c = {};
    const maj = () => corps.querySelectorAll("[data-t]").forEach(b => b.setAttribute("aria-pressed", c[b.dataset.t] === +b.dataset.v));
    return { html: `${E.image ? `<img class="vedette" src="especes/${E.image}.webp" alt="">` : ""}<div class="tuiles">${d.map(i => { const x = E.items[i]; return `<div class="tuile" data-l="${i}">${x.img ? `<img src="especes/${x.img}.webp" alt="">` : ""}${x.t}<div class="choixg">${E.groupes.map((g, v) => `<button data-t="${i}" data-v="${v}" aria-pressed="false">${g}</button>`).join("")}</div></div>`; }).join("")}</div>`,
      init() { corps.querySelectorAll("[data-t]").forEach(b => b.onclick = () => { c[b.dataset.t] = +b.dataset.v; maj(); }); },
      verifie() { if (Object.keys(c).length < E.items.length) return "Classe d'abord tous les éléments."; const faux = E.items.map((x, i) => i).filter(i => c[i] !== E.items[i].g);
        E.items.forEach((x, i) => corps.querySelector(`[data-l="${i}"]`).classList.toggle("juste", !faux.includes(i))); if (!faux.length) return true; faux.forEach(i => delete c[i]); maj(); return `Encore ${faux.length} à revoir. Ceux en vert sont justes.`; },
      solution() { E.items.forEach((x, i) => { c[i] = x.g; }); maj(); } }; },
  choix: E => { const d = melange(E.items), c = new Set(), n = E.items.filter(x => x.ok).length;
    const maj = () => corps.querySelectorAll("[data-c]").forEach(b => { b.classList.toggle("pris", c.has(+b.dataset.c)); b.setAttribute("aria-pressed", c.has(+b.dataset.c)); });
    return { html: `${E.image ? `<img class="vedette" src="especes/${E.image}.webp" alt="">` : ""}<div class="tuiles n${d.length}">${d.map(i => `<button class="tuile${E.items[i].img ? "" : " texte"}" data-c="${i}" aria-pressed="false">${E.items[i].img ? `<img src="especes/${E.items[i].img}.webp" alt="">` : ""}${E.items[i].t}</button>`).join("")}</div>`,
      init() { corps.querySelectorAll("[data-c]").forEach(b => b.onclick = () => { const i = +b.dataset.c; c.has(i) ? c.delete(i) : c.add(i); maj(); }); },
      verifie() { if (c.size !== n) return `Il faut en sélectionner ${n} (tu en as ${c.size}).`; const faux = [...c].filter(i => !E.items[i].ok); if (!faux.length) return true; faux.forEach(i => c.delete(i)); maj(); return `${n - faux.length} sur ${n}. J'ai retiré ce qui ne va pas.`; },
      solution() { c.clear(); E.items.forEach((x, i) => x.ok && c.add(i)); maj(); } }; },
  code: E => ({
    html: `<div class="saisie"><input id="code" inputmode="numeric" autocomplete="off" aria-label="Réponse en ${E.unite}" placeholder="?">${E.unite}</div>`,
    init() { $("code").onkeydown = e => { if (e.key === "Enter") $("valider").click(); }; },
    verifie() { const v = Number($("code").value.replace(/[\s.]/g, "").replace(",", ".")); if (!$("code").value.trim() || isNaN(v)) return "Écris un nombre."; if (v === E.reponse) return true;
      return /^12?0*$/.test(String(v)) && String(v).startsWith("12") ? "Les bons chiffres ! Vérifie la conversion en kilomètres." : v < E.reponse ? "C'est plus que ça." : "C'est moins que ça."; },
    solution() { $("code").value = "1 200"; } }),
  carte: E => { let p = null;
    const pose = () => { const i = $("epingle"); i.hidden = false; i.style.left = p[0] / 12 + "%"; i.style.top = p[1] / 6 + "%"; };
    return { html: `<div class="clic" id="clic" tabindex="0" aria-label="Carte à cliquer. Au clavier, déplace l'épingle avec les flèches."><img src="${fichier(E.carte)}" alt=""><canvas id="ct" width="1200" height="600"></canvas><i id="epingle" hidden></i></div>`,
      init() { if (E.contours) dessine($("ct").getContext("2d"), E.carte);
        $("clic").onclick = e => { const r = $("clic").getBoundingClientRect(); p = [(e.clientX - r.left) / r.width * 1200, (e.clientY - r.top) / r.height * 600]; pose(); };
        $("clic").onkeydown = e => { const m = { ArrowLeft: [-12, 0], ArrowRight: [12, 0], ArrowUp: [0, -12], ArrowDown: [0, 12] }[e.key]; if (!m) return; e.preventDefault(); p = p ? [p[0] + m[0], p[1] + m[1]] : [600, 300]; pose(); }; },
      verifie() { if (!p) return "Clique d'abord sur la carte."; const d = Math.min(...E.cibles.map(c => Math.hypot(c[0] - p[0], c[1] - p[1]))); return d <= E.rayon || (d < E.rayon * 2.6 ? "Tu brûles ! Décale un peu l'épingle." : "Ce n'est pas par là."); },
      solution() { p = E.cibles[E.cibles.length >> 1].slice(); pose(); } }; },
  puzzle: () => { const P = GEO.puzzle, NOM = { ameriqueS: "Amérique du Sud", afrique: "Afrique", inde: "Inde", antarctique: "Antarctique", australie: "Australie" };
    const W = 900, H = P.h + 90, ox = (W - P.w) / 2, oy = 45, pos = {}, fixe = { afrique: 1 };
    const DEP = { ameriqueS: [-215, 40], inde: [250, -130], antarctique: [130, 20], australie: [210, 40] };
    const forme = { lystro: "#B3261E", meso: "#1F5FBF", glosso: "#2E6B2E" };
    const signe = (k, x, y) => k === "lystro" ? `<circle cx="${x}" cy="${y}" r="7" fill="${forme[k]}" stroke="#fff" stroke-width="2"/>` : k === "meso" ? `<rect x="${x - 6}" y="${y - 6}" width="12" height="12" fill="${forme[k]}" stroke="#fff" stroke-width="2"/>` : `<path d="M${x} ${y - 8}l8 14h-16z" fill="${forme[k]}" stroke="#fff" stroke-width="2"/>`;
    const bouge = k => { corps.querySelector(`[data-z="${k}"]`).setAttribute("transform", `translate(${ox + pos[k][0]} ${oy + pos[k][1]})`); };
    const colle = k => { if (!fixe[k] && Math.hypot(...pos[k]) < 26) { pos[k] = [0, 0]; fixe[k] = 1; corps.querySelector(`[data-z="${k}"]`).classList.add("pose"); bouge(k); if (Object.keys(fixe).length === 5) $("valider").click(); } };
    return { html: `<svg class="puzzle" id="pz" viewBox="0 0 ${W} ${H}">${["antarctique", "ameriqueS", "australie", "inde", "afrique"].filter(k => k !== "afrique").concat("afrique").sort((a, b) => (a === "afrique" ? -1 : 0) - (b === "afrique" ? -1 : 0)).map(k => `<g class="piece${k === "afrique" ? " pose" : ""}" data-z="${k}" ${k === "afrique" ? "" : `tabindex="0"`} role="img" aria-label="${NOM[k]}"><path d="${P.pieces[k].d}"/>${P.pieces[k].f.map(f => signe(...f)).join("")}<text></text></g>`).join("")}</svg>
      <p class="legende"><span><svg viewBox="0 0 18 18">${signe("lystro", 9, 9)}</svg> Lystrosaurus (animal terrestre)</span><span><svg viewBox="0 0 18 18">${signe("meso", 9, 9)}</svg> Mesosaurus (reptile d'une mer intérieure)</span><span><svg viewBox="0 0 18 18">${signe("glosso", 9, 10)}</svg> Glossopteris (plante)</span></p>`,
      init() { const svg = $("pz"); let act = null;
        for (const k in P.pieces) { const g = corps.querySelector(`[data-z="${k}"]`); pos[k] = k === "afrique" ? [0, 0] : DEP[k].slice(); bouge(k);
          const b = g.querySelector("path").getBBox(), t = g.querySelector("text"); t.setAttribute("x", b.x + b.width * (k === "ameriqueS" ? .44 : k === "australie" ? .56 : .5)); t.setAttribute("y", b.y + b.height * (k === "ameriqueS" ? .3 : k === "inde" ? .3 : k === "afrique" ? .42 : .36) + 4); t.textContent = NOM[k]; 
          g.onpointerdown = e => { if (fixe[k]) return; e.preventDefault(); g.focus(); act = { k, x: e.clientX, y: e.clientY, p: pos[k].slice(), z: W / svg.getBoundingClientRect().width }; act.z = 1 / svg.getScreenCTM().a; svg.setPointerCapture(e.pointerId); svg.appendChild(g); };
          g.onkeydown = e => { const m = { ArrowLeft: [-12, 0], ArrowRight: [12, 0], ArrowUp: [0, -12], ArrowDown: [0, 12] }[e.key]; if (!m || fixe[k]) return; e.preventDefault(); pos[k] = [pos[k][0] + m[0], pos[k][1] + m[1]]; bouge(k); colle(k); }; }
        svg.onpointermove = e => { if (!act) return; pos[act.k] = [act.p[0] + (e.clientX - act.x) * act.z, act.p[1] + (e.clientY - act.y) * act.z]; bouge(act.k); };
        svg.onpointerup = svg.onpointercancel = () => { if (act) { const k = act.k; act = null; colle(k); } }; },
      verifie() { const n = Object.keys(fixe).length - 1; return n === 4 || `Continents bien placés : ${n} sur 4. Un continent devient vert quand il est à sa place.`; },
      solution() { for (const k in P.pieces) { pos[k] = [0, 0]; fixe[k] = 1; bouge(k); corps.querySelector(`[data-z="${k}"]`).classList.add("pose"); } } }; }
};
function enigme(e) {
  const E = ENIGMES[e.id], T = TYPES[E.type](E); let essais = 0, ind = 0, fini = false;
  const suivante = ETAPES[ETAPES.indexOf(e) + 1];
  fenetre(`<h2>${E.titre}</h2><p>${E.consigne}</p>${T.html}<p class="retour" id="ret" role="status"></p><div class="pied" id="pied"><button class="btn" id="valider">Valider</button><button class="btn blanc" id="indice">Un indice</button><button class="btn blanc" id="solution" hidden>Voir la solution</button>${classique() ? "" : `<button class="btn discret" id="passe">Passer sans répondre</button>`}</div>`, !["temps", "puzzle", "carte", "paires", "ordre", "choix", "tri"].includes(E.type));
  T.init(); if ($("passe")) $("passe").onclick = () => voyage(etat.i + 1);
  const dit = (t, ok) => { $("ret").className = "retour" + (ok ? " ok" : ""); $("ret").innerHTML = t; };
  const gagne = () => { if (fini) return; fini = true; ajoute("enigmes", e.id);
    dit(`<span class="gain"><span class="lettre" aria-label="Lettre gagnée : ${E.lettre}">${E.lettre}</span><span><strong>${essais > 0 || ind ? "Bien joué, tu as persévéré !" : "Bravo !"}</strong> ${E.bravo}</span></span>`, true);
    $("pied").innerHTML = `<button class="btn" id="go">Avancer vers : ${suivante.nom}</button><button class="btn blanc" id="reste">Rester encore un peu</button>`;
    $("go").onclick = () => voyage(etat.i + 1); $("reste").onclick = () => dlg.close(); $("go").focus(); $("ret").scrollIntoView({ block: "nearest" }); };
  $("valider").onclick = () => { if (fini) return; const r = T.verifie(); if (r === true) return gagne(); essais++; dit(r); if (essais >= 3) $("solution").hidden = false; };
  $("indice").onclick = () => { dit("<strong>Indice.</strong> " + E.indices.slice(0, ++ind).join(" ")); if (ind >= E.indices.length) { $("indice").disabled = true; $("solution").hidden = false; } };
  $("solution").onclick = () => { T.solution(); gagne(); };
}

/* ---------- Mot final ---------- */
function final() {
  const manque = ETAPES.filter(e => ENIGMES[e.id] && !etat.enigmes.includes(e.id));
  fenetre(`<h2>Le mot mystère</h2><p>Remets tes 13 lettres dans l'ordre. ${MOT_FINAL.indice}</p>${lettresHtml()}${manque.length ? `<p>Il te manque des lettres : reviens aux étapes ${manque.map(e => e.nom).join(", ")}.</p>` : ""}
    <div class="saisie"><input id="mot" autocomplete="off" autocapitalize="characters" spellcheck="false" maxlength="20" aria-label="Mot mystère"></div><p class="retour" id="ret" role="status"></p><div class="pied"><button class="btn" id="valider">Valider</button></div>`, true);
  $("mot").onkeydown = e => { if (e.key === "Enter") $("valider").click(); };
  $("valider").onclick = () => { const m = $("mot").value.normalize("NFD").replace(/[^a-z]/gi, "").toUpperCase(), R = $("ret");
    if (m !== MOT_FINAL.mot) { R.className = "retour"; let n = 0; while (n < m.length && m[n] === MOT_FINAL.mot[n]) n++; R.textContent = n ? `Les ${n > 1 ? n + " premières lettres sont justes" : "la première lettre est juste"}. Continue !`.replace("Les la", "La") : "Pas encore. Le mot commence par PAL…"; return; }
    etat.fini = true; garde();
    fenetre(`<h2>Paléontologie !</h2><p>${MOT_FINAL.bravo}</p><h3>Ton voyage</h3><ul><li>${etat.vus.length} espèces découvertes sur ${Object.keys(ESPECES).length}</li><li>${etat.sites.filter(x => VUES[x.slice(1)]).length} écosystèmes explorés sur ${Object.keys(VUES).length}</li><li>${etat.enigmes.length} énigmes résolues sur ${Object.keys(ENIGMES).length}</li></ul><div class="pied"><button class="btn" id="car">Ouvrir mon carnet</button><button class="btn blanc" id="fin">Retour à la carte</button></div>`, true);
    $("car").onclick = () => $("carnet").click(); $("fin").onclick = () => dlg.close(); };
}
/* ---------- Les cinq grandes extinctions, racontées sur la carte ---------- */
let crise = null, recit = null, arret = null;      // arret : l'étape où l'on va, quand le voyage s'est arrêté sur une extinction
const tempsDe = age => { let m = 0, e = 1e9; for (let t = 0; t <= DUREE; t += .02) { const d = Math.abs(ageDuFilm(t) - age); if (d < e) { e = d; m = t; } } return m; };
const causes = () => [...document.querySelectorAll("#points .cause")].map((el, i) => ({ el, px: EXTINCTIONS[crise].lieux[i].px }));
async function extinction(k, vers = null) {
  if ($("jeu").hidden) $("demarrer").click();
  if (enRoute) return; if (dlg.open) dlg.close();
  const X = EXTINCTIONS[k]; crise = k; arret = vers; auPresent = false; bloque(true); $("carte").classList.add("encrise");
  recit ||= $("scene").appendChild(Object.assign(document.createElement("aside"), { className: "recit" })); recit.hidden = false;
  recit.innerHTML = `<h2>${CRISES[k].nom}</h2><p class="mesures"><span class="etiquette p" style="--p:var(--alerte);--pt:var(--fond)">${dateTxt(X.age)}</span><span class="etiquette">${X.perte}</span></p><h3>Ce qui disparaît</h3><p>${X.victimes}</p><h3>La cause la plus probable</h3><p>${X.cause}</p>${X.carte ? `<h3>Sur la carte</h3><p>${X.carte}</p>` : ""}<p class="credit">${SOURCE_EXTINCTIONS}</p><div class="pied"><button class="btn" id="csuite">${vers === null ? "Extinction suivante" : "Continuer le voyage"}</button><button class="btn blanc" id="cfin">${vers === null ? "Revenir au voyage" : "Revenir en arrière"}</button></div>`;
  $("csuite").onclick = () => vers === null ? extinction((k + 1) % EXTINCTIONS.length) : voyage(vers); $("cfin").onclick = finCrise;
  if (vers !== null) { recit.scrollTop = 0; $("csuite").focus({ preventScroll: true }); if (recit.getBoundingClientRect().bottom > innerHeight) recit.scrollIntoView({ block: "start", behavior: calme.matches ? "instant" : "smooth" }); }      // petit écran : le récit est sous la carte
  $("ere").textContent = "Grande extinction"; $("periode").textContent = X.titre; $("date").textContent = dateTxt(X.age); $("monde").textContent = ""; curseur(CRISES[k].date);
  document.documentElement.style.setProperty("--pc", "var(--alerte)"); document.querySelectorAll(".crise").forEach((b, i) => b.classList.toggle("ici", i === k));
  document.querySelectorAll(".bandes button").forEach(b => b.classList.remove("ici")); ctx.clearRect(0, 0, 1200, 600);
  $("fils").innerHTML = ""; $("points").innerHTML = X.lieux.map((l, i) => `<div class="cause" style="left:${l.px[0] / 12}%;top:${l.px[1] / 6}%"><span>${l.nom}</span></div>`).join("");
  /* La carte de cette date : une image du film des continents ; à défaut, la carte de l'étape la plus proche */
  const v = $("filmA"), proche = ETAPES.reduce((a, b) => Math.abs(b.carte - X.age) < Math.abs(a.carte - X.age) ? b : a); $("filmR").classList.remove("on");
  const pret = await Promise.race([cale(v, tempsDe(X.age)), dodo(2500).then(() => false)]); if (crise !== k) return;
  if (pret) v.classList.add("on"); else { v.classList.remove("on"); $("c1").src = fichier(proche.carte); }
  if (rond) rond.poser(causes());
}
/* suite : le voyage continue, le film repart de cette image */
function quitteCrise(suite) { if (crise === null) return; crise = arret = null; recit.hidden = true; $("carte").classList.remove("encrise"); suite || $("filmA").classList.remove("on"); document.querySelectorAll(".crise.ici").forEach(b => b.classList.remove("ici")); }
function finCrise() { if (crise === null) return; quitteCrise(); arrive(etat.i); }
document.querySelectorAll(".crise").forEach(b => { b.onclick = () => extinction(+b.dataset.c); b.onkeydown = e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); extinction(+b.dataset.c); } }; });
addEventListener("keydown", e => { if (e.key === "Escape" && crise !== null && !dlg.open) finCrise(); });

/* ---------- Première visite : trois bulles, une seule fois ---------- */
function bulles() {
  if (dlg.open) return setTimeout(bulles, 1000);
  if (etat.aide || prof() || $("jeu").hidden || document.querySelector(".bulle")) return;
  const E = [[() => rond && $("carte"), "Fais tourner la Terre : garde le clic enfoncé et glisse."], [() => document.querySelector(".site:not(.loin)"), "Clique sur un écosystème pour découvrir ses animaux."], classique() ? [() => $("avance"), "Réussis le petit quiz et l'énigme pour ouvrir la période suivante."] : [() => document.querySelector(".bandes .ici"), "Clique sur une période de la frise pour y voyager."]];
  let i = -1; const b = document.body.appendChild(document.createElement("div")); b.className = "bulle"; b.setAttribute("role", "status");
  const net = () => document.querySelector(".aidee")?.classList.remove("aidee"), fin = () => { net(); b.remove(); removeEventListener("pointerdown", dehors, true); etat.aide = true; garde(); };
  const dehors = e => { if (!b.contains(e.target)) fin(); };      // un clic ailleurs : l'élève a compris
  const suite = () => { net(); let c; do c = ++i < E.length && E[i][0](); while (i < E.length && !c); if (!c) return fin();
    const r = c.getBoundingClientRect(), grand = r.height > 260, bas = !grand && r.top > innerHeight * .55; c.classList.add("aidee");
    b.innerHTML = `<p>${E[i][1]}</p><button class="btn" id="bsuite">${E.slice(i + 1).some(x => x[0]()) ? "Suivant" : "Compris"}</button><button class="lien" id="bpasse">Passer</button>`;
    b.style.left = Math.min(innerWidth - 176, Math.max(176, r.left + r.width / 2)) + "px"; b.style.top = bas ? "auto" : (grand ? r.top + r.height * .42 : Math.min(r.bottom + 12, innerHeight - 150)) + "px"; b.style.bottom = bas ? innerHeight - r.top + 12 + "px" : "auto";
    $("bsuite").onclick = suite; $("bpasse").onclick = fin; };
  addEventListener("pointerdown", dehors, true); suite();
}
majClasse(); accueil();
/* Lien direct vers une vitrine : /la-vie-en-mouvement/#vitrine-cam */
{ const s = location.hash.match(/^#vitrine-(\w+)$/)?.[1]; if (VUES[s]) ecosysteme(s); else if (GISEMENTS[s]) { const x = GISEMENTS[s].especes[0], ids = Object.keys(VUES);      // ancien lien vers un gisement : l'écosystème qui l'a rejoint
    Promise.allSettled(ids.map(animaux)).then(() => { const id = ids.find(k => VITRINES[k]?.includes(x)); return id ? ecosysteme(id, x) : animaux(s).then(() => vitrine(etapeDe(s), x, false, s), () => gisement(s)); }); }
   const x = location.hash.match(/^#modele-(\w+)$/)?.[1]; if (ESPECES[x]) vitrine(etapeDe(LIEU[x]), x, true); }
}
