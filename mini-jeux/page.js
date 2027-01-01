/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/mini-jeux/ */
/* LA PAGE DE L'ÎLE : quels jeux sont ouverts, leurs liens, leurs records et la fenêtre du code. Textes et jeux : reglages.js. Codes : ile.js.
   Essais : node outils/mini-jeux/essai-page.mjs */
const lireMemoire = (cle) => { try { return JSON.parse(localStorage.getItem(cle)); } catch { return null; } };
const typo = (t) => t.replace(/ ([?!:»])/g, "\u00a0$1").replace(/« /g, "«\u00a0");
/* ouvert si l'île le sait déjà, ou si l'activité a été finie avant la création de l'île */
const etat = (jeu) => jeu.bientot ? "bientot" : ILE.contient(jeu.id) || lireMemoire(jeu.id)?.fini === true ? "ouvert" : "ferme";
/* meilleur score de cet ordinateur ; Pokémon Évolution a deux modes : le normal d'abord, et toujours son nom à côté */
function record(cle) {
  const meilleur = (l) => Array.isArray(l) ? Math.max(0, ...l.map((r) => r?.score).filter(Number.isFinite)) : 0, t = cle && lireMemoire(cle); if (!t) return null;
  for (const [mode, l] of Array.isArray(t) ? [["", t]] : [["normal", t.normal], ["facile", t.facile]]) if (meilleur(l)) return { score: meilleur(l), mode };
  return null;
}
function phrase(jeu) {
  const e = etat(jeu), r = e === "ouvert" && record(jeu.score);
  return r ? TEXTES.record.replace("%n", r.score) + (r.mode && TEXTES.mode.replace("%m", r.mode)) : TEXTES[e];
}

const liste = document.getElementById("jeux"), fenetre = document.getElementById("fenetre"), saisie = document.getElementById("code"), alerte = document.getElementById("alerte"), annonce = document.getElementById("annonce");
const caseDe = (id) => liste.querySelector(`[data-jeu="${id}"]`);
const CADENAS = `<svg class="cadenas" viewBox="0 0 12 14" shape-rendering="crispEdges" aria-hidden="true"><path fill="#ffd23c" d="M3 0h6v1h1v5h2v8H0V6h2V1h1zM4 2v4h4V2z"/><path fill="#101018" d="M5 8h2v4H5z"/></svg>`;
let demande = null;

/* ne refait que ce qui a changé : le clavier reste où il est */
function afficher() {
  for (const jeu of JEUX) {
    const e = etat(jeu), p = phrase(jeu); let li = caseDe(jeu.id); if (li && li.dataset.etat === e && li.dataset.phrase === p) continue;
    if (!li) { li = document.createElement("li"); li.className = "jeu"; li.dataset.jeu = jeu.id; liste.append(li); }
    li.dataset.etat = e; li.dataset.phrase = p;
    const image = jeu.vignette ? `<span class="cadre"><img src="images/${jeu.vignette}" alt="" width="528" height="297">${e === "ferme" ? CADENAS : ""}</span>` : "";
    const mot = `<span class="invisible"><b>${typo(jeu.jeu)}</b>, ${typo(p)}</span>`;
    li.innerHTML = e === "ouvert" ? `<a href="${jeu.lien}">${image}${mot}</a>` : e === "ferme" ? `<button type="button" aria-haspopup="dialog">${image}${mot}</button>` : `<div>${image}${mot}</div>`;
    const b = li.querySelector("button"); if (b) b.onclick = () => demander(jeu);
  }
  document.dispatchEvent(new Event("jeux-affiches"));
}

function demander(jeu) {
  demande = jeu; saisie.value = alerte.textContent = "";
  document.getElementById("fenetre-titre").textContent = typo(jeu.jeu); document.getElementById("fenetre-aide").textContent = typo(TEXTES.aide.replace("%a", jeu.activite));
  document.getElementById("activite").href = `/${jeu.id}/`; fenetre.showModal(); saisie.focus();
}
fenetre.querySelector("form").onsubmit = (e) => {
  e.preventDefault(); const jeu = demande, refus = (t) => { alerte.textContent = typo(t); saisie.focus(); saisie.select(); };
  if (!saisie.value.trim()) return refus(TEXTES.vide);
  if (!ILE.juste(jeu.id, saisie.value)) return refus(TEXTES.faux);
  if (!ILE.ajouter(jeu.id)) return refus(TEXTES.sansMemoire);
  fenetre.close(); afficher(); caseDe(jeu.id).querySelector("a").focus({ preventScroll: true });
  annonce.textContent = typo(TEXTES.gagne.replace("%j", jeu.jeu)); document.dispatchEvent(new CustomEvent("mini-jeu-ouvert", { detail: jeu.id }));
};
fenetre.querySelector(".fermer").onclick = () => fenetre.close();
fenetre.onclick = (e) => { if (e.target === fenetre) fenetre.close(); }; // clic à côté de la fenêtre
afficher();
addEventListener("pageshow", (e) => { if (e.persisted) afficher(); }); // retour depuis un jeu : records à jour
addEventListener("storage", afficher); // activité finie dans un autre onglet
