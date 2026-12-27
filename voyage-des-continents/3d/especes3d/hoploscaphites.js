import { ammonite } from "../ammonite.js";
/* Unité : le centimètre. 5,1 cm de diamètre */
export const pose = { large: 46, y: 8.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 9, 0], tour: [5, .9, .05] };
export const bete = { taille: 1, vue: [1, .1, .98], vit: 1, bouge: ammonite({ recul: .369, f: [.669, .743, 0], h: [-.743, .669, 0] }) };
