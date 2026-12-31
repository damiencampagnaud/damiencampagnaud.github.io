/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
/* Bouton « Plein écran ». Même fichier dans nouveaux-alleles/, apocalypse/ et monsieur-lapin/ : corriger les trois ensemble.
   Ordinateur et tablette : plein écran du navigateur.
   Téléphone Android : plein écran, et l'écran passe tout seul à l'horizontale, même si sa rotation est verrouillée.
   iPhone : Apple ne permet pas le plein écran. horizontal.html affiche alors l'activité pivotée d'un quart de tour. */
(() => {
  const bouton = document.getElementById("btn-plein"), page = document.documentElement;
  const debout = matchMedia("(orientation:portrait) and (max-width:700px) and (pointer:coarse)"); // téléphone tenu droit, comme #tourner dans style.css
  let pivotee = false;
  try { pivotee = frameElement?.id === "pivot"; } catch { /* activité intégrée dans un autre site */ }

  function regler() {
    bouton.hidden = !(pivotee || document.fullscreenEnabled || debout.matches);
    bouton.textContent = pivotee || document.fullscreenElement ? "Quitter le plein écran" : "Plein écran";
  }
  async function basculer() {
    if (pivotee) { parent.location.replace("./" + location.hash); return; }
    if (document.fullscreenElement) { document.exitFullscreen(); return; }
    const telephone = debout.matches;
    if (document.fullscreenEnabled) {
      try {
        await page.requestFullscreen({ navigationUI: "hide" });
        if (!telephone) return;
        await screen.orientation.lock("landscape"); return;
      } catch { /* refusé par ce navigateur : on fait pivoter la page */ }
    }
    if (telephone) location.href = "horizontal.html" + location.hash;
  }
  bouton.onclick = document.getElementById("btn-tourner").onclick = basculer;
  document.addEventListener("fullscreenchange", regler);
  debout.addEventListener("change", regler);
  if (pivotee) document.getElementById("site").target = "_top"; // sinon l'accueil du site s'ouvrirait pivoté
  regler();
})();
