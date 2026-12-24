# Second pass: polish your dioramas, then build stand-alone specimens

Same rules as PRODUCTION.md (ponytail mode, science rules, file ownership, image budget, report format). The engine gained a few things since your first pass; you still must not edit `milieux3d.js`, `app.js`, CSS or `contenu.js`.

## New tools

All in `outils-test`, screenshots in `captures/`:
- `node mouv.js <diorama id> <animal>` (or `node mouv.js @<animal> <animal>` for a specimen): films the click move as 8 frames, 0.43 s apart, in one contact sheet `m-<animal>.png`. Use it to judge every move in motion.
- `node spe.js <animal>`: opens a stand-alone specimen and writes `spe-<animal>-1.png` (close-up), `-2` (orbited), `-3` (during its move), `-0` (overview with the scale figure).
- `TAILLE=390x844 node vit.js <id> <animals>` (also works with `spe.js`, `mouv.js`): the same checks at phone size.

New in the decor toolbox `K`:
- `K.mare(x, z, radiusX, radiusZ, colour = 0x1d2a26)`: a pond that reflects the backdrop with gentle moving ripples. Replace any flat grey or brown pond you made with it.
- `K.anime(t => { ... })`: runs every frame with the time in seconds (for decor that must move).
- Tiny animals now get a ring around them in the overview automatically: you do not need to enlarge them.

## Part 1: polish each of your dioramas

1. Run `mouv.js` for every animal and look at the sheet. The move must read clearly, bend the right way, and return to rest without a jump. Fix what does not.
2. Mouths: an animal whose text or move involves its jaws must open and close them properly (teeth hidden when the mouth is closed, a dark mouth interior when open, no see-through gap). Fix the ones flagged in your own report.
3. Ponds and pools: switch to `K.mare`.
4. Anything else you listed under "known flaws" that you can fix in reasonable time (animals that should travel instead of moving in place may use `tour`, or `K.anime`, as long as feet do not slide badly).
5. Phone check: `TAILLE=390x844 node vit.js <id> <animals>`, look at the close-ups, adjust `vue` if an animal is cropped or tiny.

Keep the files where they are. Do not change the look of what already works.

## Part 2: stand-alone specimens

Some species of the game come from a different fossil site than their period's diorama, so they have no 3D model yet. Each gets a model shown alone on a museum plinth in a dark room: no scenery, so no ecosystem claim.

For each animal assigned to you, deliver:
1. `voyage-des-continents/3d/<animal>.glb` (same pipeline as before, real size, at most 1.2 MB).
2. `voyage-des-continents/3d/especes3d/<animal>.js`:

```js
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";
export const pose = {
  large: 26,                    // width of the plinth in units, about 2.2 times the animal's length
  regle: [5, "5 m"],            // scale bar: length in units, label
  echelle: ["humain", 1.75, "1,75 m"],   // or ["main", 18, "18 cm"] for cm-scale animals (units = cm then)
  eau: false,                   // true for swimmers: blue water room; then give p a height and optionally tour
  p: [0, 0, 0], cap: .3,        // optional: position [x, height above floor, z] and heading
  // tour: [radiusX, radiusZ, speed],   // optional swimming or flying loop
};
export const bete = { taille: 1, vue: [.72, .1, .98], bouge(m, t, a) { /* idle + move on click, as in a diorama */ } };
```

`3d/especes3d/trex.js` is a working example (open it with `node spe.js trex`).
3. Sources in `outils-3d/<animal>.py` and `outils-3d/ref/<animal>.png`.

Check each with `node spe.js <animal>` and `node mouv.js @<animal> <animal>`: no error line, 50 images/s or more, screenshots looked at.

Flying and swimming animals: pose them in the air or water (`p` height, `tour` loop, `eau: true` for swimmers) with wings or fins moving. Animals known from partial remains: follow the game's reconstruction image and say in your report what is inferred.

## Report

Per diorama: what you fixed. Per specimen: files, images generated, frame rate, flaws, science doubts.

## Lighter files

Every `.glb` in `voyage-des-continents/3d/` is compressed (about half the size, same look). After exporting a new model from Blender, compress it once:

`npx @gltf-transform/cli meshopt modele.glb modele.glb --level medium`

The game reads both compressed and plain files, so a model that skips this step still works; it is only heavier.
