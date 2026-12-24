# Third pass: a diorama for each fossil site

Read `PRODUCTION.md` and `PRODUCTION-2.md` first: the same rules apply (ponytail mode (full), science rules, sculpting pipeline, decor toolbox, image budget, report format). You must not edit `milieux3d.js`, `app.js`, CSS, `contenu.js`, or any diorama or specimen file that is not assigned to you.

## Why

The teacher asked that every animal shown alone on a plinth be shown instead in a diorama of its own fossil site, next to species that really lived there with it. The research is done: `recherche/sites-1.md` (Cambrian to Jurassic) and `recherche/sites-2.md` (Cretaceous to Quaternary), one section per site. That section is your only source for who lived there, sizes, shapes, plants and what must not appear.

## What you deliver, per site

1. `voyage-des-continents/3d/vitrines/<file id>.js`: same exports as a period diorama (`milieu`, `betes`, `decor`, see `PRODUCTION.md`). The file id is given in your brief: usually the game's site id, sometimes the animal's id.
2. The game animal of the site is already modelled. Reuse it, do not sculpt it again: its `.glb` stays where it is, and you import its moves:
   `import { bete as lystrosaurus } from "../especes3d/lystrosaurus.js";` then `export const betes = { lystrosaurus, ... }`.
   Leave the `especes3d` file in place. Mind the unit: a specimen file may count in centimetres. Pick one unit for the whole diorama and set each animal's `taille` so that every animal is at its true size next to the others.
3. One new `.glb` per neighbour species, in `voyage-des-continents/3d/`, real size, at most 1.2 MB before compression, then compressed:
   `npx @gltf-transform/cli meshopt x.glb x.glb --level medium`.
   Its Blender script goes in `outils-3d/<animal>.py`.
4. Scenery in `voyage-des-continents/3d/decor/<file id>/` (same limits as before). Reuse existing textures when the ground or plants are the same kind (`ls voyage-des-continents/3d/decor`).
5. `recherche/fiches/<file id>.json`: the texts I will merge into the game, since you cannot edit `contenu.js`:

```json
{
  "milieu": "Only if the research contradicts the site description now in the game (GISEMENTS in contenu.js): the corrected French text, two or three short sentences. Otherwise omit.",
  "voisins": {
    "proterosuchus": { "nom": "Proterosuchus", "sci": "Proterosuchus fergusi", "age": "≈ −251 Ma", "taille": "≈ 1,5 m de long", "txt": "Two or three short French sentences for 12 to 15 year olds." }
  }
}
```

   Take the French card from the research file and check it: real minus sign (−), decimal comma, a unit on every number, no exclamation mark, no em dash, nothing that the research marks UNCONFIRMED. The key is the neighbour's id: the same as its `.glb` name and its key in `milieu.animaux`. Until I merge your file, the game shows the id in place of the name: that is expected.

## Science rules for this pass

- A neighbour goes in only if the research gives its presence at this site, its size and its general shape from a source. If the research says "do not model", "UNCONFIRMED" for size or shape, or "weak", leave that species out and say so in your report. Do not replace it with another species on your own.
- If no neighbour at all can be shown honestly, do not build the diorama: the animal keeps its plinth. Report it.
- Plants and ground: only what the research lists for the site. Where it says plants are unknown, show bare ground, rock or water, and no forest. Respect every "must not appear" line (no grass before grass existed, no flowers before flowers, and so on).
- Every animal at true scale. Keep the human or hand figure for scale, as in the other dioramas.
- Colours are supposed, as everywhere in the game: no need to say it again.
- One short line per doubt for the teacher's checklist goes in your report (in French, plain words).

## Checking your work

The site is served at http://localhost:8770 (do not start or stop any server). In `outils-test`:

- `node site.js <file id> <animal> <animal> ...`: overview, a close-up of each animal, the site text, then the round trip through the game animal's card. It must end with `erreurs 0` and about 60 images/s. Screenshots: `captures/site-<file id>-1440-*.png`.
- `TAILLE=390x844 node site.js <file id> <animals>`: the same on a phone.
- `node mouv.js <file id> <animal>`: each animal's click move, as a contact sheet.

Look at every screenshot before you report. Run one Blender and one test at a time: three other agents are working on this computer.

## Report back (short)

Per site: files written; animals built; animals left out and why; credits used; the last line of both `site.js` runs; known flaws; the one-line doubts for the teacher.
