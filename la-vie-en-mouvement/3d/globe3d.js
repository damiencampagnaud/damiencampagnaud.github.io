/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* LE GLOBE : les planisphères de Ron Blakey sont en projection de Mollweide. Ce fichier fait le calcul inverse,
   point par point : chaque lieu garde sa latitude et sa longitude, rien n'est redessiné.
   Pendant un voyage, le film des continents est posé sur la sphère image par image. */
import * as T from "./three.min.js";
const { PI, sin, cos, asin, sqrt, abs, min, max, SQRT2 } = Math, RAD = PI / 180, { clamp, lerp } = T.MathUtils, calme = matchMedia("(prefers-reduced-motion:reduce)");
/* Point de la carte (1200 x 600) vers latitude et longitude, en radians */
export const lieu = ([x, y]) => { const X = (x - 600) / 600 * 2 * SQRT2, t = asin(clamp((300 - y) / 300, -1, 1)); return [asin(clamp((2 * t + sin(2 * t)) / PI, -1, 1)), clamp(PI * X / (2 * SQRT2 * max(cos(t), .02)), -PI, PI)]; };
export const sens = ([la, lo]) => new T.Vector3(cos(la) * sin(lo), sin(la), cos(la) * cos(lo));
/* Latitude vers l'angle auxiliaire de Mollweide, par dichotomie : 2t + sin 2t = PI sin(lat) */
const aux = la => { let a = -PI / 2, b = PI / 2; const k = PI * sin(la); for (let i = 0; i < 40; i++) { const m = (a + b) / 2; 2 * m + sin(2 * m) < k ? a = m : b = m; } return (a + b) / 2; };

function sphere(n = 120, m = 240) { const P = [], U = [], I = [];
  for (let i = 0; i <= n; i++) { const la = (i / n - .5) * PI, t = aux(la); for (let j = 0; j <= m; j++) { const lo = (j / m - .5) * 2 * PI, d = sens([la, lo]); P.push(d.x, d.y, d.z); U.push(.5 + .5 * lo / PI * cos(t) * .994, .5 + .5 * sin(t) * .994); } }
  for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { const a = i * (m + 1) + j, b = a + m + 1; I.push(a, a + 1, b, b, a + 1, b + 1); }
  const g = new T.BufferGeometry(); g.setAttribute("position", new T.Float32BufferAttribute(P, 3)); g.setAttribute("uv", new T.Float32BufferAttribute(U, 2)); g.setIndex(I); return g; }

export function globe(boite, { images, trait = () => null, points, fils, revers, dit = () => {}, auto = 0, vers = [10, 0] }) {
  const rendu = new T.WebGLRenderer({ antialias: true, alpha: true }), C = rendu.domElement; C.className = "toile"; C.tabIndex = 0; C.setAttribute("role", "img"); C.setAttribute("aria-label", "Globe terrestre. Les flèches du clavier le font tourner."); boite.prepend(C);
  const scene = new T.Scene(), cam = new T.PerspectiveCamera(24, 1, .1, 60), G = new T.Group(), vide = document.createElement("canvas"); vide.width = vide.height = 2;
  const texture = i => { const t = new T.Texture(i); t.minFilter = t.magFilter = T.LinearFilter; t.generateMipmaps = false; t.colorSpace = T.NoColorSpace; return t; }, carte = texture(vide), film = texture(vide), traits = texture(vide), geo = sphere(); carte.needsUpdate = traits.needsUpdate = film.needsUpdate = true;
  const mat = new T.ShaderMaterial({ uniforms: { uC: { value: carte }, uT: { value: traits }, uK: { value: 0 } }, vertexShader: "varying vec2 vU;varying vec3 vN,vP;void main(){vU=uv;vN=normalize(normalMatrix*position);vec4 p=modelViewMatrix*vec4(position,1.);vP=p.xyz;gl_Position=projectionMatrix*p;}",
    fragmentShader: `varying vec2 vU;varying vec3 vN,vP;uniform sampler2D uC,uT;uniform float uK;void main(){vec3 n=normalize(vN),v=normalize(-vP);vec3 c=texture2D(uC,vU).rgb;vec4 t=texture2D(uT,vU);c=mix(c,t.rgb,t.a*uK);
      float l=clamp(dot(n,normalize(vec3(-.42,.5,.76))),0.,1.),b=1.-max(dot(n,v),0.);c*=.34+.86*l;c+=vec3(.10,.24,.28)*pow(b,3.)*(.35+l);gl_FragColor=vec4(c,1.);}` });
  G.add(new T.Mesh(geo, mat)); scene.add(G);
  let w = 1, h = 1, zoom = 1, ry = -vers[1] * RAD, rx = vers[0] * RAD, vy = 0, vx = 0, but = null, sale = true, vivant = true, dernier, source, L = [], dist = 6, R = 1, glisse = 0, duree = 0;
  const q = new T.Quaternion(), qx = new T.Quaternion(), qy = new T.Quaternion(), X = new T.Vector3(1, 0, 0), Y = new T.Vector3(0, 1, 0), S = new T.Vector3();
  const cadre = () => { const f = .955 * zoom * min(1, w / h), k = Math.tan(12 * RAD) * f; dist = sqrt(1 + 1 / (k * k)); cam.position.z = dist; cam.near = dist - 1.05; cam.far = dist + 1.05; cam.updateProjectionMatrix(); R = h / 2 * f; sale = true; };
  const ro = new ResizeObserver(() => { w = boite.clientWidth; h = boite.clientHeight; if (!w || !h) return; rendu.setPixelRatio(min(devicePixelRatio, 2)); rendu.setSize(w, h, false); cam.aspect = w / h; cadre(); fils && fils.setAttribute("viewBox", `0 0 ${w} ${h}`); for (const p of L) p.t = null; }); ro.observe(boite);
  /* Main, molette, clavier */
  const D = new Map(); let ecart = 0;
  C.onpointerdown = e => { C.setPointerCapture(e.pointerId); D.set(e.pointerId, [e.clientX, e.clientY]); vx = vy = ecart = 0; but = null; };
  C.onpointermove = e => { const p = D.get(e.pointerId); if (!p) return dit(sous(e)); const mx = e.clientX - p[0], my = e.clientY - p[1]; D.set(e.pointerId, [e.clientX, e.clientY]);
    if (D.size === 2) { const [a, b] = [...D.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (ecart) { zoom = clamp(zoom * d / ecart, .8, 2.6); cadre(); } ecart = d; return; }
    vy = mx / R; vx = my / R; ry += vy; rx = clamp(rx + vx, -1.48, 1.48); sale = true; dit(null); };
  C.onpointerup = C.onpointercancel = e => D.delete(e.pointerId); C.onpointerleave = () => dit(null);
  if (points) C.addEventListener("wheel", e => { e.preventDefault(); zoom = clamp(zoom * (1 - e.deltaY * .0011), .8, 2.6); cadre(); }, { passive: false });
  C.onkeydown = e => { const k = { ArrowLeft: [-.14, 0], ArrowRight: [.14, 0], ArrowUp: [0, -.14], ArrowDown: [0, .14] }[e.key]; if (k) { but = null; ry += k[0]; rx = clamp(rx + k[1], -1.48, 1.48); } else if (e.key === "+" || e.key === "-") { zoom = clamp(zoom * (e.key === "+" ? 1.15 : .87), .8, 2.6); cadre(); } else return; e.preventDefault(); e.stopPropagation(); sale = true; };
  const sous = e => { const b = C.getBoundingClientRect(); S.set((e.clientX - b.left) / w * 2 - 1, 1 - (e.clientY - b.top) / h * 2, .5).unproject(cam).sub(cam.position).normalize(); const k = cam.position.dot(S), d = k * k - dist * dist + 1; if (d < 0) return null; S.multiplyScalar(-k - sqrt(d)).add(cam.position).applyQuaternion(q.clone().invert()); return asin(clamp(S.y, -1, 1)) / RAD; };
  const regarde = d => { const la = asin(clamp(d.y, -1, 1)), lo = Math.atan2(d.x, d.z); let y = -lo; y += Math.round((ry - y) / (2 * PI)) * 2 * PI; but = [clamp(la * .85, -1.1, 1.1), y]; vx = vy = 0; };
  const milieu = P => { const s = new T.Vector3(); for (const p of P) s.add(p.d1 || p.d); return s.lengthSq() > .01 ? s.normalize() : P[0] && P[0].d.clone(); };
  if (revers) revers.onclick = () => { const c = L.filter(p => p.cache).sort((a, b) => (a.vu || 0) - (b.vu || 0)); c.length && regarde(milieu(c.filter(p => p.d.dot(c[0].d) > .5))); };      // d'abord ceux qu'on n'a pas vus depuis le plus longtemps
  /* Le centre du plus petit cercle qui entoure tous les repères ; null s'ils ne tiennent pas sur une seule face */
  const tous = D => { if (!D.length) return null; const c = D.reduce((s, d) => s.add(d), new T.Vector3()); if (c.lengthSq() < .01) return null; c.normalize(); for (let i = 1; i < 400; i++) c.lerp(D.reduce((a, b) => b.dot(c) < a.dot(c) ? b : a), 1 / (i + 1)).normalize(); return D.every(d => d.dot(c) > .3) ? c : null; };
  const cible = P => tous(P.map(p => p.d1 || p.d)) || milieu(proches(P));
  const foyer = () => !L.length ? null : L[0].point ? sens([.35, .2]) : cible(L.filter(p => !p.point));
  const centre = () => { const f = foyer(); zoom = 1; cadre(); f && regarde(f); }; C.ondblclick = centre;
  const proches = P => { const n = P.map(p => P.filter(o => o.d.dot(p.d) > .5)); return n.sort((a, b) => b.length - a.length)[0]; };      // le plus grand groupe voisin

  function etiquettes(k) {      // chaque vignette reste reliée à son vrai lieu ; elle s'écarte pour ne pas couvrir les autres
    let n = 0; const vus = [];
    for (const p of L) { if (!p.t) { p.t = [p.el.offsetWidth || 90, p.el.offsetHeight || 80]; } S.copy(p.d).applyQuaternion(q); const c = S.dot(cam.position) / dist; p.cache = c < 1 / dist + .06; S.project(cam); p.a = [(S.x + 1) / 2 * w, (1 - S.y) / 2 * h]; p.el.classList.toggle("loin", p.cache); p.el.tabIndex = p.cache ? -1 : 0; if (p.cache) { n++; p.q = null; } else { vus.push(p); p.vu = performance.now(); } }
    for (const p of vus) p.v = p.point ? [...p.a] : [p.a[0] + p.o[0] * R, p.a[1] + p.o[1] * R];
    const F = vus.filter(p => !p.point); for (let i = 0; i < 14; i++) for (let a = 0; a < F.length; a++) for (let b = a + 1; b < F.length; b++) { const A = F[a], B = F[b], dx = B.v[0] - A.v[0], dy = B.v[1] - A.v[1], ox = (A.t[0] + B.t[0]) / 2 + 8 - abs(dx), oy = (A.t[1] + B.t[1]) / 2 + 8 - abs(dy); if (ox > 0 && oy > 0) { if (ox < oy) { const s = (dx < 0 ? -1 : 1) * ox / 2; A.v[0] -= s; B.v[0] += s; } else { const s = (dy < 0 ? -1 : 1) * oy / 2; A.v[1] -= s; B.v[1] += s; } } }
    let bouge = false;
    for (const p of vus) { if (!p.point) { p.v[0] = clamp(p.v[0], p.t[0] / 2, w - p.t[0] / 2); p.v[1] = clamp(p.v[1], p.t[1] / 2, h - p.t[1] / 2); } if (!p.q || p.point) p.q = p.v; else { const m = [lerp(p.q[0], p.v[0], k), lerp(p.q[1], p.v[1], k)]; bouge ||= abs(m[0] - p.v[0]) + abs(m[1] - p.v[1]) > .4; p.q = m; } p.el.style.left = p.q[0].toFixed(1) + "px"; p.el.style.top = p.q[1].toFixed(1) + "px"; }
    for (const p of L) if (p.l) { const o = p.cache ? "none" : ""; p.l.style.display = p.c.style.display = o; if (!p.cache) { p.l.setAttribute("x1", p.q[0]); p.l.setAttribute("y1", p.q[1]); p.l.setAttribute("x2", p.a[0]); p.l.setAttribute("y2", p.a[1]); p.c.setAttribute("cx", p.a[0]); p.c.setAttribute("cy", p.a[1]); } }
    if (revers) { revers.hidden = !n; const t = `Voir l'autre côté (${n})`; if (n && revers.textContent !== t) revers.textContent = t; }
    return bouge; }

  function pas(ms) { if (!vivant) return; requestAnimationFrame(pas); const dt = min(.05, (ms - (dernier ?? ms)) / 1000); dernier = ms; if (!C.offsetParent || !w) return;
    const i = images(), video = i instanceof HTMLVideoElement; if (video) { if (i.readyState >= 2) { if (!i.width) { i.width = i.videoWidth; i.height = i.videoHeight; } film.image = i; film.needsUpdate = true; mat.uniforms.uC.value = film; source = null; sale = true; } } else if (i.complete && i.naturalWidth && i.src !== source) { source = i.src; carte.dispose(); carte.image = i; carte.needsUpdate = true; mat.uniforms.uC.value = carte; sale = true; }
    const t = trait(); if (!!t !== !!mat.uniforms.uK.value || (t && video)) { sale = true; if (t) { traits.dispose(); traits.image = t; traits.needsUpdate = true; } mat.uniforms.uK.value = t ? 1 : 0; }
    if (but) { const k = calme.matches ? 1 : 1 - Math.exp(-dt * 3.2); rx = lerp(rx, but[0], k); ry = lerp(ry, but[1], k); sale = true; if (abs(rx - but[0]) + abs(ry - but[1]) < .002) but = null; }
    else if (!D.size) { if (abs(vy) + abs(vx) > .0003) { ry += vy; rx = clamp(rx + vx, -1.48, 1.48); const f = calme.matches ? 0 : Math.exp(-dt * 2.6); vy *= f; vx *= f; sale = true; } else if (auto) { ry += auto * dt * (1 - .75 * cos(ry)); rx = lerp(rx, vers[0] * RAD, dt * .6); sale = true; } }      // la Terre tourne vers l'est, plus vite du côté du grand océan, sans continent
    if (glisse < duree) { glisse = min(duree, glisse + dt); const k = T.MathUtils.smoothstep(glisse / duree, 0, 1); for (const p of L) if (p.d1) p.d.copy(p.d0).lerp(p.d1, k).normalize(); sale = true; }
    if (!sale) return; sale = false; q.copy(qx.setFromAxisAngle(X, rx)).multiply(qy.setFromAxisAngle(Y, ry)); G.quaternion.copy(q); rendu.render(scene, cam); if (L.length && etiquettes(calme.matches ? 1 : 1 - Math.exp(-dt * 11))) sale = true; }
  requestAnimationFrame(pas);
  return {
    /* Nouvelle liste de repères, ou les mêmes qui se déplacent en d secondes */
    poser(P, d = 0) { const D1 = P.map(p => sens(lieu(p.px)));
      if (d && L.length === P.length) { L.forEach((p, i) => { p.d0 = p.d.clone(); p.d1 = D1[i]; }); glisse = 0; duree = d; regarde(cible(L.map((p, i) => ({ ...p, d: D1[i], d1: null })))); return; }
      L = P.map((p, i) => ({ ...p, d: D1[i], o: [0, 0] })); glisse = duree = 0; if (fils) { fils.setAttribute("viewBox", `0 0 ${w} ${h}`); fils.innerHTML = ""; }
      const N = "http://www.w3.org/2000/svg"; for (const p of L) if (!p.point) { p.l = fils.appendChild(document.createElementNS(N, "line")); p.c = fils.appendChild(document.createElementNS(N, "circle")); p.c.setAttribute("r", 5); p.eco && p.c.setAttribute("class", "eco"); }
      const reste = L.filter(p => !p.point), G_ = []; for (const p of reste) { const g = G_.find(g => g[0].d.dot(p.d) > .94); g ? g.push(p) : G_.push([p]); }
      for (const g of G_) { const n = g.length, r = n === 1 ? .3 : .3 + .045 * n; g.forEach((p, i) => { const a = -PI / 2 + (i + (n % 2 ? 0 : .5)) / n * 2 * PI; p.o = [cos(a) * r * 1.3, sin(a) * r]; }); }
      const f = foyer(); f && regarde(f); sale = true; },
    centre,
    ferme() { vivant = false; ro.disconnect(); geo.dispose(); mat.dispose(); [carte, film, traits].forEach(t => t.dispose()); rendu.dispose(); rendu.forceContextLoss(); C.remove(); if (revers) revers.hidden = true; for (const p of L) { p.el.classList.remove("loin"); p.el.tabIndex = 0; } }
  };
}
