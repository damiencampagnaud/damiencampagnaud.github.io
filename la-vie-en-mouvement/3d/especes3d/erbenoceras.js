/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { ammonite } from "../ammonite.js";
/* Unité : le centimètre. 15,6 cm de diamètre : les tours se frôlent sans se toucher */
export const pose = { large: 46, y: 8.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 11.5, 0], tour: [5, .9, .05] };
export const bete = { taille: 1, vue: [1, .1, .98], vit: 1, bouge: ammonite({ recul: .55 }) };
