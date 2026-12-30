/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Toute fin du Permien : Pseudophillipsia (Qinglong, Chine) et Paratirolites (mont Baghuk, Iran). Unité : le centimètre.
   Un fond de calcaire rougeâtre en rognons, profond et presque sans lumière : ni algues ni reflets de surface. */
import { bete as pseudophillipsia } from "../especes3d/pseudophillipsia.js";
import { bete as paratirolites } from "../especes3d/paratirolites.js";

export const milieu = {
  large: 50, prof: 33, eau: true, reflets: false, regle: [10, "10 cm"], brume: [0x16344c, .011], sol: [0xd08a6c, 0x8a5646], relief: .03,
  cam: { r: 54, az: .02, el: .16, y: 8 }, echelle: ["main", 18, "18 cm", [15.5, -8]],
  decor: ["dev/fond", "ellesmere/sol"], fond: "dev/fond", terre: "ellesmere/sol", trame: [3.6, 2.4], modeles: ["rocher"],
  lumiere: { ciel: 0xa8c8e0, terre: 0x5a3a34, force: 1.5, contre: 0x78b4e0, contreForce: 1.8, spot: 0xf6f0e8 },
  animaux: { paratirolites: { p: [2, 10.8, 3], tour: [5, .9, .05], copies: [{ p: [-13, 1.5, -10], ph: 2.2, k: .85 }, { p: [4, 7, -14], ph: 4.1, k: .62 }] },
    pseudophillipsia: { p: [-9, 0, 9.5], cap: .45, plat: 3, copies: [{ p: [-5.4, 0, -3.8], cap: 2.2, k: .9, ph: .4 }, { p: [14.6, 0, 2.2], cap: 1.2, ph: .8 }] } },
};
export const betes = { paratirolites, pseudophillipsia };

export function decor({ W, D, place, roc, alea, bord }) {
  roc.material.color.setRGB(1.35, .5, .33);
  const champ = () => { const q = bord(4)(); return q; };
  place(260, k => { const q = champ(); return q && [q[0], q[1], k < 14 ? alea(2, 3.8) : alea(.5, 1.7), .42, .12]; }, roc.geometry, roc.material);      // rognons de calcaire, bas et serrés
  place(5, () => { const x = alea(-W * .46, W * .46), z = alea(-D * .45, -D * .26); return [x, z, alea(2.6, 4.2), .5, .8]; }, roc.geometry, roc.material);
}
