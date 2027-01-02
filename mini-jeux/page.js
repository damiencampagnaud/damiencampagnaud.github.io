/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/mini-jeux/ */
/* LA PAGE DE L'ÎLE : quels jeux sont ouverts, leurs records, et la fenêtre d'un jeu (vignette, entrée, code). Textes et jeux : reglages.js. Codes : ile.js.
   Essais : node outils/mini-jeux/essai-page.mjs */
const lireMemoire = (cle) => { try { return JSON.parse(localStorage.getItem(cle)); } catch { return null; } };
const typo = (t) => t.replace(/ ([?!:»])/g, "\u00a0$1").replace(/« /g, "«\u00a0");
/* ouvert si l'île le sait déjà, ou si l'activité a été finie avant la création de l'île */
const etat = (jeu) => jeu.bientot ? "bientot" : ILE.contient(jeu.id) || lireMemoire(jeu.id)?.fini === true ? "ouvert" : "ferme";
/* meilleur score de cet ordinateur, avec le nom de son mode ; Pokémon Évolution : le normal d'abord, même si le facile rapporte plus */
function record({ score: cle, modes = {}, id }) {
  const meilleur = (l) => Array.isArray(l) ? Math.max(0, ...l.map((r) => r?.score).filter(Number.isFinite)) : 0, t = cle && lireMemoire(cle); if (!t) return null;
  const tous = Array.isArray(t) ? [{ score: meilleur(t), mode: "" }] : Object.entries(modes).map(([m, mode]) => ({ score: meilleur(t[m]), mode })); if (id !== "pokemon-evolution") tous.sort((a, b) => b.score - a.score);
  return tous.find((r) => r.score) || null;
}
function phrase(jeu) {
  const e = etat(jeu), r = e === "ouvert" && record(jeu);
  return r ? TEXTES.record.replace("%n", r.score) + (r.mode && TEXTES.mode.replace("%m", r.mode)) : TEXTES[e];
}

const liste = document.getElementById("jeux"), fenetre = document.getElementById("fenetre"), [titreJeu, vignette, etatJeu, entree, saisie, alerte, activite] = ["fenetre-titre", "vignette", "fenetre-etat", "entree", "code", "alerte", "activite"].map((id) => document.getElementById(id)), formulaire = fenetre.querySelector("form");
const caseDe = (id) => liste.querySelector(`[data-jeu="${id}"]`);
const CADENAS = `<svg class="cadenas" viewBox="0 0 12 14" shape-rendering="crispEdges" aria-hidden="true"><path fill="#ffd23c" d="M3 0h6v1h1v5h2v8H0V6h2V1h1zM4 2v4h4V2z"/><path fill="#101018" d="M5 8h2v4H5z"/></svg>`;
let demande = null;

/* un bouton invisible sur chaque point de la carte ; le clic est suivi dans carte.js : le personnage marche, puis la fenêtre s'ouvre */
function afficher() {
  for (const jeu of JEUX) {
    let li = caseDe(jeu.id); if (!li) { li = document.createElement("li"); li.className = "jeu"; li.dataset.jeu = jeu.id; li.innerHTML = `<button type="button" aria-haspopup="dialog"><span class="invisible"></span></button>`; liste.append(li); }
    li.dataset.etat = etat(jeu); li.querySelector("span").textContent = typo(`${jeu.jeu}, ${phrase(jeu)}`);
  }
  document.dispatchEvent(new Event("jeux-affiches"));
}

/* la fenêtre d'un jeu : ouvert, « Entrée » ; fermé, le code ; bientôt, seulement l'activité */
function remplir(jeu, mot) {
  const e = etat(jeu); demande = jeu; saisie.value = alerte.textContent = "";
  const nom = document.createElement("span"); nom.className = "invisible"; nom.textContent = typo(jeu.jeu);
  const lettres = jeu.lettres || [], dpr = devicePixelRatio || 1, place = Math.min(560, innerWidth) - 120, plusLong = Math.max(1, ...lettres.map((t) => t.length)) * 6 + 3, taille = Math.floor(Math.min(4, place / plusLong) * dpr) / dpr; // pixels entiers : lettres nettes
  titreJeu.replaceChildren(nom, ...lettres.map((t) => { const l = DESSINS.ecrire(t, "#ffd23c", taille, "#101018"); l.ariaHidden = "true"; return l; }));
  vignette.hidden = !jeu.vignette; vignette.dataset.etat = e; vignette.innerHTML = jeu.vignette ? `<img src="images/${jeu.vignette}" alt="" width="1280" height="720">${e === "ferme" ? CADENAS : ""}` : "";
  etatJeu.textContent = typo(mot || (e === "ferme" ? TEXTES.aide.replace("%a", jeu.activite) : e === "bientot" ? TEXTES.arrive : record(jeu) ? phrase(jeu) : ""));
  entree.hidden = e !== "ouvert"; if (jeu.lien) entree.href = jeu.lien; formulaire.hidden = e !== "ferme"; activite.parentElement.hidden = e === "ouvert"; activite.href = `/${jeu.id}/`;
}
function demander(jeu) {
  if (fenetre.open) return; remplir(jeu); fenetre.showModal();
  if (!entree.hidden) entree.focus(); else if (!formulaire.hidden && matchMedia("(hover:hover)").matches) saisie.focus(); // au doigt, le clavier de l'écran cacherait la vignette
}
formulaire.onsubmit = (e) => {
  e.preventDefault(); const jeu = demande, refus = (t) => { alerte.textContent = typo(t); saisie.focus(); saisie.select(); };
  if (!saisie.value.trim()) return refus(TEXTES.vide);
  if (!ILE.juste(jeu.id, saisie.value)) return refus(TEXTES.faux);
  if (!ILE.ajouter(jeu.id)) return refus(TEXTES.sansMemoire);
  afficher(); remplir(jeu, TEXTES.gagne); entree.focus();
  /* le cadenas saute et la couleur revient */
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  vignette.classList.add("gagne"); vignette.insertAdjacentHTML("beforeend", CADENAS);
  vignette.lastElementChild.onanimationend = (f) => { f.target.remove(); vignette.classList.remove("gagne"); };
};
fenetre.querySelector(".fermer").onclick = () => fenetre.close();
fenetre.onclick = (e) => { if (e.target === fenetre) fenetre.close(); }; // clic à côté de la fenêtre
for (const jeu of JEUX) if (jeu.vignette) new Image().src = "images/" + jeu.vignette; // prêtes quand la fenêtre s'ouvre
afficher();
addEventListener("pageshow", (e) => { if (e.persisted) { fenetre.close(); afficher(); } }); // retour depuis un jeu : records à jour
addEventListener("storage", afficher); // activité finie dans un autre onglet
