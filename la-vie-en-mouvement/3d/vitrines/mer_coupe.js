/*! © 2026 Damien Campagnaud. Tous droits réservés, hors contenus d'autres auteurs cités dans les crédits.
    Copie, modification ou republication interdites sans son autorisation écrite.
    Original : https://damiencampagnaud.github.io/la-vie-en-mouvement/ */
/* Partagé par maastricht, calvert et dev_rivieres : l'eau vue par la tranche, comme dans lyme. coin : si une berge occupe la gauche et le fond, x et z où l'eau commence. MER = hauteur de la surface, teinte de la surface, teinte de l'eau */
import { PI } from "../outils.js";
export function coupe({ T, W, D, scene, alea, toile, garde, anime }, MER, surface, eau, [x0, z0] = [-W / 2, -D / 2]) {
  const l0 = W / 2 - x0, p0 = D / 2 - z0, cx = x0 + l0 / 2, cz = z0 + p0 / 2;
  const rides = garde(toile(256, 256, (c, w) => { c.fillStyle = "#808080"; c.fillRect(0, 0, w, w); c.lineWidth = 3; for (let i = 0; i < 620; i++) { c.strokeStyle = alea() > .5 ? "rgba(255,255,255,.28)" : "rgba(0,0,0,.28)"; c.beginPath(); c.ellipse(alea(w), alea(w), alea(8, 34), alea(1, 4), 0, 0, 7); c.stroke(); } })); rides.wrapS = rides.wrapT = T.RepeatWrapping; rides.repeat.set(6, 5); anime(t => rides.offset.set(t * .012, t * .009));
  const s = new T.Mesh(new T.PlaneGeometry(l0, p0), new T.MeshStandardMaterial({ color: surface, roughness: .12, transparent: true, opacity: .5, bumpMap: rides, bumpScale: 1.4, side: T.DoubleSide, depthWrite: false })); s.rotation.x = -PI / 2; s.position.set(cx, MER, cz); scene.add(s);
  for (const [l, x, z, r] of [[l0, cx, D / 2, 0], ...(x0 > -W / 2 ? [] : [[D, -W / 2, 0, PI / 2]]), [p0, W / 2, cz, PI / 2]]) for (const [h, y, color, opacity] of [[MER, MER / 2, eau, .13], [W * .002, MER, 0xd6f6f4, .55]]) {
    const v = new T.Mesh(new T.PlaneGeometry(l, h), new T.MeshBasicMaterial({ color, transparent: true, opacity, depthWrite: false, side: T.DoubleSide, fog: false })); v.position.set(x, y, z); v.rotation.y = r; scene.add(v); }
  let fait = false; anime(() => { if (fait) return; fait = true; scene.traverse(r => { if (r.name === "rayon") { r.scale.y = MER / (W * .8); r.position.y = MER / 2; } }); });      // les rayons du moteur ne brillent que sous la surface
}
