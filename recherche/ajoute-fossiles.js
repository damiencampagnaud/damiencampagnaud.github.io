// Complète la-vie-en-mouvement/geo.js pour les fossiles et les gisements ajoutés dans contenu.js :
// position du gisement sur la carte ancienne et sur la carte actuelle, place de la bulle, point de la carte finale.
//   node recherche/ajoute-fossiles.js      (peut être relancé : ce qui existe déjà n'est pas touché)
// Positions anciennes : service GPlates (gws.gplates.org/reconstruct/reconstruct_points, modèle PALEOMAP de C. R. Scotese,
// le même que le reste du fichier), à l'âge de la carte de l'étape. Cartes de 1200 x 600 en projection de Mollweide.
const fs = require("fs"), path = require("path"), R = path.join(__dirname, "../la-vie-en-mouvement/");
/* gisement : [latitude, longitude aujourd'hui, longitude, latitude à l'âge de la carte de son étape] */
const NOUVEAUX = {
  churchill: [58.77, -94.14, -57.8967, -10.6307],      // carte de −470 Ma
  dudley: [52.53, -2.09, -14.89, -24.9056],            // −430 Ma
  zguilma: [29.71, -6.70, 4.1661, -36.5313],           // −370 Ma
  shunner: [54.37, -2.22, 11.0509, 5.5699],            // −300 Ma
  qinglong: [26.03, 105.10, 94.6134, -9.8337],         // −280 Ma
  montsec: [42.02, 0.89, 5.9076, 29.66],               // −105 Ma
  filondouze: [30.95, -4.05, 7.3341, -36.0391],        // −370 Ma
  bowland: [53.96, -2.55, 10.9148, 5.1373],            // −300 Ma
  baghuk: [31.57, 52.44, 52.1476, -23.4253],           // −280 Ma
  gottwollshausen: [49.12, 9.70, 10.5584, 31.5735],    // −220 Ma
  kemkem: [30.51, -4.84, -3.3917, 18.4866],            // Er Remlia (Paleobiology Database, 227024) ; −105 Ma
  rouen: [49.44, 1.10, 5.5385, 38.4642],               // −105 Ma
  aramis: [10.5, 40.5, 38.7383, 9.1552],               // −20 Ma
  whitehill: [-31.47, 19.77, -42.1516, -57.5871],      // Calvinia ; −280 Ma
  irati: [-21.47, -47.36, -22.0058, -41.612],          // Santa Rosa de Viterbo ; −280 Ma
  bayreuth: [49.95, 11.58, 11.4219, 32.8578],          // −220 Ma
  hitan: [29.333, 30.183, 25.3142, 19.9514],           // Wadi al-Hitan ; −50 Ma
  hadar: [11.167, 40.633, 38.8786, 9.8206],            // −20 Ma
};
let src = fs.readFileSync(R + "geo.js", "utf8"); const GEO = new Function(src + ";return GEO")(), plus = { sites: {}, bulles: {}, fin: {} };
const { ETAPES, GISEMENTS } = new Function(fs.readFileSync(R + "contenu.js", "utf8") + ";return { ETAPES, GISEMENTS }")();
const moll = (lon, lat) => { let t = lat * Math.PI / 180; const k = Math.PI * Math.sin(t);
  for (let i = 0; i < 30; i++) t -= (2 * t + Math.sin(2 * t) - k) / (2 + 2 * Math.cos(2 * t) || 1e-9);
  return [Math.round(600 + lon / 180 * 600 * Math.cos(t)), Math.round(300 - 300 * Math.sin(t))]; };
const pres = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1]);
/* contrôle : la formule redonne un gisement existant (Wheeler, aujourd'hui et à −500 Ma) */
console.assert(pres(moll(-113.3, 39.3), GEO.sites.wheeler.a) < 2 && pres(moll(-91.0496, -1.1606), GEO.sites.wheeler.p) < 2, "projection fausse");
for (const [g, [lat, lon, lonp, latp]] of Object.entries(NOUVEAUX)) if (!GEO.sites[g]) GEO.sites[g] = plus.sites[g] = { p: moll(lonp, latp), a: moll(lon, lat), latp: Math.round(latp), lat, lon };
/* la place la plus dégagée autour d'un point, parmi des cercles de rayons r */
const libre = (q, autres, r, x0, x1, y0, y1) => { let m, sm = -1e9;
  for (const rr of r) for (let a = 0; a < 360; a += 15) { const c = [Math.round(q[0] + rr * Math.cos(a * Math.PI / 180)), Math.round(q[1] + rr * Math.sin(a * Math.PI / 180))];
    if (c[0] < x0 || c[0] > x1 || c[1] < y0 || c[1] > y1) continue;
    const s = Math.min(r[0] * 1.3, ...autres.map(o => pres(o, c))) - rr * .12; if (s > sm) sm = s, m = c; }
  return m; };
let n = 0;
for (const e of ETAPES) { if (e.final) continue;
  const tous = e.gisements.map(g => [GISEMENTS[g].especes[0], g]);      // un point par gisement, avec l'image de sa première espèce
  for (const [x, g] of tous) { if (GEO.bulles[x]) continue; const s = GEO.sites[g]; if (!s) throw Error("gisement sans position : " + g);
    const autres = k => [...tous.map(([y]) => y), "@" + e.id].filter(y => GEO.bulles[y]).map(y => GEO.bulles[y].slice(k, k + 2)).concat(e.gisements.map(h => GEO.sites[h][k ? "a" : "p"]));
    GEO.bulles[x] = plus.bulles[x] = [...libre(s.p, autres(0), [110, 140, 170, 200, 240, 280], 70, 1130, 60, 520), ...libre(s.a, autres(2), [110, 140, 170, 200, 240, 280], 70, 1130, 60, 520)];
    GEO.fin[x] = plus.fin[x] = libre(s.a, Object.values(GEO.fin), [18, 26, 34, 44], 10, 1190, 10, 590); n++; console.log(e.id, x, GEO.bulles[x].join(","), "fin", GEO.fin[x].join(",")); } }
/* un second gisement d'une espèce (Irati, pour Mesosaurus) a son propre point sur la carte finale */
{ const vus = {}; for (const g in GISEMENTS) { const x = GISEMENTS[g].especes[0]; if (vus[x] && !GEO.fin[g]) GEO.fin[g] = plus.fin[g] = libre(GEO.sites[g].a, Object.values(GEO.fin), [18, 26, 34, 44], 10, 1190, 10, 590); vus[x] ??= g; } }
/* le fichier garde ses commentaires : les ajouts sont glissés au début de chaque liste */
for (const k in plus) { const cle = `"${k}":{`, t = JSON.stringify(plus[k]).slice(1, -1); if (src.split(cle).length !== 2) throw Error("liste introuvable : " + k); if (t) src = src.replace(cle, cle + t + ","); }
fs.writeFileSync(R + "geo.js", src);
console.log(n, "fossiles ajoutés");
