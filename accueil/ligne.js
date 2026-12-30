/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/ */
// La ligne sous le titre des quatre pages, vivante : l'ADN tourne sur lui-même et des séismes partent de la jonction puis traversent l'écran.
// Mêmes formes que l'image fixe (images/ligne-adn-seisme.svg), qui reste affichée sans JavaScript ou avec « réduire les animations ».
(() => {
  const ligne = document.querySelector(".ligne"), toile = document.createElement("canvas"), c = toile.getContext("2d");
  const calme = matchMedia("(prefers-reduced-motion:reduce)"), T = 2 * Math.PI;
  const TOUR = 9;                                  // secondes pour un tour d'hélice
  const AMP = 30, PAS = 132, FIN = 96, DEC = .4 * T;   // hélice : hauteur, longueur d'un tour, zone où les brins se rejoignent, décalage des brins
  let demi, echelle, visible = true, image = 0;    // demi : largeur de chaque côté de la jonction, qui est le point (0, 0)

  // ADN : la rotation change la phase des brins ; les barreaux restent à leur place et suivent les brins
  function adn(t) {
    const y = (x, d) => AMP * (1 - Math.cos(Math.PI * Math.min(1, -x / FIN))) / 2 * Math.cos(T * (x / PAS - t / TOUR) + d);
    c.lineWidth = 2.5;
    c.beginPath();
    for (const [d, autre] of [[0, DEC], [DEC, 0]]) {
      let leve = true;
      for (let x = -demi; x <= -8; x += 2) {
        // Le brin qui monte passe derrière : il s'interrompt au croisement (hélice à pas droit)
        const derriere = x < -FIN * .45 && y(x + 1, d) < y(x - 1, d) && Math.abs(y(x, d) - y(x, autre)) < 8;
        if (!derriere) c[leve ? "moveTo" : "lineTo"](x, y(x, d));
        leve = derriere;
      }
    }
    c.stroke();
    c.lineWidth = 1.5; c.globalAlpha = .6;
    c.beginPath();
    for (let x = -FIN * .42; x > -demi; x -= PAS / 11) {
      const a = y(x, 0), b = y(x, DEC), s = Math.sign(b - a) * 4;
      if (Math.abs(b - a) > 9) { c.moveTo(x, a + s); c.lineTo(x, b - s); }
    }
    c.stroke();
    c.globalAlpha = 1;
  }

  // Séisme : un sismogramme qui défile d'un bloc. Les ondes P (petites) arrivent d'abord, puis les S (fortes), puis les ondes de surface (longues).
  // Une seule oscillation, dont la hauteur et la longueur changent : aucune petite onde ne peut glisser sur une grande.
  const VITESSE = 70, ECART = 560;                 // pixels par seconde, pixels entre deux séismes
  const passe = (u, a, b) => { const s = Math.min(1, Math.max(0, (u - a) / (b - a))); return s * s * (3 - 2 * s); };   // de 0 à 1 entre a et b, en douceur
  const longueur = u => 9 + 6 * passe(u, 85, 115) + 13 * passe(u, 170, 260);
  const hauteur = u => (7 * passe(u, 0, 14) * (1 - passe(u, 90, 110)) + 40 * passe(u, 92, 116) * Math.exp(-Math.max(0, u - 116) / 48)
    + 19 * passe(u, 165, 250) * Math.exp(-Math.max(0, u - 250) / 110)) * (1 - passe(u, 400, 530));
  const phase = [0];
  for (let u = 0; u < ECART; u++) phase.push(phase[u] + T / longueur(u + .5));
  function seisme(t) {
    const tete = VITESSE * t;
    c.lineWidth = 2;
    c.beginPath();
    c.moveTo(8, 0);
    // Les points du tracé avancent avec l'onde : sa forme ne tremble pas
    for (let n = Math.floor(tete - 9); n >= tete - demi - 2; n--) {
      const x = tete - n, k = Math.floor(n / ECART), u = n - k * ECART;   // u : distance derrière le début du séisme numéro k
      const relief = .8 + .2 * Math.sin(T * u / 61 + 2.4 * k);            // deux séismes ne se ressemblent pas tout à fait
      c.lineTo(x, hauteur(u) * relief * Math.sin(phase[u]) * Math.min(1, (x - 8) / 40));
    }
    c.stroke();
  }

  function dessine(ms) {
    const t = (performance.timeOrigin + ms) / 1000 % 86400;   // l'heure qu'il est : le mouvement continue d'une page à l'autre
    c.setTransform(echelle, 0, 0, echelle, toile.width / 2, toile.height / 2);
    c.clearRect(-demi, -60, 2 * demi, 120);
    adn(t); seisme(t);
    image = requestAnimationFrame(dessine);
  }
  function regle() {
    cancelAnimationFrame(image);
    ligne.classList.toggle("vivante", !calme.matches);
    if (!calme.matches && visible) image = requestAnimationFrame(dessine);
  }
  ligne.append(toile);
  new ResizeObserver(() => {
    const { width, height } = ligne.getBoundingClientRect(), d = Math.min(devicePixelRatio, 2);
    toile.width = width * d; toile.height = height * d;
    echelle = toile.height / 96; demi = toile.width / 2 / echelle;
    c.strokeStyle = getComputedStyle(ligne).color; c.lineCap = c.lineJoin = "round";   // remis à zéro par le changement de taille
  }).observe(ligne);
  new IntersectionObserver(e => { visible = e.at(-1).isIntersecting; if (demi) regle(); }).observe(ligne);
  calme.onchange = regle;
})();
