import { X, Y, Z, geste, sin, PI } from "../outils.js";
/* Unité : le centimètre (modèle sculpté 1,5 fois trop grand). 5 cm. Au clic : il s'enroule en boule, comme un cloporte, puis se déroule */
export const pose = { large: 46, y: 7.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, cap: .3 };
const deux = n => String(n).padStart(2, "0"), courbe = Array.from({ length: 14 }, (_, i) => .481 * Math.exp(-.1 * i));      // 3,8 rad en tout, surtout à l'avant du thorax
export const bete = { taille: 1 / 1.5, vue: [.75, .32, 1], bouge(m, t, a) {
  const q = geste(a, 5.6), r = 1 - q, p = Math.min(1, q * 3), leve = Math.asin(1.5 * sin(Math.min(1, 1.4 * q) * PI / 2) / 6), v = t * 2;      // le levier invisible soulève la boule, qui reste posée au sol
  m("leve1", Z, leve); m("leve2", Z, -leve); m("corps00", Z, -.6 * q - 1.6 * q * r + .01 * r * sin(t * .8)); courbe.forEach((c, i) => m("corps" + deux(i + 1), Z, c * q));
  for (let i = 0; i < 18; i++) for (const [c, s, d] of [["_G", 1, 0], ["_D", -1, .5]]) { m("patte" + deux(i) + c, X, -s * 2.5 * p); m("patte" + deux(i) + c, Z, .1 * (1 - p) * sin(v - i * .55 + d)); }
  for (const [c, s] of [["_G", 1], ["_D", -1]]) { m("antenne1" + c, Y, s * (.12 * (1 - p) * sin(t * .9 + s) - .3 * p)); m("antenne2" + c, Y, s * (.15 * (1 - p) * sin(t * .9 - .8 + s) - .9 * p)); m("antenne1" + c, Z, .1 * (1 - p) * sin(t * .7 + s) - 2.9 * p); } } };
