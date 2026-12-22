/* Moteur de l'activité. Les textes sont dans contenu.js, les positions dans geo.js. */
"use strict";
{
const $ = id => document.getElementById(id);
const CLE = "voyage-continents-1", DEBUT = 541, calme = matchMedia("(prefers-reduced-motion:reduce)");
const per = id => PERIODES.find(p => p.id === id);
const etapeDe = g => ETAPES.find(e => e.gisements.includes(g));
const fichier = age => "cartes/" + String(age).replace(".", "_") + ".webp";
const dodo = ms => new Promise(r => setTimeout(r, ms));
const melange = t => { const a = t.map((x, i) => i); do for (let i = a.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } while (a.length > 2 && a.every((x, i) => x === i)); return a; };
const dateTxt = a => a === 0 ? "Aujourd'hui" : a < 1 ? "−" + Math.round(a * 1000) * 1000 / 1000 + "\u00a0000\u00a0ans" : "−" + Math.round(a) + "\u00a0Ma";
const latTxt = l => l === 0 ? "sur l'équateur" : Math.abs(Math.round(l)) + "° " + (l > 0 ? "nord" : "sud") + (Math.abs(l) <= 6 ? ", près de l'équateur" : "");
const vignette = e => "especes/" + e + (ESPECES[e].sansR ? "-f" : "-r") + ".webp";

/* Espaces insécables devant la ponctuation française, pour tous les textes de contenu.js */
{ const net = t => t.replace(/ ([:;!?»%])/g, "\u00a0$1").replace(/« /g, "«\u00a0").replace(/(\d) (?=(\d{3}|Ma|ans|cm|km|m)\b)/g, "$1\u00a0");
  const passe = o => { for (const k in o) typeof o[k] === "string" ? o[k] = net(o[k]) : o[k] && typeof o[k] === "object" && passe(o[k]); };
  [ETAPES, GISEMENTS, ESPECES, QUIZ, ENIGMES, MOT_FINAL, TEXTES].forEach(passe); }

/* ---------- Progression (reste dans le navigateur) ---------- */
const neuf = () => ({ i: 0, max: 0, vus: [], sites: [], enigmes: [], quiz: [], fini: false });
let etat = neuf();
try { etat = Object.assign(etat, JSON.parse(localStorage.getItem(CLE) || "{}")); } catch (e) {}
const garde = () => { try { localStorage.setItem(CLE, JSON.stringify(etat)); } catch (e) {} };
const prof = () => location.hash === "#prof";       // mode enseignant : tout est débloqué
const ouvert = i => prof() || i <= etat.max;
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
  if (k === "sources") h += "<h3>Images des espèces (Wikimedia Commons)</h3><ul>" + Object.entries(ESPECES).map(([, e]) =>
    `<li><strong>${e.nom}</strong> : ${[e.sansF ? "" : "fossile, " + e.cf, e.sansR ? "" : "reconstitution, " + e.cr].filter(Boolean).join(" ; ")}</li>`).join("") +
    "</ul><h3>Illustrations des milieux (Wikimedia Commons)</h3><ul>" + ETAPES.filter(e => e.credit).map(e => `<li><strong>${e.nom}</strong> : ${e.credit}</li>`).join("") + "</ul>";
  fenetre(h, true);
});
function accueil() {
  $("jeu").hidden = true; $("accueil").hidden = false;
  const commence = etat.max > 0 || etat.vus.length > 0;
  $("demarrer").textContent = commence ? "Reprendre le voyage" : "Démarrer";
  $("effacer").hidden = !commence;
}
$("demarrer").onclick = () => { $("accueil").hidden = true; $("jeu").hidden = false; ETAPES[etat.i] || (etat.i = 0); arrive(etat.i); CARTES.forEach(a => { new Image().src = fichier(a); }); };
$("effacer").onclick = () => {
  fenetre(`<h2>Tout effacer ?</h2><p>Le carnet, les lettres et la progression seront perdus sur cet ordinateur.</p><div class="pied"><button class="btn" id="oui">Effacer et recommencer</button><button class="btn blanc" id="non">Garder</button></div>`, true);
  $("non").onclick = () => dlg.close();
  $("oui").onclick = () => { etat = neuf(); garde(); dlg.close(); accueil(); };
};
$("retour").onclick = accueil;
{ const H = [220, 150, 105, 65, 20, 0, 500, 370, 300]; let n = 0, dessus = false;
  $("heroB").style.opacity = 0;
  setInterval(() => { if ($("accueil").hidden || calme.matches || document.hidden) return;
    n = (n + 1) % H.length; dessus = !dessus; const im = new Image();
    im.onload = () => { $(dessus ? "heroB" : "heroA").src = im.src; $("heroB").style.opacity = dessus ? 1 : 0; }; im.src = fichier(H[n]);
  }, 4200); }

/* ---------- Frise à l'échelle ---------- */
const pct = a => (DEBUT - a) / DEBUT * 100;
{ let h = `<div class="terre" title="Toute l'histoire de la Terre : 4,6 milliards d'années"><span>Précambrien : 4 milliards d'années, des êtres vivants surtout microscopiques</span><span></span></div>
  <svg class="zoom" viewBox="0 0 100 10" preserveAspectRatio="none" aria-hidden="true"><path d="M88.275 0H100V10H0Z" fill="#D9822B" opacity=".3"/></svg><div class="eres">`;
  h += ERES.map(e => `<span style="left:${pct(e.de)}%;width:${pct(e.a) - pct(e.de)}%">${e.nom}</span>`).join("") + `<span class="q">Quaternaire</span></div><div class="bandes">`;
  h += PERIODES.map(p => { const l = pct(p.a) - pct(p.de); return `<button data-p="${p.id}" title="${p.nom}, −${String(p.de).replace(".", ",")} à ${p.a ? "−" + String(p.a).replace(".", ",") + " Ma" : "aujourd'hui"}" aria-label="${p.nom}" style="left:${pct(p.de)}%;width:${l}%;background:${p.couleur}${p.clair ? ";color:#fff" : ""}">${l < 2 ? "" : l < 4 ? "Néog." : p.nom}</button>`; }).join("");
  h += `<div id="curseur"></div></div><div class="reperes">` + [500, 450, 400, 350, 300, 250, 200, 150, 100, 50].map(a => `<i class="${a === 450 ? "g " : ""}${a % 100 ? "imp" : ""}" style="left:${pct(a)}%">−${a}${a === 500 ? "<small> Ma</small>" : ""}</i>`).join("");
  h += CRISES.map(a => `<b style="left:${pct(a)}%" title="Grande extinction, il y a environ ${Math.round(a)} Ma">✕</b>`).join("") + `<span class="leg">✕ extinction</span></div>`;
  $("frise").innerHTML = h; }
document.querySelectorAll(".bandes button").forEach(b => b.onclick = () => {
  const i = ETAPES.findIndex((e, k) => e.periode === b.dataset.p && ouvert(k));
  if (i >= 0 && i !== etat.i) voyage(i);
});

/* ---------- Carte ---------- */
let enRoute = false, auPresent = false, traits = false, jeton = 0;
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
const curseur = a => { $("curseur").style.left = pct(Math.min(a, 540)) + "%"; };
const charge = src => new Promise(r => { const i = new Image(); i.onload = i.onerror = r; i.src = src; });

async function defile(ages, avecDate) {             // enchaîne les cartes avec un vrai mouvement des contours
  const A = $("c1"), B = $("c2"), moi = ++jeton;
  $("carte").classList.add("voyage");
  for (let n = 1; n < ages.length; n++) {
    const de = ages[n - 1], a = ages[n]; await charge(fichier(a)); if (moi !== jeton) return false;
    B.style.opacity = 0; B.src = fichier(a);
    const duree = calme.matches ? 0 : Math.min(900, 3600 / (ages.length - 1)), t0 = performance.now();
    if (duree) await new Promise(fin => { const pas = t => {
      if (moi !== jeton) return fin();
      const u = Math.min(1, Math.max(0, (t - t0) / duree)), v = de + (a - de) * u;
      B.style.opacity = u * u * (3 - 2 * u);
      Math.max(de, a) <= 300 ? dessine(ctx, v) : ctx.clearRect(0, 0, 1200, 600);
      if (avecDate) { $("date").textContent = dateTxt(v < 1 ? a : v); curseur(v); }
      u < 1 ? requestAnimationFrame(pas) : fin(); }; requestAnimationFrame(pas); });
    if (moi !== jeton) return false;
    A.src = fichier(a); B.style.opacity = 0;
  }
  $("carte").classList.remove("voyage"); return true;
}
function chemin(de, a) { const i = CARTES.indexOf(de), j = CARTES.indexOf(a); return i <= j ? CARTES.slice(i, j + 1) : CARTES.slice(j, i + 1).reverse(); }

async function voyage(i) {
  if (enRoute) return; enRoute = true; dlg.open && dlg.close();
  const de = auPresent ? 0 : ETAPES[etat.i].carte; auPresent = false; $("note").textContent = ""; bloque(true);
  await defile(chemin(de, ETAPES[i].carte), true);
  enRoute = false; arrive(i);
}
const bloque = b => ["recule", "avance", "present", "contours", "quiz"].forEach(x => { $(x).disabled = b; });

function arrive(i) {
  etat.i = i; etat.max = Math.max(etat.max, i); garde(); auPresent = false; bloque(false);
  const e = ETAPES[i], p = per(e.periode), r = document.documentElement.style;
  r.setProperty("--p", p.couleur); r.setProperty("--pt", p.clair ? "#fff" : "#1B2620");
  $("ere").textContent = e.final ? "Fin du voyage" : p.ere;
  $("periode").innerHTML = e.nom + (e.precision ? ` <small>${e.precision}</small>` : "");
  $("date").textContent = dateTxt(e.carte); curseur(e.carte);
  $("c1").src = fichier(e.carte); $("c1").alt = `Planisphère : position des continents, ${dateTxt(e.carte)}`; $("c2").style.opacity = 0;
  $("monde").textContent = e.monde; $("note").textContent = "";
  const av = ETAPES[i - 1], ap = ETAPES[i + 1];
  $("recule").hidden = !av; $("avance").hidden = !ap && !e.final;
  if (av) $("recule").innerHTML = `<small>← Reculer dans le temps</small>${av.nom}, ${dateTxt(av.carte)}`;
  if (ap) $("avance").innerHTML = `<small>Avancer dans le temps →</small>${ap.nom}${ap.carte ? ", " + dateTxt(ap.carte) : ""}`;
  if (e.final) $("avance").innerHTML = `<small>Dernière énigme</small>Le mot mystère`;
  $("present").hidden = $("contours").hidden = $("quiz").hidden = !!e.final;
  $("present").setAttribute("aria-pressed", false); $("present").textContent = "Et aujourd'hui ?";
  $("contours").disabled = e.carte > 300; $("contours").title = e.carte > 300 ? "Disponible à partir de −300 Ma" : "";
  document.querySelectorAll(".bandes button").forEach(b => {
    b.classList.toggle("ici", b.dataset.p === e.periode);
    const k = ETAPES.findIndex(x => x.periode === b.dataset.p); b.disabled = !ouvert(k); b.classList.toggle("fait", ouvert(k)); });
  marqueurs(); majTraits(); majInfos();
}
function majInfos() {
  const e = ETAPES[etat.i], n = Object.keys(ESPECES).length;
  $("compte").textContent = `${etat.vus.length}/${n}`;
  $("quiz").textContent = etat.quiz.includes(e.id) ? "Petit quiz ✓" : "Petit quiz";
  document.querySelectorAll(".site").forEach(b => b.classList.toggle("vu", etat.sites.includes(b.dataset.g)));
}
function place(g) { const s = GEO.sites[g], q = auPresent ? s.a : s.p, b = GISEMENTS[g].bulle, x = b[0] + q[0] - s.p[0], y = b[1] + q[1] - s.p[1];
  return { q, b: [Math.min(1150, Math.max(50, x)), Math.min(560, Math.max(45, y))] }; }
function fils() { const e = ETAPES[etat.i];
  $("fils").innerHTML = e.gisements.map(g => { const { q, b } = place(g); return `<line x1="${b[0]}" y1="${b[1]}" x2="${q[0]}" y2="${q[1]}"/><circle cx="${q[0]}" cy="${q[1]}" r="8"/>`; }).join(""); }
function marqueurs() {
  const e = ETAPES[etat.i], z = $("points");
  if (e.final) {
    $("fils").innerHTML = "";
    z.innerHTML = Object.keys(GISEMENTS).map(g => { const s = GEO.sites[g].a, p = per(etapeDe(g).periode), t = `${GISEMENTS[g].nom}, ${GISEMENTS[g].pays} (${p.nom})`; return `<button class="point" data-g="${g}" title="${t}" aria-label="${t}" style="left:${s[0] / 12}%;top:${s[1] / 6}%;background:${p.couleur}"></button>`; }).join("");
    $("liste").innerHTML = "";
  } else {
    z.innerHTML = e.gisements.map(g => { const { b } = place(g); return `<button class="site" data-g="${g}" style="left:${b[0] / 12}%;top:${b[1] / 6}%"><img src="${vignette(GISEMENTS[g].especes[0])}" alt=""><span>${GISEMENTS[g].nom}</span></button>`; }).join("");
    $("liste").innerHTML = e.gisements.map(g => `<button class="btn blanc" data-g="${g}">${GISEMENTS[g].nom}</button>`).join("");
    fils();
  }
  document.querySelectorAll("#points [data-g],#liste [data-g]").forEach(b => b.onclick = () => site(b.dataset.g));
}
$("contours").onclick = () => { traits = !traits; $("contours").setAttribute("aria-pressed", traits); majTraits(); };
$("present").onclick = async () => {
  if (enRoute) return; enRoute = true; bloque(true);
  const e = ETAPES[etat.i], vers = !auPresent;
  $("fils").style.opacity = 0; $("note").textContent = "";
  const fini = defile(vers ? [e.carte, 0] : [0, e.carte], false);
  $("carte").classList.remove("voyage"); auPresent = vers;
  document.querySelectorAll(".site").forEach(b => { const q = place(b.dataset.g).b; b.style.left = q[0] / 12 + "%"; b.style.top = q[1] / 6 + "%"; });
  await fini; await dodo(calme.matches ? 0 : 150);
  enRoute = false; bloque(false); $("contours").disabled = !vers && e.carte > 300;
  fils(); $("fils").style.opacity = ""; majTraits();
  $("present").setAttribute("aria-pressed", vers); $("present").textContent = vers ? "Retour à " + dateTxt(e.carte) : "Et aujourd'hui ?";
  $("date").textContent = vers ? "Aujourd'hui" : dateTxt(e.carte); curseur(vers ? 0 : e.carte);
  $("note").textContent = vers ? "Voici où l'on trouve ces fossiles aujourd'hui." : "";
};
$("recule").onclick = () => voyage(etat.i - 1);
$("avance").onclick = () => { const e = ETAPES[etat.i]; if (e.final) return final(); prof() || etat.enigmes.includes(e.id) ? voyage(etat.i + 1) : enigme(e); };

/* ---------- Fiche d'un gisement ---------- */
function echelle(e) {
  if (e.max == null) return `<p>${e.taille[0].toUpperCase() + e.taille.slice(1)}</p>`;
  const W = 200, H = 200, sol = 170, c = getComputedStyle(document.documentElement).getPropertyValue("--p");
  if (e.max < .45) { const L = e.max > .28 ? 50 : 30, k = 180 / L, l = Math.max(5, e.max * 100 * k); let t = "";
    for (let i = 0; i <= L; i += 5) t += `<path d="M${10 + i * k} 130v${i % 10 ? 8 : 14}" stroke="#1B2620"/>`;
    const f = e.sens === "haut" ? "de haut" : "";
    return `<svg viewBox="0 0 200 200" role="img" aria-label="${e.taille}, comparé à une règle de ${L} cm"><rect x="10" y="92" width="${l}" height="22" rx="6" fill="${c}" stroke="#1B2620" stroke-width="1.5"/><rect x="10" y="130" width="180" height="26" rx="3" fill="#E9DDBF"/>${t}<text x="100" y="178" text-anchor="middle" font-size="14">règle de ${L} cm</text></svg>`; }
  const vert = e.sens === "haut", k = Math.min(140 / Math.max(1.75, vert ? e.max : 0), vert ? 60 : 150 / (e.max + 1)), h = 1.75 * k, lh = Math.max(4, h * .3), l = Math.max(4, e.max * k);
  const x = 12 + lh + 10, ep = vert ? Math.min(60, l * .6) : Math.min(34, Math.max(8, l * .22));
  return `<svg viewBox="0 0 200 200" role="img" aria-label="${e.taille}, comparé à un humain de 1,75 m"><path d="M4 ${sol}h192" stroke="#9C9484" stroke-width="2"/><g fill="#5F6B73"><circle cx="${12 + lh / 2}" cy="${sol - h * .91}" r="${h * .09}"/><rect x="12" y="${sol - h * .8}" width="${lh}" height="${h * .8}" rx="${lh * .3}"/></g><rect x="${x}" y="${vert ? sol - l : sol - ep}" width="${vert ? ep : l}" height="${vert ? l : ep}" rx="${Math.min(8, ep / 3)}" fill="${c}" stroke="#1B2620" stroke-width="1.5"/><text x="100" y="190" text-anchor="middle" font-size="14">gris : humain de 1,75 m</text></svg>`;
}
function site(g, esp) {
  const G = GISEMENTS[g], s = GEO.sites[g], e = etapeDe(g), p = per(e.periode), r = document.documentElement.style;
  r.setProperty("--p", p.couleur); r.setProperty("--pt", p.clair ? "#fff" : "#1B2620");
  ajoute("sites", g);
  fenetre(`<h2>${G.nom}</h2><div class="lieu${e.milieu ? "" : " seul"}"><div><p>${G.milieu}</p><div class="ou"><p>Aujourd'hui<b>${G.pays}</b>${latTxt(Math.round(s.lat))}</p><p>Sur la carte, ${dateTxt(e.carte)}<b>${latTxt(s.latp)}</b></p></div></div>
    ${e.milieu ? `<figure><img src="milieux/${e.milieu}.webp" alt="Illustration d'un paysage de la période"><figcaption>${e.credit}</figcaption></figure>` : ""}</div>
    <div class="onglets" role="tablist">${G.especes.map(x => `<button role="tab" data-e="${x}"><img src="${vignette(x)}" alt="">${ESPECES[x].nom}</button>`).join("")}</div><div class="fiche" id="fiche" role="tabpanel"></div>`);
  const montre = x => { const E = ESPECES[x]; ajoute("vus", x);
    corps.querySelectorAll("[data-e]").forEach(b => b.setAttribute("aria-selected", b.dataset.e === x));
    const im = (k, nom, cr, abs) => `<figure><div class="cadre">${abs ? `<p>${k === "f" ? "Photo du fossile" : "Dessin de l'animal"} bientôt disponible</p>` : `<img src="especes/${x}-${k}.webp" alt="${nom}, ${E.nom}">`}</div><figcaption><strong>${nom}</strong>${abs ? "" : "<br>" + cr}</figcaption></figure>`;
    $("fiche").innerHTML = `<header><h3>${E.nom}</h3><em>${E.sci}</em><span class="age">${E.age}</span></header><div class="trio">${im("f", "Fossile", E.cf, E.sansF)}${im("r", "Reconstitution", E.cr, E.sansR)}<figure><div class="cadre">${echelle(E)}</div><figcaption><strong>${E.max == null ? "Taille" : E.taille}</strong></figcaption></figure></div><p class="txt">${E.txt}</p>`; };
  corps.querySelectorAll("[data-e]").forEach(b => b.onclick = () => montre(b.dataset.e));
  montre(esp || G.especes[0]);
}
dlg.addEventListener("close", () => { if (enRoute || $("jeu").hidden) return; const p = per(ETAPES[etat.i].periode), r = document.documentElement.style; r.setProperty("--p", p.couleur); r.setProperty("--pt", p.clair ? "#fff" : "#1B2620"); });

/* ---------- Carnet ---------- */
const lettresHtml = () => `<div class="lettres">${Object.entries(ENIGMES).map(([k, e]) => etat.enigmes.includes(k) ? `<span>${e.lettre}</span>` : `<span class="vide" aria-label="lettre à gagner"></span>`).join("")}</div>`;
$("carnet").onclick = () => {
  fenetre(`<h2>Mon carnet de voyage</h2><h3>Lettres gagnées</h3>${lettresHtml()}<p>À la fin du voyage, remets-les dans l'ordre pour trouver le mot mystère.</p>` + ETAPES.filter(e => !e.final).map(e => {
    const l = e.gisements.flatMap(g => GISEMENTS[g].especes.map(x => [g, x]));
    return `<h3>${e.nom}${e.precision ? ", " + e.precision : ""} : ${l.filter(([, x]) => etat.vus.includes(x)).length} sur ${l.length}</h3><div class="album">${l.map(([g, x]) => etat.vus.includes(x) ? `<button data-g="${g}" data-x="${x}"><img src="${vignette(x)}" alt="">${ESPECES[x].nom}</button>` : `<button disabled>À découvrir</button>`).join("")}</div>`; }).join(""));
  corps.querySelectorAll("[data-x]").forEach(b => b.onclick = () => site(b.dataset.g, b.dataset.x));
};

/* ---------- Petit quiz : sans note, essais illimités ---------- */
$("quiz").onclick = () => {
  const e = ETAPES[etat.i], Q = QUIZ[e.id]; let n = 0;
  const pose = () => { const q = Q[n];
    fenetre(`<h2>${e.nom} : petit quiz</h2><p>Question ${n + 1} sur ${Q.length}. Il n'y a pas de note, tu peux essayer plusieurs fois.</p><h3>${q.q}</h3><div class="rep">${q.r.map((r, i) => `<button data-i="${i}">${r}</button>`).join("")}</div><p class="retour" id="ret" role="status"></p><div class="pied" id="suite"></div>`, true);
    corps.querySelectorAll("[data-i]").forEach(b => b.onclick = () => { const ok = +b.dataset.i === q.ok, R = $("ret");
      b.className = ok ? "juste" : "essai"; R.className = "retour" + (ok ? " ok" : "");
      R.textContent = ok ? "Oui ! " + q.e : "Pas tout à fait. " + q.aide + " Essaie encore.";
      if (ok) { corps.querySelectorAll("[data-i]").forEach(x => x.disabled = true);
        $("suite").innerHTML = `<button class="btn" id="svt">${n < Q.length - 1 ? "Question suivante" : "Terminer"}</button>`; $("svt").focus();
        $("svt").onclick = () => { if (++n < Q.length) return pose(); ajoute("quiz", e.id);
          fenetre(`<h2>L'essentiel à retenir</h2><ul>${Q.map(x => `<li>${x.e}</li>`).join("")}</ul><div class="pied"><button class="btn" id="fin">Retour à la carte</button></div>`, true); $("fin").onclick = () => dlg.close(); }; } }); };
  pose();
};

/* ---------- Énigmes ----------
   Chaque type renvoie { html, init(), verifie() -> true ou message, solution() } */
const TYPES = {
  temps: E => ({
    html: `<div class="regle" aria-hidden="true">${PERIODES.map(p => `<span style="width:${pct(p.a) - pct(p.de)}%;background:${p.couleur}${p.clair ? ";color:#fff" : ""}">${p.de - p.a > 40 ? p.nom : ""}</span>`).join("")}</div><input type="range" id="rg" min="${E.min}" max="${E.max}" value="-270" aria-label="Âge en millions d'années"><p class="valeur" id="val">−270 Ma</p>`,
    init() { $("rg").oninput = () => { $("val").textContent = ($("rg").value < 0 ? "−" : "") + Math.abs($("rg").value) + " Ma"; }; },
    verifie() { const d = $("rg").value - E.reponse; return Math.abs(d) <= E.tolerance || (d > 0 ? "C'est trop récent : recule le curseur." : "C'est trop ancien : avance le curseur."); },
    solution() { $("rg").value = E.reponse; $("rg").oninput(); } }),
  taille: E => { const k = 120, sol = 230;
    const bete = m => { const L = m * k, n = 14, s = L / n, h = Math.max(6, L * .11); let t = "";
      for (let i = 0; i < n; i++) t += `<path d="M${150 + i * s + s / 2} ${sol - h * .5}l${-s * .3} ${h * .5}" stroke="#5A3A22" stroke-width="${Math.max(1, s * .18)}"/><rect x="${150 + i * s}" y="${sol - h * 1.25}" width="${s * .94}" height="${h}" rx="${s * .3}" fill="${i % 2 ? "#8A5A33" : "#A56F40"}"/>`; return t; };
    return { html: `<svg class="taille" viewBox="0 0 660 260" role="img" aria-label="Arthropleura à côté d'un humain"><path d="M0 ${sol}h660" stroke="#9C9484" stroke-width="3"/><g fill="#5F6B73"><circle cx="80" cy="${sol - 1.75 * k * .91}" r="${1.75 * k * .09}"/><rect x="52" y="${sol - 1.75 * k * .8}" width="56" height="${1.75 * k * .8}" rx="18"/></g><text x="80" y="252" text-anchor="middle" font-size="16">1,75 m</text><g id="bete"></g></svg><input type="range" id="rg" min="${E.min}" max="${E.max}" step="0.1" value="${E.depart}" aria-label="Longueur en mètres"><p class="valeur" id="val"></p>`,
      init() { $("rg").oninput = () => { const v = +$("rg").value; $("bete").innerHTML = bete(v); $("val").textContent = v.toFixed(1).replace(".", ",") + " m"; }; $("rg").oninput(); },
      verifie() { const v = +$("rg").value; return v < E.reponse[0] - .01 ? "Il était plus long que ça !" : v > E.reponse[1] + .01 ? "Pas si grand tout de même." : true; },
      solution() { $("rg").value = 2.3; $("rg").oninput(); } }; },
  paires: E => { const N = E.especes, d = melange(N), lie = {}; let sel = null;
    const maj = () => { corps.querySelectorAll("[data-f]").forEach(b => { b.classList.toggle("pris", sel === b.dataset.f || b.dataset.f in lie); b.querySelector(".num").textContent = b.dataset.f in lie ? N.indexOf(b.dataset.f) + 1 : ""; });
      corps.querySelectorAll("[data-r]").forEach(b => { const f = N.find(x => lie[x] === b.dataset.r); b.classList.toggle("pris", !!f); b.querySelector(".num").textContent = f ? N.indexOf(f) + 1 : ""; }); };
    return { html: `<div class="paires"><strong>Fossiles</strong><div class="tuiles">${N.map((x, i) => `<button class="tuile" data-f="${x}"><b class="num"></b><img src="especes/${x}-f.webp" alt="Fossile ${i + 1}"></button>`).join("")}</div><strong>Animaux reconstitués</strong><div class="tuiles">${d.map(i => `<button class="tuile" data-r="${N[i]}"><b class="num"></b><img src="especes/${N[i]}-r.webp" alt="Reconstitution">${ESPECES[N[i]].nom}</button>`).join("")}</div></div>`,
      init() { corps.querySelectorAll("[data-f]").forEach(b => b.onclick = () => { sel = b.dataset.f; delete lie[sel]; maj(); });
        corps.querySelectorAll("[data-r]").forEach(b => b.onclick = () => { if (!sel) { sel = N.find(x => !(x in lie)); if (!sel) return; } for (const k in lie) if (lie[k] === b.dataset.r) delete lie[k]; lie[sel] = b.dataset.r; sel = null; maj(); }); },
      verifie() { if (Object.keys(lie).length < N.length) return "Associe d'abord tous les fossiles."; const faux = N.filter(x => lie[x] !== x); if (!faux.length) return true; faux.forEach(x => delete lie[x]); maj(); return `${N.length - faux.length} bonne(s) paire(s) sur ${N.length}. J'ai libéré les autres.`; },
      solution() { N.forEach(x => lie[x] = x); maj(); } }; },
  ordre: E => { const I = E.items || E.cartes, d = melange(I); let suite = [];
    const maj = () => corps.querySelectorAll("[data-o]").forEach(b => { const n = suite.indexOf(+b.dataset.o); b.classList.toggle("pris", n >= 0); b.querySelector(".num").textContent = n >= 0 ? n + 1 : ""; });
    const cadre = a => { const [x, y, w, h] = E.cadre; return `<svg viewBox="${x} ${y} ${w} ${h}" style="width:100%;height:auto;border-radius:7px" role="img" aria-label="Carte"><image href="${fichier(a)}" width="1200" height="600"/></svg>`; };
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
      <p class="legende"><span><svg viewBox="0 0 18 18">${signe("lystro", 9, 9)}</svg> Lystrosaurus (animal terrestre)</span><span><svg viewBox="0 0 18 18">${signe("meso", 9, 9)}</svg> Mesosaurus (reptile d'eau douce ou saumâtre)</span><span><svg viewBox="0 0 18 18">${signe("glosso", 9, 10)}</svg> Glossopteris (plante)</span></p>`,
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
  fenetre(`<h2>${E.titre}</h2><p>${E.consigne}</p>${T.html}<p class="retour" id="ret" role="status"></p><div class="pied" id="pied"><button class="btn" id="valider">Valider</button><button class="btn blanc" id="indice">Un indice</button><button class="btn blanc" id="solution" hidden>Voir la solution</button></div>`, !["puzzle", "carte", "paires", "ordre", "choix", "tri"].includes(E.type));
  T.init();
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
    fenetre(`<h2>Paléontologie !</h2><p>${MOT_FINAL.bravo}</p><h3>Ton voyage</h3><ul><li>${etat.vus.length} espèces découvertes sur ${Object.keys(ESPECES).length}</li><li>${etat.sites.length} gisements explorés sur ${Object.keys(GISEMENTS).length}</li><li>${etat.enigmes.length} énigmes résolues sur ${Object.keys(ENIGMES).length}</li></ul><div class="pied"><button class="btn" id="car">Ouvrir mon carnet</button><button class="btn blanc" id="fin">Retour à la carte</button></div>`, true);
    $("car").onclick = () => $("carnet").click(); $("fin").onclick = () => dlg.close(); };
}
accueil();
}
