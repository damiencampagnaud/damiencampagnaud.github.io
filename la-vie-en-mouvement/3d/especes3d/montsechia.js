/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
import { X, Y, Z, geste, sin } from "../outils.js";
/* Unité : le centimètre. Deux rameaux sans racines, entre deux eaux : longues feuilles à gauche, petites feuilles et fruits à droite. Au clic : un courant les fait plier et onduler */
export const pose = { large: 46, y: 11.5, regle: [5, "5 cm"], echelle: ["main", 18, "18 cm"], eau: true, p: [0, 1.5, 0], cap: .2 };
export const bete = { taille: 1, vue: [-.75, .10, 1.0], bouge(m, t, a) {
  const g = geste(a, 4.4);
  const plie = (nom, n, k, f) => { for (let i = 0; i < n; i++) { m(nom + i, Z, -.045 * k * g + (.012 + .05 * g) * k * sin(t * .8 + a * g * 1.6 - i * .6 + f)); m(nom + i, X, (.012 + .035 * g) * k * sin(t * .6 - i * .5 + f)); } };
  plie("tige", 5, 1, 0); plie("axe", 5, 1, .9);
  for (let i = 0; i < 9; i++) for (const c of ["a", "b"]) plie(`rameau${i}${c}`, 2, 1.7, i * .9 + (c === "b" ? 2 : 0));
  for (let i = 0; i < 26; i++) plie(`brin${i}_`, 2, 1.5, i * 1.3); } };
