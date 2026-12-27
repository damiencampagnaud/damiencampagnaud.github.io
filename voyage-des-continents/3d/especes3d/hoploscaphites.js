import { ammonite } from "../ammonite.js";
/* Unité : le centimètre. 5,1 cm de diamètre */
export const pose = { large: 46, y: 8.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 9, 0], tour: [5, .9, .05] };
export const bete = { taille: 1, vue: [1, .1, .98], vit: 1, bouge: ammonite({ recul: .66, courbe: .36, f: [.805, .593, 0], h: [-.593, .805, 0] }) };
