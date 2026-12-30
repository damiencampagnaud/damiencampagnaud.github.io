/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
// Essai du mode « modèle seul » : repris de la vitrine du Crétacé
import { X, Y, Z, geste, sin } from "../outils.js";
export const pose = { large: 26, regle: [5, "5 m"], echelle: ["humain", 1.75, "1,75 m"] };
export const bete = { taille: 1, vue: [.72, .1, .98], haut: .06, bouge(m, t, a) { const g = geste(a, 3.2); m("cou", Y, .16 * sin(t * .37) * (1 - g)); m("machoire", Z, .2 - .26 * g); m("tete", Z, .1 * g); } };
