/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/mini-jeux/ */
/* LA CARTE : échelle, décor, points, et le petit scientifique qui marche. Dessins : dessins.js. Places : reglages.js. État des jeux : page.js.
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
/* de n'importe où sur les chemins jusqu'au point d'un jeu, sans détour */
function route(carte, ici, id) {
  /* le chemin du départ jusqu'ici, s'il passe par ici ; i : numéro du dernier virage avant */
  const passe = (t) => { for (let i = t.length - 2; i >= 0; i--) { const [[a, b], [u, v]] = [t[i], t[i + 1]], l = Math.hypot(u - a, v - b) || 1, k = Math.max(0, Math.min(1, ((ici[0] - a) * (u - a) + (ici[1] - b) * (v - b)) / l / l)); if (Math.hypot(a + (u - a) * k - ici[0], b + (v - b) * k - ici[1]) < 1) return i; } return -1; };
  const but = trajet(carte, id), direct = passe(but), net = (r) => r.filter((p, i) => !i || p.join() !== r[i - 1].join());
  if (direct >= 0) return net([ici, ...but.slice(direct + 1)]);
  const autre = JEUX.map((j) => trajet(carte, j.id)).find((t) => passe(t) >= 0) || [DEPART[carte]], venu = autre.slice(0, passe(autre) + 1);
  let n = 0; while (n < venu.length && n < but.length && venu[n].join() === but[n].join()) n++; // virages communs : on revient jusqu'au dernier
  return net([ici, ...venu.slice(Math.max(0, n - 1)).reverse(), ...but.slice(n)]);
}

const CARTE = (() => {
  const ecran = document.querySelector(".ecran"), toile = ecran.querySelector("canvas"), x = toile.getContext("2d"), tete = document.querySelector("header"), pied = document.querySelector("footer"), titre = document.querySelector("h1 i");
  const SOUS_TETE = { ordinateur: 24, telephone: 42 }; // haut de la carte, caché sous l'en-tête du site
  const decors = {}, fond = document.createElement("canvas");
  const IMAGES = 8, DUREE = 800; // images par seconde du décor ; marche en millisecondes, quelle que soit la distance
  const reduites = matchMedia("(prefers-reduced-motion: reduce)"), scene = document.createElement("canvas"), s = scene.getContext("2d");
  let carte, E, ox, haut, pion, ou = null, actif = null, pas = 0, sens = 1, marche = null, dernier = 0; // ou : jeu où se tient le personnage ; actif : point éclairé
  const feuille = (l, h) => { const t = document.createElement("canvas"); t.width = l; t.height = h; return t; };
  const decor = () => decors[carte] ||= (() => { const t = feuille(...DESSINS.TAILLES[carte]); DESSINS.fond(t.getContext("2d"), carte); return t; })(); // dessiné une seule fois

  /* le décor et les points, prêts à être posés sur la mer */
  function composer() {
    [fond.width, fond.height] = DESSINS.TAILLES[carte]; const q = fond.getContext("2d"); q.drawImage(decor(), 0, 0);
    for (const jeu of JEUX) DESSINS.point(q, jeu.point, ...jeu[carte].point, etat(jeu) !== "ferme", jeu.id === actif);
  }
  /* la scène : mer, décor et ce qui bouge ; refaite huit fois par seconde */
  function peindre() {
    const t = reduites.matches ? 0 : performance.now() / 1000;
    DESSINS.mer(s, ox, t); s.drawImage(fond, ox, 0); s.save(); s.translate(ox, 0); DESSINS.vie(s, carte, t, ox); s.restore(); montrer();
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

  /* ---------- le petit scientifique marche jusqu'au point, puis la fenêtre du jeu s'ouvre ---------- */
  function avancer(maintenant) {
    const { virages, longueurs, total, debut } = marche, ms = Math.min(DUREE, Math.max(0, maintenant - debut)); let d = ms / DUREE * total; // l'heure de l'image peut précéder le clic
    let i = 0; while (i < longueurs.length - 1 && d > longueurs[i]) d -= longueurs[i++];
    const [a, b] = virages[i], [u, v] = virages[i + 1] || virages[i], k = longueurs[i] ? Math.min(1, d / longueurs[i]) : 1;
    pion = [Math.round(a + (u - a) * k), Math.round(b + (v - b) * k)]; if (u !== a) sens = Math.sign(u - a); pas = ms === DUREE ? 0 : Math.floor(ms / 70) % 4; montrer();
  }
  const place = (id) => id ? JEUX.find((j) => j.id === id)[carte].point : DEPART[carte];
  function chemin(id) { const virages = route(carte, pion, id), longueurs = virages.slice(1).map(([a, b], i) => Math.hypot(a - virages[i][0], b - virages[i][1])); return { virages, longueurs, total: longueurs.reduce((a, b) => a + b, 0) }; }
  function marcher(id) { clearTimeout(marche?.fin); marche = { id, ...chemin(id), debut: performance.now(), fin: setTimeout(() => arriver(id), DUREE) }; } // la fenêtre s'ouvre même si l'animation s'arrête
  function arriver(id) { clearTimeout(marche?.fin); marche = null; ou = id; pion = [...place(id)]; pas = 0; demander(JEUX.find((j) => j.id === id)); montrer(); }
  function revenir() { clearTimeout(marche?.fin); marche = ou = null; pas = 0; sens = 1; pion = [...place(ou)]; }
  /* un deuxième clic sur le même point passe la marche ; un clic sur un autre point change de route */
  liste.addEventListener("click", (ev) => {
    const id = ev.target.closest(".jeu")?.dataset.jeu; if (!id) return;
    if (reduites.matches || (marche ? marche.id : ou) === id) arriver(id); else marcher(id);
  });
  /* le point sous la souris, ou choisi au clavier, s'éclaire */
  function eclairer() { const id = liste.querySelector(".jeu:hover, .jeu:has(:focus-visible)")?.dataset.jeu || null; if (id !== actif) { actif = id; composer(); peindre(); } }
  for (const ev of ["pointerover", "pointerout", "focusin", "focusout"]) liste.addEventListener(ev, () => requestAnimationFrame(eclairer));
  /* chaque bouton sur son point ; le titre */
  function habiller() {
    for (const jeu of JEUX) { const [a, b] = jeu[carte].point; Object.assign(caseDe(jeu.id).style, { left: (a + ox + .5) * E + "px", top: haut + (b + .5) * E + "px" }); }
    const dpr = devicePixelRatio || 1, lettre = Math.round(Math.max(Math.ceil(1.5 * dpr), Math.round(E * 2 / 3 * dpr)) * 1.5) / dpr;
    titre.replaceChildren(DESSINS.ecrire("MINI-JEUX", "#ffd23c", lettre, "#101018")); titre.parentElement.style.cssText = `left:18px;top:${tete.offsetHeight + 3 + 3 * lettre}px`;
  }
  function ajuster() {
    const l = document.documentElement.clientWidth, dpr = devicePixelRatio || 1, avant = carte; carte = choisirCarte(l); E = echelle(l, innerHeight, dpr, carte);
    const [W, H] = DESSINS.TAILLES[carte]; haut = Math.round((tete.offsetHeight - SOUS_TETE[carte] * E) * dpr) / dpr;
    toile.width = Math.max(W, Math.ceil(l / E)); toile.height = Math.max(H, Math.ceil((innerHeight - haut - pied.offsetHeight) / E)); ox = (toile.width - W) >> 1;
    toile.style.cssText = `width:${toile.width * E}px;height:${toile.height * E}px;top:${haut}px`; ecran.style.height = haut + toile.height * E + "px"; ecran.style.setProperty("--E", E); ecran.dataset.carte = carte;
    [scene.width, scene.height] = [toile.width, toile.height];
    if (carte !== avant) { pion = [...place(ou)]; if (marche) Object.assign(marche, chemin(marche.id)); } // l'autre carte : il y garde sa place, et sa marche continue
    composer(); habiller(); peindre();
  }
  ajuster(); requestAnimationFrame(image); reduites.addEventListener("change", peindre); addEventListener("resize", ajuster); document.fonts?.ready.then(ajuster); // la police change la hauteur de l'en-tête
  document.addEventListener("jeux-affiches", () => { composer(); habiller(); peindre(); });
  addEventListener("pageshow", (ev) => { if (ev.persisted) { actif = null; revenir(); composer(); peindre(); } }); // retour depuis un jeu : il repart du début
  return { etat: () => ({ carte, E, ox, haut, pion, actif }) };
})();
