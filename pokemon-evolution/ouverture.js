/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
/* Écran d'ouverture : le logo de Damien se construit, la coquille s'enroule vers le D, puis l'activité apparaît en fondu.
   Même fichier dans nouveaux-alleles/, apocalypse/, monsieur-lapin/ et la-vie-en-mouvement/ : corriger les quatre ensemble.
   Réglages sur la balise <script> : data-logo (adn, virus, patte, lapin ou ball), data-titre, data-calme (clé du bouton « Animations »).
   Un clic ou une touche passe tout de suite au fondu. Il ne se montre pas quand on recharge une page au milieu de l'activité. */
(() => {
  const { logo, titre, calme: cle } = document.currentScript.dataset;
  if (!["", "#", "#accueil"].includes(location.hash)) return;
  let calme = matchMedia("(prefers-reduced-motion:reduce)").matches;
  try { calme ||= !!(cle && localStorage.getItem(cle)); } catch { /* stockage indisponible */ }
  const DUREE = calme ? 1200 : ["lapin", "ball"].includes(logo) ? 2650 : 2400, SORTIE = 720, FONDU = 550, ATTENTE = 6000; // en millisecondes ; ATTENTE : la plus longue si la page tarde à charger

  const COQUILLE = ["M200.5 55.6L197.9 52.1L195.1 48.7L192.2 45.4L189.0 42.3L185.8 39.3L182.3 36.5L178.7 33.8L175.0 31.3L171.2 29.0L167.2 26.8L163.1 24.9L158.9 23.1L154.6 21.5L150.0 44.3L153.2 45.2L156.3 46.3L159.4 47.5L162.5 48.8L165.5 50.3L168.4 51.9L171.2 53.6L174.0 55.5L176.6 57.5L179.2 59.7L181.6 61.9L184.0 64.2L186.3 66.7Z",
    "M146.8 19.9L142.3 18.9L137.7 18.1L133.1 17.5L128.4 17.1L123.7 17.0L118.9 17.1L114.2 17.4L109.4 18.0L104.7 18.7L100.0 19.8L95.3 21.0L90.7 22.5L86.1 24.2L100.1 49.3L103.1 47.9L106.2 46.6L109.3 45.5L112.5 44.6L115.8 43.8L119.0 43.1L122.3 42.6L125.6 42.2L128.9 42.0L132.3 42.0L135.6 42.1L138.9 42.3L142.2 42.7Z",
    "M79.2 28.0L74.8 30.3L70.6 32.9L66.4 35.6L62.4 38.6L58.4 41.7L54.7 45.1L51.1 48.6L47.6 52.3L44.3 56.3L41.2 60.4L38.3 64.6L35.6 69.0L33.1 73.6L65.5 85.5L66.8 82.5L68.4 79.5L70.0 76.7L71.8 73.9L73.8 71.1L75.8 68.5L78.0 66.0L80.3 63.6L82.6 61.2L85.1 59.0L87.7 56.9L90.4 55.0L93.2 53.1Z",
    "M30.4 81.0L28.4 85.9L26.7 90.9L25.2 95.9L24.0 101.1L23.0 106.4L22.3 111.7L21.8 117.1L21.6 122.5L21.7 127.9L22.0 133.4L22.6 138.8L23.5 144.2L24.6 149.7L62.7 135.6L61.8 132.4L61.0 129.1L60.4 125.9L60.0 122.6L59.7 119.3L59.5 115.9L59.5 112.6L59.7 109.3L60.0 106.0L60.4 102.7L61.0 99.4L61.8 96.1L62.7 92.9Z",
    "M27.4 157.1L29.2 162.4L31.2 167.6L33.6 172.7L36.2 177.7L39.0 182.7L42.1 187.5L45.4 192.1L49.0 196.6L52.8 201.0L56.9 205.1L61.1 209.1L65.6 212.9L70.3 216.5L93.2 175.4L90.4 173.5L87.7 171.6L85.1 169.5L82.6 167.3L80.3 165.0L78.0 162.5L75.8 160.0L73.8 157.4L71.8 154.7L70.0 151.9L68.4 149.0L66.8 146.0L65.5 143.0Z",
    "M77.2 220.3L82.3 223.4L87.6 226.2L93.0 228.7L98.6 231.0L104.3 233.0L110.1 234.7L116.0 236.2L122.0 237.3L128.1 238.2L134.2 238.7L140.4 239.0L146.7 239.0L152.9 238.6L142.2 185.8L138.9 186.2L135.6 186.5L132.3 186.6L128.9 186.5L125.6 186.3L122.3 185.9L119.0 185.4L115.8 184.8L112.5 184.0L109.3 183.0L106.2 181.9L103.1 180.6L100.1 179.2Z",
    "M160.6 237.0L166.9 236.0L173.1 234.6L179.2 232.9L185.3 230.9L191.3 228.6L197.1 225.9L202.9 223.0L208.6 219.8L214.1 216.3L219.4 212.5L224.6 208.4L229.6 204.0L234.4 199.4L186.3 161.8L184.0 164.3L181.6 166.6L179.2 168.9L176.6 171.0L174.0 173.0L171.2 174.9L168.4 176.6L165.5 178.2L162.5 179.7L159.4 181.1L156.3 182.3L153.2 183.3L150.0 184.2Z"];
  const D = "M93.8 62.3H131.8A52 52 0 0 1 131.8 166.3H93.8Z";
  // fond, coquille, D
  const TEINTES = { adn: ["#3A0B22", "#FFFFFF", "#FFD23F"], virus: ["#1C1F1B", "#F1F1EC", "#B7CF5A"], patte: ["#061A20", "#E9F2F3", "#72D7DC"], lapin: ["#24161A", "#F6EEE9", "#F2A0B4"], ball: ["#17222E", "#EEF2F5", "#FF7A5C"] };
  const SYMBOLES = {
    adn: `<g class="helice"><g fill="none" stroke="var(--f)" stroke-linecap="round"><path stroke-width="7" d="M116.3 78.3C116.3 91.4 157.3 101.2 157.3 114.3"/><path stroke-width="5" d="M118.22 83.3H155.38M118.22 109.3H155.38"/><path stroke="var(--d)" stroke-linecap="butt" pathLength="1" stroke-width="14" stroke-dasharray="0 .37 .26 1" d="M157.3 78.3C157.3 91.4 116.3 101.2 116.3 114.3"/><path stroke-width="7" d="M157.3 78.3C157.3 91.4 116.3 101.2 116.3 114.3"/><path stroke-width="7" d="M116.3 114.3C116.3 127.4 157.3 137.2 157.3 150.3"/><path stroke-width="5" d="M118.22 119.3H155.38M118.22 145.3H155.38"/><path stroke="var(--d)" stroke-linecap="butt" pathLength="1" stroke-width="14" stroke-dasharray="0 .37 .26 1" d="M157.3 114.3C157.3 127.4 116.3 137.2 116.3 150.3"/><path stroke-width="7" d="M157.3 114.3C157.3 127.4 116.3 137.2 116.3 150.3"/><path stroke-width="7" d="M116.3 150.3C116.3 163.4 157.3 173.2 157.3 186.3"/><path stroke-width="5" d="M118.22 155.3H155.38M118.22 181.3H155.38"/><path stroke="var(--d)" stroke-linecap="butt" pathLength="1" stroke-width="14" stroke-dasharray="0 .37 .26 1" d="M157.3 150.3C157.3 163.4 116.3 173.2 116.3 186.3"/><path stroke-width="7" d="M157.3 150.3C157.3 163.4 116.3 173.2 116.3 186.3"/><path stroke-width="7" d="M116.3 186.3C116.3 199.4 157.3 209.2 157.3 222.3"/><path stroke-width="5" d="M118.22 191.3H155.38M118.22 217.3H155.38"/><path stroke="var(--d)" stroke-linecap="butt" pathLength="1" stroke-width="14" stroke-dasharray="0 .37 .26 1" d="M157.3 186.3C157.3 199.4 116.3 209.2 116.3 222.3"/><path stroke-width="7" d="M157.3 186.3C157.3 199.4 116.3 209.2 116.3 222.3"/></g></g>`,
    virus: `<g class="virus"><path stroke="var(--f)" stroke-width="5.4" d="M155.8 114.3L168.8 114.3M151.35 126.51L161.31 134.87M140.1 133.01L142.36 145.81M127.3 130.75L120.8 142.01M118.95 120.8L106.73 125.24M118.95 107.8L106.73 103.36M127.3 97.85L120.8 86.59M140.1 95.59L142.36 82.79M151.35 102.09L161.31 93.73"/><g fill="var(--f)"><circle cx="168.8" cy="114.3" r="5.6"/><circle cx="161.31" cy="134.87" r="5.6"/><circle cx="142.36" cy="145.81" r="5.6"/><circle cx="120.8" cy="142.01" r="5.6"/><circle cx="106.73" cy="125.24" r="5.6"/><circle cx="106.73" cy="103.36" r="5.6"/><circle cx="120.8" cy="86.59" r="5.6"/><circle cx="142.36" cy="82.79" r="5.6"/><circle cx="161.31" cy="93.73" r="5.6"/><circle cx="136.8" cy="114.3" r="21"/></g><g fill="var(--d)"><circle cx="129.8" cy="108.3" r="4.2"/><circle cx="143.8" cy="112.3" r="4.2"/><circle cx="134.8" cy="123.3" r="4.2"/></g></g>`,
    ball: `<g class="ball"><path class="bas" fill="var(--c)" d="M93.8 127.3H182.15A52 52 0 0 1 131.8 166.3H93.8Z"/><path class="haut" fill="var(--d)" d="M93.8 119.3V62.3H131.8A52 52 0 0 1 183.56 119.3Z"/><g fill="none" stroke="var(--f)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path class="br b1" pathLength="1" d="M136.3 114.3V101.8"/><path class="br b2 long" pathLength="1" d="M136.3 101.8L113.8 79.3"/><path class="br b2" pathLength="1" d="M136.3 101.8L147.55 90.55"/><path class="br b3" pathLength="1" d="M147.55 90.55L136.3 79.3"/><path class="br b3" pathLength="1" d="M147.55 90.55L158.8 79.3"/></g><g fill="var(--f)"><circle class="bt t3" cx="113.8" cy="79.3" r="5.4" style="transform-origin:113.8px 79.3px"/><circle class="bt t3" cx="136.3" cy="79.3" r="5.4" style="transform-origin:136.3px 79.3px"/><circle class="bt t3" cx="158.8" cy="79.3" r="5.4" style="transform-origin:158.8px 79.3px"/></g><g class="bouton"><circle cx="136.8" cy="123.3" r="17" fill="var(--f)"/><circle cx="136.8" cy="123.3" r="10" fill="var(--c)"/></g><circle class="lueur" cx="136.8" cy="123.3" r="13.5" fill="none" stroke="var(--c)" stroke-width="5"/></g>`,
    patte: `<g class="patte"><path fill="var(--f)" d="M102.8 114.3C102.8 105.3 110.8 103.3 116.8 101.3C126.8 96.3 138.8 85.3 154.8 80.3C150.8 92.3 143.8 101.3 135.8 106.3C146.8 102.3 159.8 106.3 172.8 114.3C159.8 122.3 146.8 126.3 135.8 122.3C143.8 127.3 150.8 136.3 154.8 148.3C138.8 143.3 126.8 132.3 116.8 127.3C110.8 125.3 102.8 123.3 102.8 114.3Z"/></g>`,
    lapin: `<g class="lapin" transform="translate(131.8 114.3)"><g class="corps"><g class="tete"><path fill="var(--f)" d="M-12.94 -44.73A8.2 22 -9 1 1 -6.06 -1.27A8.2 22 -9 1 1 -12.94 -44.73ZM15.94 -44.73A8.2 22 9 1 1 9.06 -1.27A8.2 22 9 1 1 15.94 -44.73Z"/><path fill="var(--d)" d="M-11.61 -36.35A3.28 14.52 -9 1 1 -7.07 -7.67A3.28 14.52 -9 1 1 -11.61 -36.35ZM14.61 -36.35A3.28 14.52 9 1 1 10.07 -7.67A3.28 14.52 9 1 1 14.61 -36.35Z"/><circle cx="1.5" cy="8" r="21.5" fill="var(--d)" stroke="var(--f)" stroke-width="4"/><path fill="var(--f)" stroke="var(--f)" stroke-width="2" stroke-linejoin="round" d="M-2.25 13H5.25L1.5 17.25Z"/><circle fill="var(--f)" cx="-6.8" cy="5" r="3.9"/><circle class="oeil" fill="var(--f)" cx="9.8" cy="5" r="3.9"/><path class="clin" fill="none" stroke="var(--f)" stroke-width="3.4" stroke-linecap="round" d="M5 6.6Q9.8 1.4 14.6 6.6"/></g></g><g class="loupe" fill="none" stroke="var(--f)"><path stroke-width="12" stroke-linecap="round" d="M17 24L27.5 32.5"/><circle cx="1.5" cy="8" r="21.5" stroke-width="7.5"/></g></g>`,
  };

  const style = document.createElement("style");
  style.textContent = `
    #ouverture{position:fixed;inset:0;z-index:99999;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:min(4vh,28px);background:var(--f);color:var(--c);cursor:pointer;transition:opacity ${FONDU}ms ease-in-out}
    #ouverture.partie{opacity:0;pointer-events:none}
    #ouverture svg{width:min(56vw,46vh,340px);height:auto}
    #ouverture b{padding:0 20px;font:${logo === "virus" ? 700 : 400} clamp(20px,min(5vw,7vh),40px)/1.15 var(--lettrage,var(--titre));text-align:center;text-wrap:balance}
    #ouverture *{transform-origin:131.8px 114.3px}
    #ouverture .loge{animation:o-pousse .55s calc(var(--i)*.09s) cubic-bezier(.22,1,.36,1) both}
    #ouverture .d{animation:o-eclot .5s .6s cubic-bezier(.22,1,.36,1) both}
    #ouverture .symbole{animation:o-eclot .45s 1.05s cubic-bezier(.22,1,.36,1) both}
    #ouverture b{transform-origin:center;animation:o-titre .5s .9s ease-out both}
    #ouverture .helice{animation:o-helice 5s linear infinite}
    #ouverture .virus{transform-origin:136.8px 114.3px;animation:o-tourne 16s linear infinite}
    #ouverture .symbole.pas{animation:none}
    #ouverture .patte{transform-origin:132.6px 114.3px;animation:o-pose .62s 1.05s both}
    /* Le lapin sort du bas du D, la loupe se pose sur sa tête, puis il fait un clin d'œil */
    #ouverture .corps{animation:o-sort .6s .7s both}
    #ouverture .loupe{transform-origin:1.5px 8px;animation:o-loupe .65s 1.25s both}
    #ouverture .tete{transform-origin:1.5px 8px;animation:o-penche .6s 1.95s ease-in-out both}
    #ouverture .oeil{transform-origin:9.8px 5px;animation:o-oeil .5s 2s both}
    #ouverture .clin{opacity:0;animation:o-clin .5s 2s both}
    /* Le D est une ball : ses deux moitiés se ferment, le bouton s'allume, puis l'arbre pousse */
    #ouverture .d.pas{animation:none}
    #ouverture .haut{--y:-11px;animation:o-ferme .62s .5s both}
    #ouverture .bas{--y:11px;animation:o-ferme .62s .5s both}
    #ouverture :is(.bouton,.lueur){transform-origin:136.8px 123.3px}
    #ouverture .bouton{animation:o-bouton .4s .98s cubic-bezier(.22,1,.36,1) both}
    #ouverture .lueur{opacity:0;animation:o-lueur .6s 1.2s ease-out both}
    #ouverture .br{stroke-dasharray:1 2;animation:o-branche .26s both}
    #ouverture .b1{animation-delay:1.38s;animation-duration:.16s}#ouverture .b2{animation-delay:1.52s;animation-timing-function:linear}#ouverture .long{animation-duration:.52s}#ouverture .b3{animation-delay:1.78s;animation-timing-function:ease-out}
    #ouverture .bt{animation:o-bout .32s both}#ouverture .t3{animation-delay:1.98s}
    #ouverture.attend .loge{animation:o-charge 1.6s calc((var(--i) - 7)*.2s) linear infinite}
    #ouverture.sort .loge{animation:o-enroule .42s calc((6 - var(--i))*.05s) cubic-bezier(.55,0,.8,.4) both}
    #ouverture.sort b{animation:o-efface .3s ease-in both}
    #ouverture.sort .d,#ouverture.sort .d.pas{animation:o-avance .9s .37s both}
    #ouverture.calme,#ouverture.calme *{animation:none;transition:none}
    @keyframes o-pousse{from{opacity:0;transform:rotate(26deg) scale(.72)}}
    @keyframes o-eclot{from{opacity:0;transform:scale(.6)}}
    @keyframes o-titre{from{opacity:0;transform:translateY(8px)}}
    @keyframes o-helice{from{transform:translateY(-72px)}to{transform:none}}
    @keyframes o-tourne{to{transform:rotate(360deg)}}
    @keyframes o-pose{0%{opacity:0;transform:scale(1.3);animation-timing-function:cubic-bezier(.5,0,.9,.5)}65%{opacity:1;transform:scale(.95)}100%{opacity:1;transform:none}}
    @keyframes o-sort{0%{transform:translateY(100px);animation-timing-function:cubic-bezier(.4,.3,.4,1)}70%{transform:translateY(-5px);animation-timing-function:ease-in-out}100%{transform:none}}
    @keyframes o-loupe{0%{transform:translate(66px,60px) rotate(30deg);animation-timing-function:cubic-bezier(.4,.2,.4,1)}65%{transform:scale(1.12);animation-timing-function:ease-in}85%{transform:scale(.96)}100%{transform:none}}
    @keyframes o-penche{0%,100%{transform:none}30%,70%{transform:rotate(7deg)}}
    @keyframes o-oeil{0%,100%{transform:none;opacity:1}20%,80%{transform:scaleY(.25);opacity:1}21%,79%{transform:scaleY(.25);opacity:0}}
    @keyframes o-clin{0%,20%,80%,100%{opacity:0}21%,79%{opacity:1}}
    @keyframes o-ferme{0%{opacity:0;transform:translateY(calc(var(--y)*1.5))}35%{opacity:1;transform:translateY(var(--y));animation-timing-function:cubic-bezier(.6,0,.9,.4)}78%{transform:translateY(calc(var(--y)*-.14));animation-timing-function:ease-out}100%{opacity:1;transform:none}}
    @keyframes o-bouton{from{opacity:0;transform:scale(.3)}}
    @keyframes o-lueur{0%{opacity:0;transform:scale(.75)}18%{opacity:.9}100%{opacity:0;transform:scale(2.3)}}
    @keyframes o-branche{0%{stroke-dashoffset:1;opacity:0}1%{opacity:1}100%{stroke-dashoffset:0;opacity:1}}
    @keyframes o-bout{0%{transform:scale(0)}65%{transform:scale(1.25)}100%{transform:none}}
    @keyframes o-enroule{from{opacity:var(--o,1)}to{opacity:0;transform:rotate(-70deg) scale(.4)}}
    @keyframes o-efface{to{opacity:0;transform:translateY(8px)}}
    @keyframes o-avance{0%{transform:none;animation-timing-function:ease-in-out}39%{transform:scale(.88);animation-timing-function:cubic-bezier(.4,0,.7,1)}100%{transform:scale(1.9)}}
    @keyframes o-charge{0%,100%{opacity:.22}14%{opacity:1}55%{opacity:.5}}`;

  const ecran = document.createElement("div"), [f, c, d] = TEINTES[logo];
  ecran.id = "ouverture"; ecran.ariaHidden = "true"; ecran.className = calme ? "calme" : "";
  ecran.style.cssText = `--f:${f};--c:${c};--d:${d}`;
  ecran.innerHTML = `<svg viewBox="0 0 256 256">${COQUILLE.map((p, i) => `<path class="loge" style="--i:${i}" fill="var(--c)" d="${p}"/>`).join("")}<clipPath id="o-fenetre"><path d="${logo === "lapin" ? D : "M80 78.3H190V150.3H80Z"}"/></clipPath><g class="d${logo === "ball" ? " pas" : ""}">${logo === "ball" ? "" : `<path fill="var(--d)" d="${D}"/>`}<g class="symbole${["patte", "lapin", "ball"].includes(logo) ? " pas" : ""}"${["adn", "lapin"].includes(logo) ? ' clip-path="url(#o-fenetre)"' : ""}>${SYMBOLES[logo]}</g></g></svg><b></b>`;
  ecran.lastChild.textContent = titre;
  document.body.prepend(style, ecran);

  const touche = (e) => { if (e.altKey || e.ctrlKey || e.metaKey || ["Shift", "Tab", "F5", "F11", "F12"].includes(e.key)) return; e.preventDefault(); e.stopPropagation(); partir(); };
  function partir() { // le fondu vers l'accueil
    if (ecran.classList.contains("partie")) return;
    ecran.classList.add("partie"); removeEventListener("keydown", touche, true);
    setTimeout(() => { ecran.remove(); style.remove(); }, calme ? 0 : FONDU);
  }
  function sortir() { // la coquille s'enroule, puis le fondu
    if (calme || ecran.classList.contains("partie")) return partir();
    ecran.querySelectorAll(".loge").forEach((l) => l.style.setProperty("--o", getComputedStyle(l).opacity)); // pas de saut si les loges clignotaient
    ecran.classList.remove("attend"); ecran.classList.add("sort");
    setTimeout(partir, SORTIE);
  }
  addEventListener("keydown", touche, true);
  ecran.onclick = (e) => { e.stopPropagation(); partir(); };
  setTimeout(() => {
    if (document.readyState === "complete") return sortir();
    ecran.classList.add("attend"); // la page n'est pas prête : les loges s'allument l'une après l'autre
    let parti = false; const fin = () => { if (!parti) { parti = true; sortir(); } };
    addEventListener("load", fin, { once: true }); setTimeout(fin, ATTENTE - DUREE);
  }, DUREE);
})();
