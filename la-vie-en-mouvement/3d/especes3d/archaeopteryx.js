/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Archaeopteryx lithographica, Solnhofen. Unités : centimètres. */
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 100, regle: [10, "10 cm"], echelle: ["main", 18, "18 cm"], cap: .35, y: 13 };
/* Aile repliée -> aile ouverte : axe et angle de chaque os, une ligne par grande plume. Table écrite par outils-3d/archaeopteryx.py */
const OUVRE = {aile:[.808,-.438,.394,1.487],avant:[.05,.24,-.97,1.596],main:[.136,-.21,.968,1.138],r0:[.059,.114,-.992,1.027],r1:[.06,.112,-.992,1.03],r2:[.061,.11,-.992,1.032],r3:[.062,.108,-.992,1.035],r4:[.064,.106,-.992,1.038],r5:[.143,-.378,.915,.58],r6:[.146,-.376,.915,.589],r7:[.148,-.374,.915,.598],r8:[.151,-.372,.916,.607],r9:[.154,-.37,.916,.617],r10:[.156,-.368,.917,.626],r11:[.159,-.365,.917,.635],r12:[.161,-.362,.918,.644],r13:[.164,-.36,.919,.653],r14:[.166,-.357,.919,.662],r15:[.168,-.354,.92,.672],r16:[.17,-.351,.921,.681],r17:[-.226,-.021,-.974,.404],r18:[-.26,-.056,-.964,.333],r19:[-.311,-.109,-.944,.264],r20:[-.395,-.197,-.897,.197],r21:[-.537,-.357,-.765,.137],r22:[-.717,-.61,-.337,.097],r23:[-.632,-.672,.386,.103],r24:[-.405,-.529,.746,.151],r25:[-.266,-.422,.867,.213],r26:[-.185,-.356,.916,.282],r27:[-.135,-.315,.939,.352]};
export const bete = { taille: 1, vue: [.8, .3, .92], bouge(m, t, a) {
  const g = geste(a, 4.6), f = 1 - g, r = .02 * sin(t * 1.5), bat = d => g * g * sin(a * 8.5 - d), re = f * .035 * Math.max(0, sin(t * .7));      // re : au repos, l'aile se remet en place
  m("torse", Z, r + .10 * g); m("cou", Z, -r - .10 * g); m("cou", Y, .16 * sin(t * .5) * f); m("cou2", Y, .16 * sin(t * .5 - .3) * f); m("tete", Y, .20 * sin(t * .5 - .5) * f); m("tete", Z, .05 * sin(t * .9) + .06 * g);
  m("machoire", Z, -.20 * g * (1 - geste(a - 1.4, 3.2)) - .02 * (1 + sin(t * .9)) * f);
  for (let i = 1; i < 4; i++) { m("queue" + i, Z, .02 * sin(t * .8 - i * .5) - .06 * g - .05 * bat(i * .5 + .8)); m("queue" + i, Y, .03 * sin(t * .6 - i * .5)); }
  for (const [c, s] of [["_G", 1], ["_D", -1]]) {      // au clic : les ailes s'ouvrent plume par plume, puis battent, l'épaule d'abord
    m("aile" + c, X, s * (.12 * g + .42 * bat(0) + re)); m("avant" + c, X, s * .16 * bat(.5)); m("main" + c, X, s * .22 * bat(.9));
    for (const [n, [x, y, z, v]] of Object.entries(OUVRE)) m(n + c, { x: x * s, y: y * s, z }, v * g);
  }
} };
