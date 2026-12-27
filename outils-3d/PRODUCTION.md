# Building a 3D diorama ("vitrine") for Le voyage des continents

Work in ponytail mode (full): smallest complete solution, no extra features. You are one of several agents working in parallel. Touch only the files this brief says are yours.

## What exists

- Project: the folder that holds `CLAUDE.md` (French educational game for pupils aged 12 to 15, made by an SVT teacher). Served at http://localhost:8770 (already running, never restart it).
- Game: `voyage-des-continents/index.html`, engine `app.js`, content `contenu.js` (species texts, sizes, ecosystems: read it, never edit it).
- 3D engine: `voyage-des-continents/3d/milieux3d.js` (read-only for you). Two finished dioramas are built into it: `cam` (Cambrian sea, units = cm) and `cr2` (end-Cretaceous forest, units = m). Their decor code (search `if (DECORS[id])`) and `BETES` animations are your worked examples.
- Reference quality: look at `outils-test/captures/cr2-0.png`, `cr2-trex.png`, `cam-0.png`. Match this level.
- Blender 5.3: `/Applications/Blender.app/Contents/MacOS/Blender`. Sculpting tools in `outils-3d` (call it B3D): `sculpte.py`, `sculpte2.py`, `grille.py`, `prep.py` are shared and read-only.

## Your deliverables, per diorama `<id>`

1. One GLB per animal: `voyage-des-continents/3d/<animal>.glb` (animal ids are those of `ESPECES` in contenu.js). At most 1.3 MB each.
2. `voyage-des-continents/3d/vitrines/<id>.js` exporting `milieu`, `betes`, `decor` (format below).
3. Decor images in `voyage-des-continents/3d/decor/<id>/` (webp; backdrop 2048x1152 q80, others at most 1024 px; at most 1.2 MB in total).
4. Sources copied to `damien-redesign/outils-3d/<animal>.py` and `outils-3d/ref/<animal>.png`.

Nothing else. Do not edit `milieux3d.js`, `app.js`, `contenu.js`, CSS, or another agent's files. If you need an engine change, say so in your report.

## Science rules (the teacher will check)

- A diorama shows only the animals listed for you: they come from the same fossil site. Add no other animal.
- Anatomy: read the species text and size in `contenu.js` (`ESPECES[id]`: `taille`, `max` in metres, `txt`) and look at the game's reconstruction `voyage-des-continents/especes/<id>-r.webp` (and `-f.webp`, the fossil). Your model must agree with them. Real size: model length = the species size.
- Scenery must fit the period and place: read `ETAPES[..].ecosysteme` (`climat`, `mer`, `terre`) and the site's `milieu` in `GISEMENTS`. No grass before the Cenozoic, no flowers before the Cretaceous, no anachronistic trees. Plants and non-animal decor only.
- List every doubt (anatomy, colours, plants) in your report so the teacher can check.

## Making an animal

Blender coordinates: x = forward (head at +x), y = left, z = up, in the diorama's units. Models are symmetric: you sculpt the +y half and the tool mirrors it.

Two methods, both produce a rigged GLB plus two preview renders (`B3D/out/<animal>-0.png`, `-1.png`). Always open the previews and compare with the reference before going on.

Run: `cd B3D && /Applications/Blender.app/Contents/MacOS/Blender -b -t 4 -P <animal>.py -- "$PWD" 2>&1 | grep -i "FAIT\|Error\|line [0-9]"` (10 to 20 s). Put your script at `B3D/<animal>.py`.

### Method A: profile plate (best for vertebrates) : `sculpte2.py`

Worked examples: `B3D/trex.py`, `triceratops.py`, `ankylosaurus.py`. Read one fully before starting.

1. Generate ONE anatomical plate with the Creator image tool (load it with ToolSearch `select:mcp__creator-mcp__creator_generate_media,mcp__creator-mcp__creator_download_file`): `kind: "image"`, `aspect_ratio: "16:9"`, `max_px: 2048`, `transparent: true`, unique `name` prefixed with your diorama id. Prompt recipe that works: "<Species>, scientifically accurate modern reconstruction, anatomical plate: strict orthographic left side profile, facing left, no perspective at all. The whole animal fits in the frame, <spine/tail/head posture>. The eye clearly visible. All legs stand square and vertical: the right legs are hidden exactly behind the left legs, so only one front leg and one hind leg are seen, with a gap between them. <skin, colours>. Extremely detailed skin texture, even flat lighting without shadows or highlights, plain background." Then `creator_download_file` gives a URL: `curl -sL -o B3D/ref/<animal>.png <url>`. Look at it. If the anatomy is wrong (extra horns, wrong finger count, wrong posture), regenerate once with a corrected prompt.
2. `python3 B3D/grille.py <animal> <real length>` then `python3 B3D/prep.py <animal>`. Open `B3D/ref/<animal>-g.png`: the plate flipped to face +x with a metric grid (x from the tail tip, z from the ground). Read the body outline off this grid.
3. Write `<animal>.py`: `s=S2(x0,x1,ymax,z0,z1,voxel)` (box around the animal in grid coordinates; voxel about length/450), then volumes:
   - `s.chain([(x,y,z,r[,widthRatio]),...], col=None, k=smoothing, n=interpolation)`: a tube through stations. `tb(x, top, bottom, widthRatio, y=0)` builds a station from the outline's top and bottom at x (widthRatio = body width / body height there).
   - `s.ell(center,(rx,ry,rz),col,k,rot=None,cut=False)`: ellipsoid; `cut=True` carves.
   - `col=None` means "take the skin from the plate"; give an RGB tuple only for parts the plate cannot show (mouth inside, teeth, claws).
   - Limbs: sculpt only the left one at y>0 (mirror is automatic), following the plate.
   - Bones: `s.os(name,(head),(tail),parent,radius,sym=False)`; `sym=True` makes `name_G` and `name_D`. Radius = how far the bone's influence reaches.
   - Eyes: `s.eyes2=[(A(x,y,z),radius)]`.
   - `finit2(s,'<animal>',post,sys.argv[-1]+'/out',...)`: `post(v)` must recentre x so the animal's middle is at 0 (and may rescale). Options: `proj`, `plaques`, `bosse` (bump strength), `rough`.

### Method A2: detailed vertebrate, no plate : `dimetrodon.py`

Sculpted from skeleton photos in one self-contained script: walking pose, procedural folds and scales, real cones for teeth and claws, 2048 px colour. About 1.2 MB after meshopt. Run: `Blender -b -t 4 -P dimetrodon.py -- <outils-3d> <out dir> .0066` (`.0105` = quick draft saved as `brouillon.blend`).

Same method, shared code in `detail_commun.py` (`u` = animal scale, 1 for the 4.6 m Dimetrodon): `eryops.py` (`.0036`, draft `.0052`) and `seymouria.py` (`.00098`, draft `.0015`). Drafts are saved as `<name>.blend`. Under 1 MB each after meshopt. Same code, December 2026: `lystrosaurus.py` (`.0024`, draft `.0028`; 0.9 MB) and `proterosuchus.py` (`.0045`, draft `.0072`; 1.04 MB). Both are sculpted with the mouth open by 0.3 rad, closed by the animation, with `appui: true`. Two-legged dinosaurs share `bipede.py` (head in skull-length units, legs, hands, skin; `Loupe` sculpts the head larger, then shrinks it): `eoraptor.py` (`.0018`; 0.84 MB) and `plateosaurus.py` (`.0140`; 0.9 MB), with `appui: "arriere"` so that only the feet stay planted. `proganochelys.py` (`.0018`; 1.1 MB) also uses `bipede.py` for its head: the shell is a height map built from a scute plan, and the neck is measured through `Loupe`, because plain spheres swell where the head magnification starts. `ceratites.py` follows `paratirolites.py`. `allosaurus.py` (`.0120`, draft `.0145`; 0.99 MB) and `stegosaurus.py` (`.0148`, draft `.0185`; 1.26 MB) use `cou_vrai` in `bipede.py` for that neck measurement; plates are thin height-by-width outlines (`plaque`), painted from the same function. `diplodocus.py` (`.0235`, draft `.032`; 0.76 MB) and `brachiosaurus.py` (`.0285`, draft `.037`; 0.84 MB) use `sauropode.py`: sloping neck tube measured through the magnified head, column feet, nostrils cut where the surface really is, neck bands.

### Method B: hand coloured (invertebrates, simple fish) : `sculpte.py`

Worked examples: `B3D/anomalocaris.py`, `opabinia.py`, `hallucigenia.py`, `pikaia.py`. `s=S(...)`, the same `chain`/`ell` but every volume needs a colour, `s.oeil(pos,r,col)`, bones with `s.os`, a `peau(p,n,c)` function painting patterns and relief from positions and normals, then `finit(s,name,peau,tris,tex,rough,out)`. The decor models `eponge.py` and `rocher.py` are also examples if you need a coral, shell or log as a GLB (list it in `milieu.modeles`).

## The diorama file: `3d/vitrines/<id>.js`

```js
import { X, Y, Z, geste, sin, cos, PI } from "../outils.js";

export const milieu = {
  large: 31, prof: 21,          // width (x) and depth (z) of the base, in units. The visitor looks from +z towards -z
  eau: false,                   // true = underwater look (caustics, particles, light shafts)
  regle: [5, "5 m"],            // scale bar engraved on the base: length in units, label
  brume: [0x7f8a83, .0135],     // fog colour and density (density about 0.42 / large)
  sol: [0xffffff, 0xb9b2a4],    // two ground tints (use near-white ones when `terre` gives a texture)
  cam: { r: 31, az: .02, el: .13, y: 3.2 },   // overview camera: distance, azimuth, elevation (rad), height looked at
  echelle: ["humain", 1.75, "1,75 m", [-10.6, 8.9]],   // scale figure and where it stands [x, z]; for cm scenes: ["main", 18, "18 cm", [x, z]]; optional 5th value = brightness (.65 on white sand). Models: humain.py, main.py
  decor: ["jur/fond", "jur/sol"],   // images loaded from 3d/decor/<name>.webp, available as images["jur/fond"]
  fond: "jur/fond",             // optional painted backdrop (16:9, horizon in the lower third). Without it: a plain procedural backdrop
  terre: "jur/sol", trame: [7, 4.8],   // optional seamless ground texture and its repeat
  modeles: ["rocher"],          // extra GLBs from 3d/ (default: rocher, plus eponge when eau)
  lumiere: { ciel: 0xc4d6de, terre: 0x5b5038, force: .9, contre: 0xffc27a, contreForce: 2.6, spot: 0xffe9c8 },   // all optional
  animaux: {                    // p = [x, height above ground, z]; cap = heading in rad (0 = facing +x); tour = [radiusX, radiusZ, speed] for a swimmer circling
    diplodocus: { p: [-4, 0, -3], cap: .3 },
  },
};

export const betes = {
  diplodocus: { taille: 1,      // model units to diorama units
    vue: [.72, .1, .98],        // close-up camera: angle from the animal's side (rad), elevation (rad), zoom (about 1)
    haut: .06,                  // optional: lift the look-at point by this fraction of the animal's size
    bouge(m, t, a) {            // every frame. m(bone, axis, angle) adds a rotation; t = seconds; a = seconds since the visitor clicked the animal
      const g = geste(a, 3.4);  // 0 to 1 to 0 after a click: use it for the animal's signature move
      m("cou1", Y, .12 * sin(t * .4));   // idle: slow, small, alive
      m("tete", Z, .05 * sin(t * .6) - .2 * g);
    } },
};

export function decor(K) {      // builds plants, rocks, water. K is the toolbox
  const { T, V, W, D, scene, images, lus, haut, place, plante, bouquet, touffe, fougere, buisson, algue, piece, troue, percer, alea, libre, bord, toile, garde, spot } = K;
  place(120, () => { const q = bord(3)(); return q && [q[0], q[1], alea(.6, 1.3)]; }, touffe(11, 1, .3, [.7, 1.15], 1.5), plante(0xbac79a, .05, .7, images["jur/fronde"]));
}
```

Axes in `bouge`: X = roll, Y = turn left/right (yaw), Z = nod up/down (pitch, also jaws and legs swinging forward/back). A positive Z angle lifts the head end of a bone that points forward. Check each move in the screenshots.

Toolbox `K`:
- `haut(x,z)`: ground height. `alea(a,b)`: seeded random. `libre(x,z,r)`: true when the spot is clear of the animals and of the view in front of them. `bord(r, front=.47)()`: a random free `[x,z]` or null.
- `place(n, pick, geometry, material, shadows=true)`: n instances standing on the ground, random heading; `pick(k)` returns `[x, z, scale, heightFactor, sink]` or null to try again.
- `plante(colour, sway, roughness, map)`: leaf material that sways and fades when it blocks the view. With `map` (an image with transparency) it cuts out the leaf shape.
- `bouquet([{o: V(x,y,z), a: azimuth, el: elevation, l: length, w: width, chute: droop, tour: roll, pend: bool}, ...])`: curved ribbons carrying a leaf image (stem at the bottom of the image; `pend: true` when the stem is at the top). `touffe(n, length, width, [elMin, elMax], droop)`: a rosette of n ribbons (ferns, cycads, palms).
- `fougere()`, `buisson()`, `algue()`: untextured plant shapes about 1 unit tall. `piece("rocher")`: `{geometry, material}` of a loaded GLB.
- `troue(material, percer, "roc")`: apply to any opaque material you create so it fades when it blocks the view of the selected animal.
- `images[name]`, `lus[name]`, `scene`, `spot` (main light: `spot.map` can hold a dappled-light canvas), `toile(w,h,draw)` (canvas texture), `garde(x)` (dispose later), `T` (three.js), `V(x,y,z)`.
- cr2's images can be reused by listing them in `decor`: `sol` (forest floor), `ecorce` (conifer bark), `fronde` (fern frond), `feuilles` (broadleaf branch), `palme` (fan palm leaf), `rameau` (dawn redwood branch), `fond-cretace`.

Generating scenery images with Creator (same tool): a backdrop ("Painted backdrop of a natural history museum diorama: <place, period, plants, light>. No animals, no people, no text. Eye level horizon exactly at the lower third, realistic oil painting, deep atmospheric perspective, muted natural colours", 16:9, 2048), seamless ground ("Seamless tileable texture, photographed straight from above: ...", 1:1, 1024), single leaves or branches (`transparent: true`, "botanical specimen seen flat, stem at the bottom centre, even flat light, no shadow"). Convert to webp with PIL. For cut-out leaves, bleed the colour under the edge first as `B3D/decor.py` does, or a pale fringe shows.

Image budget: at most 4 images per animal and 8 per diorama's scenery. Each costs about 2 credits of the user's account: do not waste them. Use unique names prefixed by your diorama id.

## Checking your work

`cd outils-test && node vit.js <id> <animal> [<animal>...]` opens the diorama in a real browser and writes to `outils-test/captures/`: `<id>-0.png` (overview), `<id>-<animal>.png` (close-up), `<id>-<animal>-2.png` (after orbiting), `<id>-<animal>-3.png` (during its move). It prints errors and the frame rate. Required: no `ERR`/`FAIL` line, 50 images/s or more, and you have looked at every screenshot. Fix what looks wrong: animals sunk in or floating above the ground, plants through bodies, empty or cluttered composition, camera too close or too far (`vue`, `cam`), a move that bends the wrong way.

## Report back (short)

For each diorama: files written, animals built, images generated (count), frame rate, what you could not get right, and every science doubt for the teacher.

**Animals made of clean parts (`pieces.py`, December 2026).** For segmented or finned animals, use `pieces.py` instead of `sculpte.py`: every flap, segment, spine and eye is a parametric `Tube` painted straight into its own texture area, so edges stay clean. Worked examples: `anomalocaris.py`, `opabinia.py`, `hallucigenia.py` (soft body, legs with a second bone `patteNb`), `pikaia.py`. Trilobites: `trilos.py` builds head, one overlapping plate per segment, tail and legs from a settings class (`trilobite.py`, `asaphiscus.py`, `asaphus.py`, `isotelus.py`, `calymene.py`: `enroule` gives one hinge per segment plus a hidden lever for rolling up, `plus_t/plus_s/plus_q` add relief to head, segments, tail, `lobules` adds round lobes); `erbenochile.py`: `yeux=None` drops the standard eyes and `ajoute(k)` adds species-only pieces (eye towers with 560 lenses, spines, thorns; `k` holds the builder's local variables); `paladin.py` and `pseudophillipsia.py` use `trilos.py` too; nothing uses the older `trilo_commun.py` any more. Before compressing, bring the normal map to 1024 (`gltf-transform resize --pattern '*_n' --width 1024 --height 1024`): 30 % lighter, no visible change. `orthoceras.py` (cephalopod: shell, head, ten arms), `erbenoceras.py` (coiled shell in several pieces so each keeps a fine texture, mesh rings follow the ribs, body drawn in the aperture frame with `Pose`; same bones as `3d/ammonite.js`), `goniatites.py` and `paratirolites.py` (same, overlapping whorls, the second with a trapezoid section and tubercles; the `corps` pivot was searched so that nothing pierces the shell when the animal withdraws: always check the withdrawn pose) and `echinosphaerites.py` (plated ball; `bas` in `fabrique` sinks the model into the ground). `gogia.py`: upright animal in centimetres, plates from evenly spread points (`semis`, `plaques`), twisted ribbon arms (`Ruban`). Run: `Blender -b -t 4 -P <animal>.py -- <outils-3d> <out> 2048` (1024 = draft, about 8 s), then compress with gltf-transform `meshopt --level medium`. Lobes have a second bone (`lobeNNb_G/_D`) that `nage()` moves with a delay. Two more traps: a `Tube` pinches where its `large` direction is parallel to its path (use `(0,0,1)` for curves lying flat), and a shell folded inward needs a minimum radius. More worked examples: `arandaspis.py` (armoured fish: custom surface class `Peau`), `pentecopterus.py` (jointed legs with spines, overlapping segments).
Giant arthropods: `arthropleura.py` (28 overlapping `Plaque` tergites, shared texture areas, one bone for two leg pairs), `meganeura.py` (see-through wings: material `aile`, `peau` returns a third value, the opacity; `car.js` then sets `depthWrite: false`). A dark star at the end of a rounded `Tube` comes from baked shadow: pass `ombre=lambda u:ss(0,.14,np.minimum(u,1-u))`.

`Nappe` (in `pieces.py`): free surface `f(u,v)` with its own normals, for shells and carapaces (`ceratiocaris.py`, `cyrtodonta.py`, `iowagnathus.py`). Trap: for a bivalve, growth rings must stay nested up to the beak; if a ring crosses the previous one the surface folds and shows black patches.
`epineux.py`: shared pattern for jawed spiny fish (`fanjingshania.py`, `qianodus.py`, reusable for Devonian ones). `Corps` = one skin from mouth lining to tail, the lower jaw turns on the mouth corners; `voile` = fin, `epine` = spine, `oeil`, `rig`. Trap: jaw weights go by `v` (which lip), never by height, or the lips stay glued. `ombre=` in `Animal.piece` lightens baked shade inside a mouth modelled closed.

`cuirasses.py`: large bare or armoured swimmers (`dunkleosteus.py`, `titanichthys.py`, `cladoselache.py`), built on `epineux.py`. `plaques` = side-view polygons painted in order (1 bone, 2 gill cleft, 3 pale jaw bone); sutures, plate thickness and bulge come from their edges. `aile` = fleshy fin, `p_cuir` = skin and bone paint, `longe` = point on the jaw edge for teeth or blades, `pente` = mouth line dropping backwards, `lame` = one-piece bone blade along the jaw, edge given as [(t, height)] (Dunkleosteus). Trap: `s.L` and `s.per` belong to the texture atlas, never reuse those names.

`charnus.py`: flat-headed lobe-finned fishes (`tiktaalik.py`, `laccognathus.py`), built on `cuirasses.py`. `Plat` = body with the head outline seen from above (`contour`) and relief (`bosses`), `cote(x,y)` = point on top of the head, `p_charnu` = skin with overlapping scales (`rond` True round, False diamond), `p_lobe` = fleshy fin, `p_rayons` = fin fan, `queue` + `p_queue` = one-piece tail fin, `dents` = teeth and fangs. Set `epineux.VS=VP` first. Trap: too large a `cav` makes the mouth lining pierce the chin. First limbed vertebrates (`acanthostega.py`, `actinodon.py`, `ichthyostega.py`) use the same file: `patte` = limb with three bones, digits and webbing, `nue=(grains, folds, grooves)` in `p_charnu` = moist skin instead of scales. `appui.py -- model.glb` computes the arm angles that keep the hands on the ground when the trunk rises. Traps: never list in `c.us` a slice already there (a doubled slice draws a pale line); lower `ombre` near the shoulder, or a black patch shows when the arm moves.

`compsognathus.py`: `bipede.py`, fineness `.0019` (draft `.003`), 1 unit = 64 cm, so `taille: 64`. `mesolimulus.py`: `pieces.py` shields; `sans_pli` stops the build if a shield mesh folds over itself. `ichtyosaure.py`: `Tete` + `lame` (thin fin from a 2D outline), fineness `.0037` (draft `.0055`), sculpted with the mouth open by 0.22 rad. `asteroceras.py`: same build as `ceratites.py`, ribs in `cote`, keel in `crete`. `plesiosaurus.py`: `sauropode.py` + `lame`, fineness `.0058` (above `.0062` nothing is exported), head enlarged by `Loupe`, mouth sculpted open by 0.24 rad. `dimorphodon.py`: same build as `rhamphorhynchus.py`, in centimetres (`taille: .01` in the case); prints the smallest gap between teeth, which must stay above 0. `trex.py`: `bipede.py` + `Loupe`, fineness `.0200` (above `.0205` only a draft), mouth sculpted open by 0.3 rad. `triceratops.py`: `bipede.py` without `Loupe`, fineness `.0180` (above `.0190` only a draft), beak open by 0.16 rad; `coll` = saddle-shaped frill, `tete_` gives frill and face their own texture islands (sharing them with the neck behind smears the frill). `iguanodon.py`, `spinosaurus.py`: `bipede.py` + `Loupe`, fineness `.0165` (hands) and `.0215` (above `.0190` / `.0215` only a draft), mouth sculpted open by 0.3 rad; the jaw bones need a wide radius (`.125` to `.155`) or the corner of the mouth stays open when it closes. `carcharodontosaurus.py`: same build, fineness `.0200` (above `.0205` only a draft). `paralititan.py`: `sauropode.py`, fineness `.0340` (above `.0345` only a draft), mouth sculpted open by 0.22 rad, `relief` lowered to `.0009` (rough skin sparkles in low light on such a big animal); keep the blend of `tube` small (`k=.03`) or a ridge appears where it starts. `turrilites.py`: `pieces.py` shell (mesh rows locked on the ribs), body from `cephalopode.py`, the ammonite body to reuse for any other shell; it prints the axes to copy into `3d/especes3d/<animal>.js`. After a rebuild, redo the picture of the card with `reconstitution.py`. `montsechia.py`: leaves as direct mesh with one small shared texture, `1024`.
`ankylosaurus.py`: `bipede.py` + `Loupe`, fineness `.0180` (above `.0190` draft). `rang` places the bony plates from the top view (1184 px = 8 m), `pose` finds the skin and its normal, `plaque` sculpts one; ridges thinner than about 2 voxels leave holes. `parasaurolophus.py`: fineness `.0190` (above `.0195` draft); its `Loupe` follows the slope of the neck (`sens`), so the long crest is enlarged with the head. Small heads: put the `mandibule` bone close to the lower lip and `joue` well above the upper one, or the mouth does not close.
`gorgosaurus.py`: same build as `trex.py` with its own measures, fineness `.0140` (above `.0145` draft). `centrosaurus.py`: same build as `triceratops.py`; `e_` scales the Triceratops body by .70, the frill is `coll` (axis `a_`, rim `RH`, small bones `NO`) and `pc` places the hooks on it; fineness `.0132` (above `.0136` draft). The extra thick lower lip chain closes the mouth and removes the dark flecks that a lip thinner than a voxel leaves.

`quetzalcoatlus.py`: `pieces.py` + `plumes.py`, 1 unit = 10 cm (`ech=.1`), textures 1024 for a draft and 2048 for the final. Sculpted wings open; `repos` gives a second shape (morph target "repos") for the folded membrane, blended in the case by `m.forme(0 to 1)`. The script prints the `REPOS` table to copy into `especes3d/quetzalcoatlus.js`. `alamosaurus.py`: same build as `paralititan.py`, fineness `.0340` (above `.0345` draft), mouth sculpted open by 0.22 rad, bony plates in `PL`. `mosasaures.py`: shared build for mosasaurs (body, paddles, tail fluke, head, bones, skin), fed by the measures in `mosasaure.py` (fineness `.0125`, draft above `.0130`, mouth sculpted open by 0.30 rad) and `plioplatecarpus.py` (`.0063`, draft above `.0066`, 0.28 rad). `allopleuron.py`: `bipede.py` + `Loupe`, flippers from `mosasaures.lame`, fineness `.0044` (above `.0060` draft), beak sculpted open by 0.28 rad; `dessin` draws the bones seen under the skin (keel plate, ribs, rim). `hoploscaphites.py`: `pieces.py` + `cephalopode.py`, shell given by its outer and inner edges (`spire` for the coil, `LG` for the hooked chamber); `courbe` in `ammonite.js` bends head and arms when the chamber is hooked. `protoceratops.py`: `bipede.py`, fineness `.0038` (above `.0050` draft), frill `coll` from `centrosaurus.py` without rim bones. `velociraptor.py`: `pieces.py` + `plumes.py` in centimetres, `ech=.0095`, textures 1024 draft and 2048 final; arm table in `out/velociraptor.json`, copied into `OUVRE`; `PAS` = leg angles for the walking stance. Trap: all copies of a model feather share the baked shadow of one copy, so keep `ombre` low (.30) or whole patches turn black. `pinacosaurus.py`: sculpted in the units of `ankylosaurus.py` (8 units = 5 m), reduced by `post`; fineness `.0172` (above `.0175` draft); plates listed as (x, angle from the back, length, width, height, spike). `uintatherium.py`: `bipede.py` for a mammal, metres reduced by `E=.95`, fineness `.0069` (above `.0070` draft); `ecaille=1e-4` removes the scales; canines are cones on bone `tete`, so they do not move with the lower jaw. `orohippus.py`: `bipede.py` without `peau`, sculpted 1.47 units high then reduced by `E=.204`, fineness `.0072` (above `.0080` draft); mouth sculpted closed; `meche` paints and carves the fur along the hair direction of each body part. `gastornis.py`: `pieces.py` + `plumes.py` in centimetres (`ech=.01`), textures 1024 draft and 2048 final; `creux` marks the hollow between back and neck, covered with shorter feathers. `mammifere.py`: shared by furry mammals (`oreille`, `reperes_`, `meches`, `plis`), used with `bipede.py`. `coryphodon.py` (`E=.72`, final fineness `.0068`) and `daeodon.py` (`E=1.161`, final `.0062`): mouth sculpted open by `an` (.16 and .22 rad), the vitrine closes it with the same angle; bone `levre` keeps the front of the lower lip on the jaw; `uvang` in `finit` is lowered when a very curved part folds over itself in the texture (sharp-edged spots). `moropus.py` (fineness `.0064`) and `menoceras.py` (`.0068`, both draft above `.0070`): `mammifere.py`, mouth sculpted open by 0.10 rad and closed by the jaw bone in the case; for plant eaters, the `joue` chains close the back of the mouth so that the slit stops before the eye. The head frame of Menoceras is lowered to the lip line. `parahippus.py` (`E=.77`, final `.0060`) and `oxydactylus.py` (`E=.98`, final `.0062`): same recipe; the corner of the mouth is moved forward by lengthening the `joue` chains and the `jo` mask together; `p.JO` is a distance to the nearest joint, always wrap it in `ss(2.6,1.2,p.JO)`. `megalodon.py` (final `.0145`, draft above `.0200`) and `squalodon.py` (final `.0045`, draft above `.0052`): fins with `lame` from `mosasaures.py`, own tooth shape by replacing `detail_commun.cone`; the shark mouth is an arc under the snout, not `Tete`. Mouth sculpted open by about 0.3 rad, closed by the jaw bone in the case. Megalodon needs `uvang=.70`, otherwise red spots appear on the lower lip. A hidden browser pane runs at 4 frames per second and triggers the slow-device fallback: show the pane before testing. `primates.py`: shared tool for apes and monkeys (limbs folded with `ik`, hands and feet with `main_`, forward-looking eyes, ears, fur tufts sculpted before `finit` with `touffes` so that the outline is furry). `ardi.py` and `kuseracolobus.py`: final `.0020`, draft above `.0026`; the bumpy fur needs `uvang=1.20`, otherwise the texture breaks into thousands of islands and covers only 11 % of the image. `finit` (detail_commun.py) now binds a vertex only to bones of its own body part (`voisins`): before, a thumb next to the thigh was half tied to it and stretched into a spike when the arm rose.

`plumes.py`: feathers, fuzz and long heads (`archaeopteryx.py`, `rhamphorhynchus.py`). `Plume` = one feather, `barbes` = its texture, `couvre` = a coat of small feathers over a `Tube`; model feathers are painted once (`cache`) and reused. `poils` + `mat='poil'` = fuzz tufts, cut out by opacity. `rot` = fold to spread rotations, written to `out/archaeopteryx.json` and copied into the species file (`OUVRE`). `Crane` = head from a measured profile (`T` top, `B` half width, `M` jaw), `oeil` = eye and lids. `mat='membrane'` = thin skin that lets light through. Units are centimetres, so call `fabrique(..., pas=8.)`. Trap: paint the skin under a coat in the colour of the coat, or its edge looks like a checkerboard.
