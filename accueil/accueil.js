/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
// Choisir une classe : on ne garde que ses activités. Sans JavaScript, tout reste affiché.
const boutons = [...document.querySelectorAll("[data-n]")], cartes = [...document.querySelectorAll("#liste>li")];
function filtre(n) {
  cartes.forEach(c => c.hidden = Boolean(n) && c.dataset.classe !== n);
  boutons.forEach(b => b.setAttribute("aria-pressed", b.dataset.n === n));
  document.body.dataset.classe = n;
  const v = cartes.filter(c => !c.hidden && c.dataset.classe).length;
  document.getElementById("compte").textContent = `${v} activité${v > 1 ? "s" : ""} ${n ? "en " + n : "au total"}`;
}
boutons.forEach(b => b.onclick = () => {
  filtre(b.getAttribute("aria-pressed") === "true" ? "" : b.dataset.n);
  // Si la liste est sous l'écran, on y descend : l'élève voit tout de suite le résultat
  const l = document.getElementById("activites");
  if (l.getBoundingClientRect().top > innerHeight * .6) l.scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion:reduce)").matches ? "auto" : "smooth" });
});
