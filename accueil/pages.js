/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
// Ressources et Publications : la recherche, et sur Ressources la classe, qui se combinent. Sans JavaScript, tout reste affiché.
const champ = document.getElementById("champ");
if (champ) {
  const boutons = [...document.querySelectorAll("[data-n]")], fiches = [...document.querySelectorAll(".activite,.groupe .fiche")];
  const groupes = [...document.querySelectorAll(".groupe")], nom = groupes.length ? "publication" : "activité";
  const vide = document.getElementById("vide");
  // « Pokemon » doit trouver « Pokémon »
  const simple = t => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/’/g, "'").toLowerCase();
  const textes = new Map(fiches.map(f => [f, simple((f.closest(".groupe")?.querySelector("h2").textContent ?? "") + " " + f.textContent)]));
  let classe = "";
  const affiche = () => {
    const mots = simple(champ.value).split(/\s+/).filter(Boolean);
    fiches.forEach(f => f.hidden = Boolean(classe) && f.dataset.classe !== classe || !mots.every(m => textes.get(f).includes(m)));
    groupes.forEach(g => g.hidden = !g.querySelector(".fiche:not([hidden])"));
    boutons.forEach(b => b.setAttribute("aria-pressed", b.dataset.n === classe));
    const v = fiches.filter(f => !f.hidden).length;
    vide.hidden = v > 0;
    document.getElementById("compte").textContent = v ? `${v} ${nom}${v > 1 ? "s" : ""} ${classe ? "en " + classe : mots.length ? "trouvée" + (v > 1 ? "s" : "") : "au total"}` : `Aucune ${nom} ne correspond à cette recherche`;
  };
  boutons.forEach(b => b.onclick = () => { classe = classe === b.dataset.n ? "" : b.dataset.n; affiche(); });
  champ.oninput = affiche;
  document.getElementById("tout").onclick = () => { classe = champ.value = ""; affiche(); champ.focus(); };

  affiche();   // le navigateur peut avoir gardé une recherche au retour en arrière
  if (!groupes.length) vignettes(fiches);
}

// Ressources : un clic sur une vignette l'agrandit et montre sa fiche. Une seule ouverte à la fois, comme sur le premier site
function vignettes(fiches) {
  const boutonDe = f => f.querySelector("h3 button");
  const ouvre = f => fiches.forEach(g => {
    g.classList.toggle("repliee", g !== f);
    boutonDe(g).setAttribute("aria-expanded", g === f);
  });
  let encours;
  const bascule = (f, ouvrir) => {
    const change = () => { ouvre(ouvrir ? f : null); boutonDe(f).focus({ preventScroll: true }); f.scrollIntoView({ block: "nearest" }); };
    if (!document.startViewTransition || document.hidden || matchMedia("(prefers-reduced-motion:reduce)").matches) return change();
    fiches.forEach((g, i) => g.style.viewTransitionName = "activite" + i);
    document.documentElement.classList.add("anime");
    const effet = encours = document.startViewTransition(change);
    effet.ready.catch(() => {});   // un autre clic a déjà pris la suite
    effet.finished.finally(() => {
      if (effet !== encours) return;
      fiches.forEach(g => g.style.viewTransitionName = "");
      document.documentElement.classList.remove("anime");
    });
  };
  fiches.forEach(f => {
    const titre = f.querySelector("h3"), b = document.createElement("button"), r = document.createElement("button");
    b.append(...titre.childNodes);
    titre.append(b);
    r.className = "btn blanc reduire";
    r.innerHTML = '<i class="ic ic-fermer" aria-hidden="true"></i>';
    r.setAttribute("aria-label", "Réduire la fiche");
    f.append(r);
    b.onclick = f.querySelector("img").onclick = () => bascule(f, f.classList.contains("repliee"));
    r.onclick = () => bascule(f, false);
    f.onkeydown = e => { if (e.key === "Escape" && !f.classList.contains("repliee")) bascule(f, false); };
  });
  ouvre(document.getElementById(decodeURIComponent(location.hash.slice(1)))?.closest(".activite"));   // /ressources/#apocalypse ouvre cette fiche
}

// Contact : copier une adresse
document.querySelectorAll("[data-copy]").forEach(b => b.onclick = async () => {
  const message = document.getElementById("copie");
  message.textContent = "";
  try {
    await navigator.clipboard.writeText(b.dataset.copy);
    message.textContent = "Adresse copiée dans le presse-papier";
  } catch {
    getSelection().selectAllChildren(b.parentElement.querySelector("a"));
    message.textContent = "La copie n'a pas fonctionné. L'adresse est sélectionnée, il reste à la copier au clavier";
  }
});
