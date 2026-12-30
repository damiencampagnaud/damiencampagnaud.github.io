/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { ammonite } from "../ammonite.js";
/* Unité : le centimètre. 11 cm de haut : taille estimée. La spire est si serrée que l'animal ne rentre qu'en partie */
export const pose = { large: 46, y: 11.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 7, 0], tour: [5, .9, .05] };
export const bete = { taille: 1, vue: [.35, .08, 1.12], haut: .1, vit: 1, bouge: ammonite({ axe: [-.247, -.926, -.285], recul: .6, f: [.939, -.342, .039], h: [.341, .94, .014], l: [.042, 0, -.999] }) };
