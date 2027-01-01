/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/mini-jeux/ */
/* LA CARTE : échelle, décor, points et habillage des jeux. Dessins : dessins.js. Places : reglages.js. État des jeux : page.js.
   Essais : node outils/mini-jeux/essai-carte.mjs */
/* sous 960 px, les étiquettes de la grande carte seraient coupées : on prend celle du téléphone */
const choisirCarte = (largeur) => largeur >= 960 ? "ordinateur" : "telephone";
/* côté d'un pixel de la carte ; toujours un nombre entier de pixels de l'écran, pour que le dessin reste net */
function echelle(largeur, hauteur, dpr, carte) {
  const net = (e) => Math.floor(e * dpr + 1e-6) / dpr;
  return carte === "ordinateur" ? Math.max(2, Math.min(net(largeur / 426), Math.ceil(hauteur / 240))) : Math.min(4, net(largeur / 130));
}

/* le chemin du départ jusqu'au point d'un jeu, virage par virage */
function trajet(carte, id) {
  const jeu = JEUX.find((j) => j.id === id), { de, par, point } = jeu[carte];
  return [...(de === "depart" ? [DEPART[carte]] : trajet(carte, de)), ...par, point];
}

const CARTE = (() => {
  const ecran = document.querySelector(".ecran"), toile = ecran.querySelector("canvas"), x = toile.getContext("2d"), tete = document.querySelector("header"), pied = document.querySelector("footer"), titre = document.querySelector("h1 i");
  const SOUS_TETE = { ordinateur: 24, telephone: 42 }; // haut de la carte, caché sous l'en-tête du site
  const decors = {}, fond = document.createElement("canvas");
  const IMAGES = 8, DUREE = 800; // images par seconde du décor ; marche en millisecondes, quelle que soit la distance
  const reduites = matchMedia("(prefers-reduced-motion: reduce)"), scene = document.createElement("canvas"), s = scene.getContext("2d");
  let carte, E, e, ox, haut, pion, pas = 0, sens = 1, marche = null, dernier = 0;
  const feuille = (l, h) => { const t = document.createElement("canvas"); t.width = l; t.height = h; return t; };
  const decor = () => decors[carte] ||= (() => { const t = feuille(...DESSINS.TAILLES[carte]); DESSINS.fond(t.getContext("2d"), carte); return t; })(); // dessiné une seule fois

  /* le décor et les points, prêts à être posés sur la mer */
  function composer() {
    [fond.width, fond.height] = DESSINS.TAILLES[carte]; const q = fond.getContext("2d"); q.drawImage(decor(), 0, 0);
    for (const jeu of JEUX) DESSINS.point(q, jeu.point, ...jeu[carte].point, etat(jeu) !== "ferme");
  }
  /* la scène : mer, décor et ce qui bouge ; refaite huit fois par seconde */
  function peindre() {
    const t = reduites.matches ? 0 : performance.now() / 1000;
    DESSINS.mer(s, ox, t); s.drawImage(fond, ox, 0); s.save(); s.translate(ox, 0); DESSINS.vie(s, carte, t); s.restore(); montrer();
  }
  /* la scène déjà peinte, avec le pion par-dessus : assez léger pour suivre sa marche */
  function montrer() { x.drawImage(scene, 0, 0); x.save(); x.translate(ox, 0); DESSINS.pion(x, ...pion, pas, sens); x.restore(); }
  function image(maintenant) {
    requestAnimationFrame(image); // le navigateur s'arrête de lui-même quand l'onglet est caché
    if (!document.hidden) {
      if (!reduites.matches && maintenant - dernier >= 1000 / IMAGES - 4) { dernier = maintenant; peindre(); }
      if (marche) avancer(maintenant);
    }
  }

  /* ---------- le petit scientifique marche jusqu'au jeu, puis le jeu s'ouvre ---------- */
  function avancer(maintenant) {
    const { route, longueurs, total, debut } = marche, ms = Math.min(DUREE, Math.max(0, maintenant - debut)); let d = ms / DUREE * total; // l'heure de l'image peut précéder le clic
    let i = 0; while (i < longueurs.length - 1 && d > longueurs[i]) d -= longueurs[i++];
    const [a, b] = route[i], [u, v] = route[i + 1], k = longueurs[i] ? Math.min(1, d / longueurs[i]) : 1;
    pion = [Math.round(a + (u - a) * k), Math.round(b + (v - b) * k)]; if (u !== a) sens = Math.sign(u - a); pas = ms === DUREE ? 0 : Math.floor(ms / 70) % 4; montrer();
  }
  function chemin(id) { const route = trajet(carte, id), longueurs = route.slice(1).map(([a, b], i) => Math.hypot(a - route[i][0], b - route[i][1])); return { route, longueurs, total: longueurs.reduce((a, b) => a + b, 0) }; }
  function marcher(id, lien) {
    marche = { id, ...chemin(id), debut: performance.now(), fin: setTimeout(() => location.href = lien, DUREE) }; // le jeu s'ouvre même si l'animation s'arrête
  }
  function arreter() { clearTimeout(marche?.fin); marche = null; }
  function revenir() { arreter(); pas = 0; sens = 1; pion = [...DEPART[carte]]; }
  /* un deuxième clic lance le jeu sans attendre ; Cmd, Ctrl ou Maj + clic : comme un lien ordinaire */
  liste.addEventListener("click", (ev) => {
    const a = ev.target.closest("a"); if (!a || ev.button || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
    if (marche || reduites.matches) return arreter();
    ev.preventDefault(); marcher(a.closest(".jeu").dataset.jeu, a.href);
  });
  /* un clic ailleurs (menu, cadenas) pendant la marche : le jeu ne s'ouvre plus */
  document.addEventListener("click", (ev) => { if (marche && !ev.target.closest(".jeu a") && ev.target.closest("a,button")) { revenir(); peindre(); } }, true);
  /* le nom et l'état en lettres pixel ; le vrai texte est à côté, pour les lecteurs d'écran */
  function habiller() {
    for (const jeu of JEUX) {
      const li = caseDe(jeu.id), etatJeu = etat(jeu), r = etatJeu === "ouvert" && record(jeu.score), [vx, vy] = jeu[carte].vignette, [W] = DESSINS.TAILLES[carte], cote = vx < W * .4 ? -1 : vx > W * .6 ? 1 : 0;
      const ecart = cote * (carte === "telephone" ? Math.min(ox, 10) : E < 3 ? cote < 0 ? 7 : 12 : 0); // place libre sur les côtés : les vignettes s'écartent un peu du chemin
      li.style.left = (vx + ox + ecart) * E + "px"; li.style.top = haut + vy * E + "px"; li.dataset.cote = ["gauche", "milieu", "droite"][cote + 1]; li.classList.toggle("couche", carte === "ordinateur" && !cote);
      const p = document.createElement("span"); p.className = "panneau"; p.ariaHidden = "true";
      const mots = r ? [...ETATS_PIXELS.record.map((t) => t.replace("%n", r.score)), ...(r.mode ? [ETATS_PIXELS[r.mode]] : [])] : ETATS_PIXELS[etatJeu];
      p.append(...(jeu[carte].lettres || jeu.lettres).map((t) => DESSINS.ecrire(t, "#101018", e)), ...mots.map((t) => DESSINS.ecrire(t, etatJeu === "ferme" ? "#5b5f6e" : "#c81e24", e)));
      li.querySelector(".panneau")?.remove(); li.firstElementChild.append(p);
    }
    /* petite échelle sur ordinateur : la première vignette est tout en haut à gauche, le titre passe au-dessus de l'île */
    const serre = carte === "ordinateur" && E < 3, dpr = devicePixelRatio || 1, lettre = serre ? e : Math.round(e * 1.5 * dpr) / dpr;
    titre.replaceChildren(DESSINS.ecrire("MINI-JEUX", "#ffd23c", lettre, "#101018"));
    Object.assign(titre.parentElement.style, { left: serre ? (ox + 84) * E + "px" : "18px", top: tete.offsetHeight + (serre ? 8 : 3 + 3 * lettre) + "px" }); ecran.classList.toggle("serre", serre);
  }
  function ajuster() {
    const l = document.documentElement.clientWidth, dpr = devicePixelRatio || 1; carte = choisirCarte(l); E = echelle(l, innerHeight, dpr, carte); e = Math.max(Math.ceil(1.5 * dpr), Math.round(E * 2 / 3 * dpr)) / dpr;
    const [W, H] = DESSINS.TAILLES[carte]; haut = Math.round((tete.offsetHeight - SOUS_TETE[carte] * E) * dpr) / dpr;
    toile.width = Math.max(W, Math.ceil(l / E)); toile.height = Math.max(carte === "ordinateur" && E < 3 ? H + 8 : H, Math.ceil((innerHeight - haut - pied.offsetHeight) / E)); ox = (toile.width - W) >> 1;
    toile.style.cssText = `width:${toile.width * E}px;height:${toile.height * E}px;top:${haut}px`; ecran.style.height = haut + toile.height * E + "px"; ecran.style.setProperty("--E", E); ecran.dataset.carte = carte;
    [scene.width, scene.height] = [toile.width, toile.height]; if (marche) { Object.assign(marche, chemin(marche.id)); pion = [...DEPART[carte]]; } else revenir(); composer(); // l'écran change pendant la marche : elle continue
     habiller(); peindre();
  }
  ajuster(); requestAnimationFrame(image); reduites.addEventListener("change", peindre); addEventListener("resize", ajuster); document.fonts?.ready.then(ajuster); // la police change la hauteur de l'en-tête
  document.addEventListener("jeux-affiches", () => { composer(); habiller(); peindre(); });
  addEventListener("pageshow", (ev) => { if (ev.persisted) { revenir(); peindre(); } }); // retour depuis un jeu : il repart du début
  /* code juste : le cadenas saute et la couleur revient */
  document.addEventListener("mini-jeu-ouvert", (ev) => {
    if (reduites.matches) return;
    const cadre = caseDe(ev.detail).querySelector(".cadre"); cadre.classList.add("gagne"); cadre.insertAdjacentHTML("beforeend", CADENAS);
    cadre.lastElementChild.onanimationend = (f) => { f.target.remove(); cadre.classList.remove("gagne"); };
  });
  return { etat: () => ({ carte, E, ox, haut, pion }) };
})();
