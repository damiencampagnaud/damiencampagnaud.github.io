/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
// Contact : le logo de Damien passe d'une activité à l'autre. La coquille a sept loges, une par activité : la loge s'allume à la couleur de l'activité et le D porte son symbole.
// Survol, toucher ou clavier : on choisit une loge. Avec « réduire les animations », le logo ne change que si on le demande. Sans JavaScript, le logo simple reste affiché.
(() => {
  const place = document.querySelector(".avec-logo>.logo");
  if (!place) return;
  const ATTENTE = 3200;   // millisecondes sur chaque activité
  // De la plus petite loge à la plus grande. Symboles : le point (5, 0) est le milieu du D
  const ACTIVITES = [
    { nom: "La vie en mouvement", couleur: "#72D7DC", symbole: `<g class="patte"><path d="M-29 0C-29 -9 -21 -11 -15 -13C-5 -18 7 -29 23 -34C19 -22 12 -13 4 -8C15 -12 28 -8 41 0C28 8 15 12 4 8C12 13 19 22 23 34C7 29 -5 18 -15 13C-21 11 -29 9 -29 0Z"/></g>` },
    { nom: "L'apparition de nouveaux allèles", couleur: "#FFD23F", symbole: `<g clip-path="url(#loge-fenetre)"><g class="adn"><g fill="none" stroke="var(--fond)" stroke-linecap="round"><path stroke-width="7" d="M-15.5 -36C-15.5 -22.9 25.5 -13.1 25.5 0"/><path stroke-width="5" d="M-13.58 -31H23.58M-13.58 -5H23.58"/><path stroke="var(--d)" stroke-linecap="butt" pathLength="1" stroke-width="14" stroke-dasharray="0 .37 .26 1" d="M25.5 -36C25.5 -22.9 -15.5 -13.1 -15.5 0"/><path stroke-width="7" d="M25.5 -36C25.5 -22.9 -15.5 -13.1 -15.5 0"/><path stroke-width="7" d="M-15.5 0C-15.5 13.1 25.5 22.9 25.5 36"/><path stroke-width="5" d="M-13.58 5H23.58M-13.58 31H23.58"/><path stroke="var(--d)" stroke-linecap="butt" pathLength="1" stroke-width="14" stroke-dasharray="0 .37 .26 1" d="M25.5 0C25.5 13.1 -15.5 22.9 -15.5 36"/><path stroke-width="7" d="M25.5 0C25.5 13.1 -15.5 22.9 -15.5 36"/><path stroke-width="7" d="M-15.5 36C-15.5 49.1 25.5 58.9 25.5 72"/><path stroke-width="5" d="M-13.58 41H23.58M-13.58 67H23.58"/><path stroke="var(--d)" stroke-linecap="butt" pathLength="1" stroke-width="14" stroke-dasharray="0 .37 .26 1" d="M25.5 36C25.5 49.1 -15.5 58.9 -15.5 72"/><path stroke-width="7" d="M25.5 36C25.5 49.1 -15.5 58.9 -15.5 72"/><path stroke-width="7" d="M-15.5 72C-15.5 85.1 25.5 94.9 25.5 108"/><path stroke-width="5" d="M-13.58 77H23.58M-13.58 103H23.58"/><path stroke="var(--d)" stroke-linecap="butt" pathLength="1" stroke-width="14" stroke-dasharray="0 .37 .26 1" d="M25.5 72C25.5 85.1 -15.5 94.9 -15.5 108"/><path stroke-width="7" d="M25.5 72C25.5 85.1 -15.5 94.9 -15.5 108"/></g></g></g>` },
    { nom: "Apocalypse", couleur: "#B7CF5A", symbole: `<g class="virus"><path stroke="var(--fond)" stroke-width="5.4" d="M24 0L37 0M19.55 12.21L29.51 20.57M8.3 18.71L10.56 31.51M-4.5 16.45L-11 27.71M-12.85 6.5L-25.07 10.94M-12.85 -6.5L-25.07 -10.94M-4.5 -16.45L-11 -27.71M8.3 -18.71L10.56 -31.51M19.55 -12.21L29.51 -20.57"/><g fill="var(--fond)"><circle cx="37" cy="0" r="5.6"/><circle cx="29.51" cy="20.57" r="5.6"/><circle cx="10.56" cy="31.51" r="5.6"/><circle cx="-11" cy="27.71" r="5.6"/><circle cx="-25.07" cy="10.94" r="5.6"/><circle cx="-25.07" cy="-10.94" r="5.6"/><circle cx="-11" cy="-27.71" r="5.6"/><circle cx="10.56" cy="-31.51" r="5.6"/><circle cx="29.51" cy="-20.57" r="5.6"/><circle cx="5" cy="0" r="21"/></g><g fill="var(--d)"><circle cx="-2" cy="-6" r="4.2"/><circle cx="12" cy="-2" r="4.2"/><circle cx="3" cy="9" r="4.2"/></g></g>` },
    { nom: "Enquête policière", couleur: "#E9A94B", symbole: `<g class="empreinte"><path class="trait" pathLength="1" stroke-width="5.6" d="M5 -3C5 14 4 24 0 34"/><path class="trait" pathLength="1" stroke-width="5.6" d="M-6 28C-4 18 -5 8 -5 -3A10 10 0 0 1 15 -3C15 14 14 24 11 35"/><path class="trait" pathLength="1" stroke-width="5.6" d="M-16 20C-14 12 -15 4 -15 -3A20 20 0 0 1 25 -3C25 10 24 20 22 28"/><path class="trait" pathLength="1" stroke-width="5.6" d="M-25 9V-3A30 30 0 0 1 20 -29"/><path class="trait" pathLength="1" stroke-width="5.6" d="M29 -21A30 30 0 0 1 35 -3V13"/></g>` },
    { nom: "Pokémon Évolution", couleur: "#FF7A5C", symbole: `<g class="ball"><g class="moitie"><path fill="var(--encre)" d="M-200 13H200V200H-200Z"/><path d="M-200 5H200V13H-200Z"/></g><path class="trait" pathLength="1" stroke-width="6" d="M4.5 0V-12.5"/><path class="trait long" pathLength="1" stroke-width="6" d="M4.5 -12.5L-18 -35"/><path class="trait" pathLength="1" stroke-width="6" d="M4.5 -12.5L15.75 -23.75"/><path class="trait fin" pathLength="1" stroke-width="6" d="M15.75 -23.75L4.5 -35"/><path class="trait fin" pathLength="1" stroke-width="6" d="M15.75 -23.75L27 -35"/><circle class="bout" cx="-18" cy="-35" r="5.4"/><circle class="bout" cx="4.5" cy="-35" r="5.4"/><circle class="bout" cx="27" cy="-35" r="5.4"/><g class="bouton"><circle cx="5" cy="9" r="17"/><circle fill="var(--encre)" cx="5" cy="9" r="10"/></g></g>` },
    { nom: "Qui a tué Monsieur Lapin ?", couleur: "#F2A0B4", symbole: `<g class="lapin"><g class="lapin-corps"><g class="lapin-tete"><path fill="var(--fond)" d="M-12.94 -44.73A8.2 22 -9 1 1 -6.06 -1.27A8.2 22 -9 1 1 -12.94 -44.73ZM15.94 -44.73A8.2 22 9 1 1 9.06 -1.27A8.2 22 9 1 1 15.94 -44.73Z"/><path fill="var(--d)" d="M-11.61 -36.35A3.28 14.52 -9 1 1 -7.07 -7.67A3.28 14.52 -9 1 1 -11.61 -36.35ZM14.61 -36.35A3.28 14.52 9 1 1 10.07 -7.67A3.28 14.52 9 1 1 14.61 -36.35Z"/><circle cx="1.5" cy="8" r="21.5" fill="var(--d)" stroke="var(--fond)" stroke-width="4"/><path fill="var(--fond)" stroke="var(--fond)" stroke-width="2" stroke-linejoin="round" d="M-2.25 13H5.25L1.5 17.25Z"/><circle fill="var(--fond)" cx="-6.8" cy="5" r="3.9"/><circle class="oeil" fill="var(--fond)" cx="9.8" cy="5" r="3.9"/><path class="clin" fill="none" stroke="var(--fond)" stroke-width="3.4" stroke-linecap="round" d="M5 6.6Q9.8 1.4 14.6 6.6"/></g></g><g class="loupe" fill="none" stroke="var(--fond)"><path stroke-width="12" stroke-linecap="round" d="M17 24L27.5 32.5"/><circle cx="1.5" cy="8" r="21.5" stroke-width="7.5"/></g></g>` },
    { nom: "Journée des Sciences", couleur: "#5CC3F5", symbole: `<g class="goutte"><path d="M5 -38C-4 -23 -19 -8 -19 9A24 24 0 0 0 29 9C29 -8 14 -23 5 -38Z"/><path class="trait creux" stroke-width="5" d="M-9 10A14 14 0 0 0 3 23"/></g>` }];
  const LOGES = ["M200.5 55.6L197.9 52.1L195.1 48.7L192.2 45.4L189.0 42.3L185.8 39.3L182.3 36.5L178.7 33.8L175.0 31.3L171.2 29.0L167.2 26.8L163.1 24.9L158.9 23.1L154.6 21.5L150.0 44.3L153.2 45.2L156.3 46.3L159.4 47.5L162.5 48.8L165.5 50.3L168.4 51.9L171.2 53.6L174.0 55.5L176.6 57.5L179.2 59.7L181.6 61.9L184.0 64.2L186.3 66.7Z",
    "M146.8 19.9L142.3 18.9L137.7 18.1L133.1 17.5L128.4 17.1L123.7 17.0L118.9 17.1L114.2 17.4L109.4 18.0L104.7 18.7L100.0 19.8L95.3 21.0L90.7 22.5L86.1 24.2L100.1 49.3L103.1 47.9L106.2 46.6L109.3 45.5L112.5 44.6L115.8 43.8L119.0 43.1L122.3 42.6L125.6 42.2L128.9 42.0L132.3 42.0L135.6 42.1L138.9 42.3L142.2 42.7Z",
    "M79.2 28.0L74.8 30.3L70.6 32.9L66.4 35.6L62.4 38.6L58.4 41.7L54.7 45.1L51.1 48.6L47.6 52.3L44.3 56.3L41.2 60.4L38.3 64.6L35.6 69.0L33.1 73.6L65.5 85.5L66.8 82.5L68.4 79.5L70.0 76.7L71.8 73.9L73.8 71.1L75.8 68.5L78.0 66.0L80.3 63.6L82.6 61.2L85.1 59.0L87.7 56.9L90.4 55.0L93.2 53.1Z",
    "M30.4 81.0L28.4 85.9L26.7 90.9L25.2 95.9L24.0 101.1L23.0 106.4L22.3 111.7L21.8 117.1L21.6 122.5L21.7 127.9L22.0 133.4L22.6 138.8L23.5 144.2L24.6 149.7L62.7 135.6L61.8 132.4L61.0 129.1L60.4 125.9L60.0 122.6L59.7 119.3L59.5 115.9L59.5 112.6L59.7 109.3L60.0 106.0L60.4 102.7L61.0 99.4L61.8 96.1L62.7 92.9Z",
    "M27.4 157.1L29.2 162.4L31.2 167.6L33.6 172.7L36.2 177.7L39.0 182.7L42.1 187.5L45.4 192.1L49.0 196.6L52.8 201.0L56.9 205.1L61.1 209.1L65.6 212.9L70.3 216.5L93.2 175.4L90.4 173.5L87.7 171.6L85.1 169.5L82.6 167.3L80.3 165.0L78.0 162.5L75.8 160.0L73.8 157.4L71.8 154.7L70.0 151.9L68.4 149.0L66.8 146.0L65.5 143.0Z",
    "M77.2 220.3L82.3 223.4L87.6 226.2L93.0 228.7L98.6 231.0L104.3 233.0L110.1 234.7L116.0 236.2L122.0 237.3L128.1 238.2L134.2 238.7L140.4 239.0L146.7 239.0L152.9 238.6L142.2 185.8L138.9 186.2L135.6 186.5L132.3 186.6L128.9 186.5L125.6 186.3L122.3 185.9L119.0 185.4L115.8 184.8L112.5 184.0L109.3 183.0L106.2 181.9L103.1 180.6L100.1 179.2Z",
    "M160.6 237.0L166.9 236.0L173.1 234.6L179.2 232.9L185.3 230.9L191.3 228.6L197.1 225.9L202.9 223.0L208.6 219.8L214.1 216.3L219.4 212.5L224.6 208.4L229.6 204.0L234.4 199.4L186.3 161.8L184.0 164.3L181.6 166.6L179.2 168.9L176.6 171.0L174.0 173.0L171.2 174.9L168.4 176.6L165.5 178.2L162.5 179.7L159.4 181.1L156.3 182.3L153.2 183.3L150.0 184.2Z"];
  const D = "M93.8 62.3H131.8A52 52 0 0 1 131.8 166.3H93.8Z";
  const calme = matchMedia("(prefers-reduced-motion:reduce)");

  const bloc = document.createElement("div");
  bloc.className = "loges";
  bloc.innerHTML = `<svg viewBox="0 0 256 256" role="group" aria-label="Logo de Damien Campagnaud : une loge par activité">
    <clipPath id="loge-d"><path d="${D}"/></clipPath><clipPath id="loge-fenetre"><path d="M-40 -36H50V36H-40Z"/></clipPath>
    ${LOGES.map((l, i) => `<path class="loge" role="button" tabindex="0" aria-label="${ACTIVITES[i].nom}" d="${l}"/>`).join("")}
    <path class="lettre" d="${D}"/><g clip-path="url(#loge-d)"><g transform="translate(131.8 114.3)"><g class="symbole fixe"></g></g></g></svg><p></p>`;
  place.replaceWith(bloc);
  const svg = bloc.firstChild, nom = bloc.lastChild, symbole = svg.querySelector(".symbole"), loges = [...svg.querySelectorAll(".loge")];
  let ici = 0, occupe = false, voulu = null, minuteur;

  const allume = () => { bloc.style.setProperty("--d", ACTIVITES[ici].couleur); loges.forEach((l, i) => { l.classList.toggle("ici", i === ici); l.setAttribute("aria-pressed", i === ici); }); };
  const dessine = () => { symbole.innerHTML = ACTIVITES[ici].symbole; nom.textContent = ACTIVITES[ici].nom; };
  const joue = (images, duration, easing) => calme.matches ? null : symbole.animate(images, { duration, easing, fill: "both" }).finished;
  async function va(i) {
    if (occupe) { voulu = i; return; }   // pendant un changement, on retient le dernier choix
    if (i === ici) return attends();
    occupe = true; voulu = null; ici = i; clearTimeout(minuteur);
    allume();
    await joue([{ opacity: 1, transform: "none" }, { opacity: 0, transform: "scale(.6)" }], 300, "ease-in");
    symbole.classList.remove("fixe");
    dessine();
    await joue([{ opacity: 0, transform: "scale(.6)" }, { opacity: 1, transform: "none" }], 450, "cubic-bezier(.22,1,.36,1)");
    symbole.getAnimations().forEach(a => a.cancel());
    occupe = false;
    if (voulu !== null && voulu !== ici) va(voulu); else attends();
  }
  function attends() {
    clearTimeout(minuteur);
    minuteur = setTimeout(() => calme.matches || document.hidden || svg.matches(":hover") || svg.querySelector(":focus-visible") ? attends() : va((ici + 1) % ACTIVITES.length), ATTENTE);
  }
  loges.forEach((l, i) => {
    l.onclick = () => va(i);
    l.onpointerenter = e => { if (e.pointerType === "mouse") va(i); };
    l.onkeydown = e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); va(i); } };
  });
  allume(); dessine(); attends();
})();
