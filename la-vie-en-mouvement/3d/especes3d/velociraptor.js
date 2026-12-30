/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Velociraptor mongoliensis, désert de Gobi. Unité : le mètre. */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 7, regle: [1, "1 m"], echelle: ["humain", 1.75, "1,75 m"], cap: -.25 };
/* Bras replié -> bras ouvert : axe et angle de chaque os, une ligne par grande plume. Table écrite par outils-3d/velociraptor.py */
const OUVRE = {aile:[.849,-.348,.398,1.524],avant:[-.057,.065,-.996,1.362],main:[.122,.15,.981,.547],r0:[.078,.017,-.997,.87],r1:[.082,.012,-.997,.853],r2:[.085,.007,-.996,.836],r3:[.273,-.001,.962,.566],r4:[.275,-.002,.961,.57],r5:[.278,-.002,.961,.574],r6:[.28,-.003,.96,.578],r7:[.282,-.003,.959,.582],r8:[.284,-.003,.959,.586],r9:[.287,-.003,.958,.59],r10:[.288,-.003,.957,.594],r11:[.29,-.002,.957,.598],r12:[.292,-.002,.956,.602],r13:[.294,-.001,.956,.606],r14:[.295,-.001,.956,.61],r15:[.296,.0,.955,.615],r16:[.297,.001,.955,.619],r17:[.449,-.578,.681,.198],r18:[.345,-.481,.806,.256],r19:[.272,-.412,.87,.32],r20:[.22,-.363,.905,.387],r21:[.182,-.327,.927,.456],r22:[.152,-.301,.941,.526],r23:[.128,-.281,.951,.597]};
const PAS = [["_G", 1, .137, .013, -.03, -.12], ["_D", -1, -.199, .04, -.141, .3]];      // un pied devant, un pied derrière, posés au sol : cuisse, jambe, pied, orteils
export const bete = { taille: 1, vue: [.76, .13, .98], bouge(m, t, a) {      // clic : il baisse la tête, gueule ouverte, écarte les bras plume par plume et fait claquer ses griffes en faucille
  const g = geste(a, 4.2), f = 1 - g, r = .012 * sin(t * 1.8), vif = (x, w) => Math.tanh(4 * sin(x * w)) * .5 + .5 * sin(x * w);
  m("torse", Z, r - .10 * g); m("cou", Z, -r - .16 * g); m("cou2", Z, .06 * sin(t * .9) * f + .10 * g); m("cou", Y, .10 * vif(t, .7) * f); m("cou2", Y, .10 * vif(t - .1, .7) * f + .10 * g * sin(a * 3)); m("tete", Y, .18 * vif(t - .15, .7) * f); m("tete", Z, .04 * sin(t * 1.1) * f + .12 * g);
  m("machoire", Z, -.42 * g * (.8 + .2 * sin(a * 9)) - .012 * (1 + sin(t * .9)) * f);
  for (let i = 1; i < 4; i++) { m("queue" + i, Y, .05 * sin(t * .8 - i * .5) + .05 * g * sin(a * 3 - i * .5)); m("queue" + i, Z, .015 * sin(t * 1.8 - i * .4) - .05 * g); }
  for (const [c, s, cu, ja, pi, or] of PAS) {
    m("cuisse" + c, Z, cu); m("jambe" + c, Z, ja); m("pied" + c, Z, pi); m("orteils" + c, Z, or); m("griffe" + c, Z, .06 * sin(t * .6 + s) - .60 * g * Math.max(0, sin(a * 7 + (s > 0 ? 0 : 1.6))));
    m("aile" + c, X, s * (.02 * sin(t * 1.8) + .10 * g * sin(a * 8)));
    for (const [n, [x, y, z, v]] of Object.entries(OUVRE)) m(n + c, { x: x * s, y: y * s, z }, v * g * .8);
  }
} };
