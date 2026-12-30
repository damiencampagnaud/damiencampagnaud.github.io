/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
/* Ouverture de l'accueil : à chaque nouvelle visite, le logo se construit au centre de l'écran, avec la phrase de l'accueil au-dessus et le nom de Damien dessous,
   puis la coquille s'enroule vers le D et l'accueil apparaît en fondu. Mêmes gestes que ouverture.js dans les activités, en plus court (2,3 s), D blanc sans symbole.
   Une fois par onglet (clé « accueil-vu ») : elle ne revient ni en rechargeant, ni en repassant par l'accueil pendant la visite. Un clic, une touche ou la molette passe tout de suite au fondu.
   Pour la revoir : un nouvel onglet. */
(() => {
  if (location.hash || document.hidden) return;
  try { if (sessionStorage.getItem("accueil-vu")) return; sessionStorage.setItem("accueil-vu", "1"); } catch { return; } // sans mémoire, elle reviendrait à chaque page
  const calme = matchMedia("(prefers-reduced-motion:reduce)").matches;
  const DUREE = calme ? 1200 : 1400, SORTIE = 480, FONDU = 400; // en millisecondes

  const COQUILLE = ["M200.5 55.6L197.9 52.1L195.1 48.7L192.2 45.4L189.0 42.3L185.8 39.3L182.3 36.5L178.7 33.8L175.0 31.3L171.2 29.0L167.2 26.8L163.1 24.9L158.9 23.1L154.6 21.5L150.0 44.3L153.2 45.2L156.3 46.3L159.4 47.5L162.5 48.8L165.5 50.3L168.4 51.9L171.2 53.6L174.0 55.5L176.6 57.5L179.2 59.7L181.6 61.9L184.0 64.2L186.3 66.7Z",
    "M146.8 19.9L142.3 18.9L137.7 18.1L133.1 17.5L128.4 17.1L123.7 17.0L118.9 17.1L114.2 17.4L109.4 18.0L104.7 18.7L100.0 19.8L95.3 21.0L90.7 22.5L86.1 24.2L100.1 49.3L103.1 47.9L106.2 46.6L109.3 45.5L112.5 44.6L115.8 43.8L119.0 43.1L122.3 42.6L125.6 42.2L128.9 42.0L132.3 42.0L135.6 42.1L138.9 42.3L142.2 42.7Z",
    "M79.2 28.0L74.8 30.3L70.6 32.9L66.4 35.6L62.4 38.6L58.4 41.7L54.7 45.1L51.1 48.6L47.6 52.3L44.3 56.3L41.2 60.4L38.3 64.6L35.6 69.0L33.1 73.6L65.5 85.5L66.8 82.5L68.4 79.5L70.0 76.7L71.8 73.9L73.8 71.1L75.8 68.5L78.0 66.0L80.3 63.6L82.6 61.2L85.1 59.0L87.7 56.9L90.4 55.0L93.2 53.1Z",
    "M30.4 81.0L28.4 85.9L26.7 90.9L25.2 95.9L24.0 101.1L23.0 106.4L22.3 111.7L21.8 117.1L21.6 122.5L21.7 127.9L22.0 133.4L22.6 138.8L23.5 144.2L24.6 149.7L62.7 135.6L61.8 132.4L61.0 129.1L60.4 125.9L60.0 122.6L59.7 119.3L59.5 115.9L59.5 112.6L59.7 109.3L60.0 106.0L60.4 102.7L61.0 99.4L61.8 96.1L62.7 92.9Z",
    "M27.4 157.1L29.2 162.4L31.2 167.6L33.6 172.7L36.2 177.7L39.0 182.7L42.1 187.5L45.4 192.1L49.0 196.6L52.8 201.0L56.9 205.1L61.1 209.1L65.6 212.9L70.3 216.5L93.2 175.4L90.4 173.5L87.7 171.6L85.1 169.5L82.6 167.3L80.3 165.0L78.0 162.5L75.8 160.0L73.8 157.4L71.8 154.7L70.0 151.9L68.4 149.0L66.8 146.0L65.5 143.0Z",
    "M77.2 220.3L82.3 223.4L87.6 226.2L93.0 228.7L98.6 231.0L104.3 233.0L110.1 234.7L116.0 236.2L122.0 237.3L128.1 238.2L134.2 238.7L140.4 239.0L146.7 239.0L152.9 238.6L142.2 185.8L138.9 186.2L135.6 186.5L132.3 186.6L128.9 186.5L125.6 186.3L122.3 185.9L119.0 185.4L115.8 184.8L112.5 184.0L109.3 183.0L106.2 181.9L103.1 180.6L100.1 179.2Z",
    "M160.6 237.0L166.9 236.0L173.1 234.6L179.2 232.9L185.3 230.9L191.3 228.6L197.1 225.9L202.9 223.0L208.6 219.8L214.1 216.3L219.4 212.5L224.6 208.4L229.6 204.0L234.4 199.4L186.3 161.8L184.0 164.3L181.6 166.6L179.2 168.9L176.6 171.0L174.0 173.0L171.2 174.9L168.4 176.6L165.5 178.2L162.5 179.7L159.4 181.1L156.3 182.3L153.2 183.3L150.0 184.2Z"];

  const style = document.createElement("style");
  style.textContent = `
    #ouverture{position:fixed;inset:0;z-index:99999;display:grid;place-items:center;background:var(--fond);color:var(--encre);cursor:pointer;transition:opacity ${FONDU}ms ease-in-out}
    #ouverture.partie{opacity:0;pointer-events:none}
    #ouverture div{position:relative;width:min(56vw,46vh,340px)}
    #ouverture svg{display:block;width:100%;height:auto;fill:currentColor}
    #ouverture :is(strong,b){position:absolute;left:50%;translate:-50%;line-height:1.15;white-space:nowrap;animation:o-titre .4s .5s ease-out both}
    #ouverture strong{bottom:100%;padding-bottom:min(4vh,32px);font-size:clamp(28px,min(8vw,9vh),60px);font-weight:700;letter-spacing:-.02em;--y:-8px;animation-delay:.15s}   /* la phrase de l'accueil (le h1 de index.html) : changer les deux ensemble */
    #ouverture b{top:100%;padding-top:min(4vh,28px);font-size:clamp(18px,min(5vw,6vh),28px);font-weight:600}
    #ouverture path{transform-origin:131.8px 114.3px}
    #ouverture .loge{animation:o-pousse .45s calc(var(--i)*.06s) cubic-bezier(.22,1,.36,1) both}
    #ouverture .d{animation:o-eclot .4s .35s cubic-bezier(.22,1,.36,1) both}
    #ouverture.sort .loge{animation:o-enroule .3s calc((6 - var(--i))*.03s) cubic-bezier(.55,0,.8,.4) both}
    #ouverture.sort :is(strong,b){animation:o-efface .2s ease-in both}
    #ouverture.sort .d{animation:o-avance .63s .25s both}
    #ouverture.calme,#ouverture.calme *{animation:none;transition:none}
    html:has(#ouverture:not(.partie)) .ligne{animation-play-state:paused} /* la ligne ADN attend le fondu pour se tracer */
    @keyframes o-pousse{from{opacity:0;transform:rotate(26deg) scale(.72)}}
    @keyframes o-eclot{from{opacity:0;transform:scale(.6)}}
    @keyframes o-titre{from{opacity:0;transform:translateY(var(--y,8px))}}
    @keyframes o-enroule{to{opacity:0;transform:rotate(-70deg) scale(.4)}}
    @keyframes o-efface{to{opacity:0;transform:translateY(var(--y,8px))}}
    @keyframes o-avance{0%{transform:none;animation-timing-function:ease-in-out}39%{transform:scale(.88);animation-timing-function:cubic-bezier(.4,0,.7,1)}100%{transform:scale(1.9)}}`;

  const ecran = document.createElement("div");
  ecran.id = "ouverture"; ecran.ariaHidden = "true"; ecran.className = calme ? "calme" : "";
  ecran.innerHTML = `<div><strong>SVT, le savais-tu ?</strong><svg viewBox="0 0 256 256">${COQUILLE.map((p, i) => `<path class="loge" style="--i:${i}" d="${p}"/>`).join("")}<path class="d" d="M93.8 62.3H131.8A52 52 0 0 1 131.8 166.3H93.8Z"/></svg><b>Damien Campagnaud</b></div>`;
  document.body.prepend(style, ecran);

  const touche = (e) => { if (e.altKey || e.ctrlKey || e.metaKey || ["Shift", "F5", "F11", "F12"].includes(e.key)) return; if (e.key !== "Tab") e.preventDefault(); partir(); };
  function partir() { // le fondu vers l'accueil
    if (ecran.classList.contains("partie")) return;
    ecran.classList.add("partie"); removeEventListener("keydown", touche, true);
    setTimeout(() => { ecran.remove(); style.remove(); }, calme ? 0 : FONDU);
  }
  addEventListener("keydown", touche, true);
  ecran.onclick = ecran.onwheel = partir;
  setTimeout(() => { // la coquille s'enroule, puis le fondu
    if (calme || ecran.classList.contains("partie")) return partir();
    ecran.classList.add("sort"); setTimeout(partir, SORTIE);
  }, DUREE);
})();
