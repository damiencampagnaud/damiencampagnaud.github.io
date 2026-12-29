// Contrôle des écosystèmes, sans navigateur : node vitrines.mjs
// Chaque animal modélisé doit être dans une vitrine de la carte et une seule ; chaque vitrine doit avoir son lieu, ses modèles, son image, et ne pas peser trop lourd.
import fs from 'node:fs'; import assert from 'node:assert';
const J = import.meta.dirname + '/../voyage-des-continents/', lit = f => fs.readFileSync(J + f, 'utf8');
const { ETAPES, GISEMENTS, ESPECES, GEO, IMAGES, MESURES } = new Function(lit('contenu.js') + lit('geo.js') + lit('images.js') + ';return { ETAPES, GISEMENTS, ESPECES, GEO, IMAGES, MESURES }')();
const ou = {}, MAX = 6.5; let ko = 0; const verifie = (ok, m) => { if (!ok) { ko++; console.log('  À REVOIR', m); } };
const cam = new Function('return ' + lit('app.js').match(/const VITRINES = (\{.*?\});/)[1])().cam; assert(cam.length > 1);
for (const e of ETAPES) for (const v of e.vitrines || []) {
  const M = v.id === 'cam' ? { animaux: Object.fromEntries(cam.map(x => [x, 1])) } : (await import(`${J}3d/vitrines/${v.id}.js`)).milieu, A = Object.keys(M.animaux);
  const mo = A.reduce((s, x) => s + (fs.existsSync(`${J}3d/${x}.glb`) ? fs.statSync(`${J}3d/${x}.glb`).size : NaN), 0) / 1048576;
  console.log(`${v.id.padEnd(11)} ${mo.toFixed(1)} Mo  ${A.join(', ')}`); for (const x of A) { (ou[x] ||= []).push(v.id); verifie(ESPECES[x], `${x} : pas de fiche`); }
  verifie(mo <= MAX, `${v.id} : modèles absents ou plus de ${MAX} Mo`); verifie(e.gisements.includes(v.lieu) && GEO.sites[v.lieu], `${v.id} : lieu ${v.lieu}`); verifie(fs.existsSync(`${J}milieux/v-${v.id}.webp`), `${v.id} : pas d'image`);
  for (const d of M.decor || []) verifie(fs.existsSync(`${J}3d/decor/${d}.webp`), `${v.id} : décor ${d}`); }
const la = f => fs.existsSync(`${J}especes/${f}.webp`);
for (const [x, e] of Object.entries(ESPECES)) { const I = IMAGES[x] || []; verifie(I.length, `${x} : pas dans images.js`); verifie(!ou[x] || MESURES[x], `${x} : pas de vue pour la mesure`); verifie(!MESURES[x] || la(x + '-m'), `${x} : pas d'image -m`);
  for (const [k, genre, credit] of I) verifie(la(`${x}-${k}`) && genre && credit, `${x} : image, genre ou crédit de -${k}`); for (const [k, sans] of [['f', e.sansF], ['r', e.sansR]]) verifie(sans || I.some(i => i[0] === k), `${x} : -${k} n'est pas dans images.js`); }
for (const [x, l] of Object.entries(ou)) verifie(l.length === 1, `${x} est dans ${l.join(' et ')}`);
const seuls = Object.keys(ESPECES).filter(x => !ou[x]);
console.log(`${Object.keys(ou).length} animaux dans ${new Set(Object.values(ou).flat()).size} vitrines. Pas encore dans une vitrine de la carte : ${seuls.join(', ') || 'aucun'}`); console.log(ko ? `${ko} à revoir` : 'Tout est bon'); process.exit(ko ? 1 : 0);
