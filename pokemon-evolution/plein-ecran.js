/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
/* Bouton « Plein écran ». Même fichier dans nouveaux-alleles/, apocalypse/ et monsieur-lapin/ : corriger les trois ensemble.
   Ordinateur et tablette : plein écran du navigateur.
   Téléphone Android : plein écran, et l'écran passe tout seul à l'horizontale, même si sa rotation est verrouillée.
   iPhone : Apple ne permet pas le plein écran. La page pivote alors d'un quart de tour (classe « pivote », style.css) tant que
   le téléphone est tenu droit. */
const PIVOT = {
  oui: false,
  taille: () => PIVOT.oui ? [document.body.clientWidth, document.body.clientHeight] : [innerWidth, innerHeight],
  /* où est le doigt, et où est un élément, dans le sens de lecture de l'activité */
  point: (e) => PIVOT.oui ? [e.clientY, innerWidth - e.clientX] : [e.clientX, e.clientY],
  boite: (el) => { const r = el.getBoundingClientRect(); return PIVOT.oui ? { left: r.top, top: innerWidth - r.right, width: r.height, height: r.width } : r; },
};
(() => {
  const bouton = document.getElementById("btn-plein"), page = document.documentElement;
  const debout = matchMedia("(orientation:portrait) and (max-width:700px) and (pointer:coarse)"); // téléphone tenu droit, comme #tourner dans style.css
  let voulu = false;

  function regler() {
    const avant = PIVOT.oui;
    PIVOT.oui = voulu && debout.matches;
    page.classList.toggle("pivote", PIVOT.oui);
    bouton.hidden = !(document.fullscreenEnabled || debout.matches);
    bouton.textContent = PIVOT.oui || document.fullscreenElement ? "Quitter le plein écran" : "Plein écran";
    if (PIVOT.oui !== avant) ajuster();
  }
  async function basculer() {
    if (PIVOT.oui || document.fullscreenElement) { voulu = false; if (document.fullscreenElement) document.exitFullscreen(); regler(); return; }
    const telephone = debout.matches;
    if (document.fullscreenEnabled) {
      try {
        await page.requestFullscreen({ navigationUI: "hide" });
        if (telephone) await screen.orientation.lock("landscape");
        return;
      } catch { /* refusé par ce navigateur : on fait pivoter la page */ }
    }
    if (telephone) { voulu = true; regler(); }
  }
  bouton.onclick = document.getElementById("btn-tourner").onclick = basculer;
  document.addEventListener("fullscreenchange", () => { if (!document.fullscreenElement) voulu = false; regler(); });
  debout.addEventListener("change", regler);
  regler();
})();
