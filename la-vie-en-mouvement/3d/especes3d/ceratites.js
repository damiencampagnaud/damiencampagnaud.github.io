/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { ammonite } from "../ammonite.js";
/* Unité : le centimètre. 13,5 cm de diamètre */
export const pose = { large: 46, y: 8.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 10.5, 0], tour: [5, .9, .05] };
export const bete = { taille: 1, vue: [1, .1, .98], vit: 1, bouge: ammonite({ recul: .56 }) };
