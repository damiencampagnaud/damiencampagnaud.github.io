// La ligne sous le titre des quatre pages, vivante : l'ADN tourne sur lui-même et des séismes partent de la jonction puis traversent l'écran.
// Mêmes formes que l'image fixe (images/ligne-adn-seisme.svg), qui reste affichée sans JavaScript ou avec « réduire les animations ».
(() => {
  const ligne = document.querySelector(".ligne"), toile = document.createElement("canvas"), c = toile.getContext("2d");
  const calme = matchMedia("(prefers-reduced-motion:reduce)"), T = 2 * Math.PI;
  const TOUR = 9, PAUSE = 6;                       // secondes : un tour d'hélice, l'attente entre deux séismes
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

  // Séisme : les ondes P (petites) vont plus vite que les ondes S (fortes), suivies des ondes de surface (lentes).
  // L'écart entre elles grandit donc avec la distance. Vitesses en pixels par seconde : ce n'est pas à l'échelle.
  const ONDES = [
    { v: 121, ampli: 12, monte: 8, dure: 60, longueurs: [7.3, 8.6, 9.7, 10.8] },
    { v: 70, ampli: 56, monte: 10, dure: 70, longueurs: [11.5, 13.2, 15.1, 16.8] },
    { v: 62, ampli: 34, monte: 60, dure: 110, longueurs: [24.4, 27.1, 30.6] }];
  const hasard = k => { const s = Math.sin(k * 12.9898) * 43758.5453; return s - Math.floor(s); };
  function seisme(t) {
    const premier = Math.floor((t - (demi + 500) / 62) / PAUSE), dernier = Math.floor(t / PAUSE);
    c.lineWidth = 2;
    c.beginPath();
    c.moveTo(8, 0);
    for (let x = 9; x <= demi + 2; x += 1.5) {
      let y = Math.sin(T * (x - 18 * t) / 37) + .6 * Math.sin(T * (x - 31 * t) / 19);   // le bruit de fond, jamais tout à fait plat
      for (let k = premier; k <= dernier; k++) for (const o of ONDES) {
        const u = o.v * (t - k * PAUSE) - x;       // distance derrière le front de l'onde
        if (u <= 0 || u > 6 * o.dure) continue;
        let s = 0;
        o.longueurs.forEach((l, i) => s += Math.sin(T * (u / l + hasard(k + i * 7.1))));
        y += o.ampli * (.75 + .25 * hasard(k)) * Math.min(1, u / o.monte) * Math.exp(-u / o.dure - x / 2400) * s / o.longueurs.length ** .6;
      }
      c.lineTo(x, 42 * Math.tanh(y * Math.min(1, (x - 8) / 40) / 42));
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
