/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Petits outils pour animer un animal dans vitrines/<étape>.js. Aucun moteur 3D n'est chargé ici. */
export const X = { x: 1, y: 0, z: 0 }, Y = { x: 0, y: 1, z: 0 }, Z = { x: 0, y: 0, z: 1 }, { sin, cos, PI } = Math;
const doux = (x, a, b) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
/* Courbe d'un geste après un clic : monte, tient, redescend (0 à 1). a = secondes depuis le clic, d = durée */
export const geste = (a, d = 3.4) => a < 0 || a > d ? 0 : doux(a, 0, .7) * (1 - doux(a, d - .9, d));
