// Ressources : la classe et la recherche se combinent. Sans JavaScript, tout reste affiché.
const champ = document.getElementById("champ");
if (champ) {
  const boutons = [...document.querySelectorAll("[data-n]")], fiches = [...document.querySelectorAll(".fiche")];
  const groupes = [...document.querySelectorAll(".groupe")], vide = document.getElementById("vide");
  // « Pokemon » doit trouver « Pokémon »
  const simple = t => t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/’/g, "'").toLowerCase();
  const textes = new Map(fiches.map(f => [f, simple(f.textContent)]));
  let classe = "";
  const affiche = () => {
    const mots = simple(champ.value).split(/\s+/).filter(Boolean);
    fiches.forEach(f => f.hidden = Boolean(classe) && f.dataset.classe !== classe || !mots.every(m => textes.get(f).includes(m)));
    groupes.forEach(g => g.hidden = !g.querySelector(".fiche:not([hidden])"));
    boutons.forEach(b => b.setAttribute("aria-pressed", b.dataset.n === classe));
    const v = fiches.filter(f => !f.hidden).length;
    vide.hidden = v > 0;
    document.getElementById("compte").textContent = v ? `${v} activité${v > 1 ? "s" : ""} ${classe ? "en " + classe : mots.length ? "trouvée" + (v > 1 ? "s" : "") : "au total"}` : "Aucune activité ne correspond à cette recherche";
  };
  boutons.forEach(b => b.onclick = () => { classe = classe === b.dataset.n ? "" : b.dataset.n; affiche(); });
  champ.oninput = affiche;
  document.getElementById("tout").onclick = () => { classe = champ.value = ""; affiche(); champ.focus(); };
  affiche();   // le navigateur peut avoir gardé une recherche au retour en arrière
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
