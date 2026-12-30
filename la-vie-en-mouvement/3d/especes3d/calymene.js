/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin, PI } from "../outils.js";
/* Unité : le centimètre. 5 cm. Au clic : il s'enroule en boule, comme un cloporte, puis se déroule. Angles et hauteurs calculés pour que la queue vienne se loger sous le bord de la tête */
export const pose = { large: 46, y: 7.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, cap: .3 };
const deux = n => String(n).padStart(2, "0"), courbe = Array.from({ length: 14 }, (_, i) => .39 * Math.exp(-.08 * i));      // 3,4 rad en tout, surtout à l'avant du thorax
const haut = [0, .155, .385, .545, .72, 1.01, 1.245, 1.355, 1.3, 1.205, 1.075, 1.075], monte = q => { const i = Math.floor(q * 10); return haut[i] + (haut[i + 1] - haut[i]) * (q * 10 - i); };      // de combien soulever la boule pour qu'elle reste posée au sol
export const bete = { taille: 1, vue: [.75, .32, 1], bouge(m, t, a) {
  const q = geste(a, 5.6), r = 1 - q, p = Math.min(1, q * 3), leve = Math.asin(monte(q) / 4), v = t * 2;      // le levier invisible, long de 4 cm
  m("leve1", Z, leve); m("leve2", Z, -leve); m("corps00", Z, -.6 * q - 1.6 * q * r + .01 * r * sin(t * .8)); courbe.forEach((c, i) => m("corps" + deux(i + 1), Z, c * q));
  for (let i = 0; i < 21; i++) for (const [c, s, d] of [["_G", 1, 0], ["_D", -1, .5]]) { m("patte" + deux(i) + c, X, -s * 2.2 * p); m("patte" + deux(i) + c, Z, .1 * (1 - p) * sin(v - i * .55 + d)); }
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("antenne1" + c, Y, s * (.12 * (1 - p) * sin(t * .9 + s) + .2 * p)); m("antenne2" + c, Y, s * (.15 * (1 - p) * sin(t * .9 - .8 + s) - 1.95 * p)); m("antenne1" + c, Z, .1 * (1 - p) * sin(t * .7 + s) - 2.9 * p); } } };
