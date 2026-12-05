# Voxel Isometric · key prompt (write an item's `model.py`)

**How to use:** open a new chat (Claude Sonnet, high effort), attach **this file** and **one item's
`docs/voxel-model.md`** (the brief), and send them with no other message (or just "go"). The answer is one Python
file. Save it as `02 Voxels/<category folder>/<code> · <Name>/blender/model.py`, then build and look at it:
double-click `voxel.bat` → `B` (build) → `L` (LOW previews), or `python _system/studio/scripts/vf.py preview <code>`. If
something looks wrong, paste the preview sheet and the problem back into the same chat and ask for a corrected file.

The same file serves every kind of object in the library (fauna, flora, and whatever is added later). **The brief says
which kind it is**; this file has one part per kind. You never have to edit this file between objects.

---

## 0 · Which kind of object is it? (read this first)

Open the brief. Its third line says `Category: <key>`, and its title block names the object. Find the key here:

| `Category:` | Object | Apply |
|---|---|---|
| `fauna` | an animal | **Part A** (always) + **Part B** |
| `flora` | a plant, tree, flower, fungus | **Part A** (always) + **Part C** |
| anything else | a new kind of object (a building, a vehicle, a food, a gem ...) | **Part A** (always) + **Part D** + the brief's own section **Rules for this object** |

- Part A is the same for every object: the API, the orientation, the hard rules, the look and the file format.
- A category part (B, C, D) only adds to Part A: how that kind of object is named, posed and given life. Where a
  category part and Part A disagree, the category part wins for that object. Where the brief's **Rules for this object**
  disagree with this file, the brief wins.
- If the brief has no `Category:` line, or its key is not in the table and it has no **Rules for this object**, do not
  guess: answer with one line saying what is missing, and nothing else.
- The words "body", "head", "legs" and "face" below are the engine's section names. They are borrowed for every kind of
  object (a tree's trunk is a `body`, a flower's bloom is a `head`); Part C and Part D say how.

---

# Part A · every object

## A1 · Your task

You are a voxel artist writing code. Read the attached **voxel brief** (`voxel-model.md`) and write the file
`model.py` that builds that object on a voxel grid. Your file is run by a fixed engine that turns each part into
sharp-edged matte blocks in flat solid colours (a **bulky blocky-toy** look: the object assembled from a few big
sections, turned a little at their joints, like a mob in a block-building game) and renders it from a true-isometric
camera in Blender. You only place voxels and joints. Do not import Blender, do not set colours as RGB (the palette's hex
colours are named by their keys), do not add lights, cameras or anything else.

**Answer with exactly one fenced ```python code block** containing the whole file, and nothing after it. Before
the block you may write at most three short lines (for example, what you simplified). No other prose.

## A2 · The grid (the only API you have)

`build(g)` receives `g`, an empty grid. A voxel is an integer cell `(x, y, z)` filling `[x, x+1] × [y, y+1] × [z, z+1]`
(one voxel = 0.1 m; you never need metres). Build every part **in place, standing straight** (the rest pose); then
turn sections at their joints to pose the object.

| Call | Does |
|---|---|
| `g.box((x0, y0, z0), (x1, y1, z1), colour, part="body")` | fills every voxel of the box between the two corners, **both corners included**, in that part's own layer |
| `g.paint((x0, y0, z0), (x1, y1, z1), colour, part=None, only=None, of=None)` | recolours voxels **already there** inside the box (`only="fur"` limits it to one colour key, `of="head"` to one part); `part` moves them to another part |
| `g.carve((x0, y0, z0), (x1, y1, z1))` | removes every voxel inside the box |
| `g.set(x, y, z, colour, part="body")` | one voxel |
| `g.plate((x0, y0, z0), (x1, y1, z1), colour, part, keep=None)` | a flat surface. **Switched off for now** (owner, 2026-11-16: "disable flat pixel for now"): `vf.py check` refuses it; build every part from whole voxels |
| `g.joint(part, pivot=(x, y, z), rotate=(rx, ry, rz), parent=None)` | turns a whole part about its hinge `pivot` (halves allowed: a hinge sits on a face) by degrees, after its `parent`'s turn (a part that sits on a turned part follows it). Every part that sits on a turned part needs a `parent` |
| `g.mirror()` | copies every voxel with `y < 0` to `-y`; parts named `..._l` or `..._?l` (`ear_l`, `leg_fl`, `arm_l`) become `..._r` with their joints mirrored. Call it once after the left side; joints set **after** it override (an asymmetric pose) |
| `g.ellipsoid(...)` | not used in this style |

**Every part is its own layer of voxels.** Blocks of different parts may overlap and simply stack: an ear set into
the head, a leg into the body. A box never cuts a hole in another part, so a section that turns never leaves a gap in
its neighbour; just build each section whole. Within one part, later calls overwrite earlier ones. `colour` is always a
**palette key** from the brief's palette table (for example `"fur"`), never a colour name or hex. `part` names the
Blender object the voxel lands in.

**Rotation signs** (`rotate=(rx, ry, rz)`, degrees, applied X then Y then Z):
- `rx` roll about the length axis: **+ tips the top towards −Y** (the camera side; a left ear tips out); a hanging
  part's lower end swings towards +Y (so a left flipper held out from the body is **−**).
- `ry` pitch: **+ puts a +X end down** (nose down, beak bent down) and a −X end up (a raised tail is **+**); a hanging
  leg's foot goes back with **+** and forward with **−**.
- `rz` yaw: + turns +X towards +Y (away from the camera); **− turns the front towards the camera**.
- Mirrored joints flip `rx` and `rz` (a left ear at `rx=+15` gives a right ear at `rx=−15`: both tip outwards).

## A3 · Orientation (fixed for the whole library)

- **+X is the front**: where the head points, the side the face or main feature looks at. The back is at low X.
- **The column y = 0 is the centre line.** −Y is the object's **left** side, +Y its right. Widths are odd and
  symmetric (y from −h to +h). As a coordinate the centre plane is **y = 0.5** (the middle of that column): a centred
  hinge has pivot y = 0.5.
- **+Z is up. The object stands on z = 0** in the rest pose (nothing below z = 0); after posing, the engine sets the
  lowest point back on the ground.
- The camera looks from the front-left and above (true isometric): it sees the **+X face** (the front), the **−Y face**
  (the left side) and the **top**. Put eyes, markings and the features the brief lists where they show from there.

## A4 · Hard rules (the engine refuses the model otherwise)

1. **Budget:** the posed longest side (in X, Y or Z) is inside the range the brief's **Size** line gives. It comes from
   the object's real size: bigger things get more voxels (a fox about 29, a lion about 42, a giraffe about 53).
2. **Ground:** in the rest pose the lowest voxel is at **z = 0** and every foot, root or base touches it.
3. **One piece in the rest pose:** every voxel must touch the main body through faces (not just edges or corners). No
   floating eyes, ears, spots, leaves or tips.
4. **Palette keys only:** use exactly the keys of the brief's palette table, and use **every** key at least once.
5. **Parts:** one part per section a toy would have as its own piece; split them so they can turn, never in the
   middle of a colour patch. Details painted on a part (eyes, mouths, spots, a flower's centre) are not parts.
   **Use only the section names of your category part** (B, C or D): the animation rig finds the sections by name, the
   loops draw every limb behind the body and every other section over it, and `vf.py check` rejects any other name
   (`vf_standards.SECTION_STEMS`). A new kind of section is added to the standards (and the motion library) first,
   never invented in one model.
6. **Joints:** a pivot touches its part (within a voxel and a half of it); at most **40°** on any axis (subtle,
   believable turns, not contortions). A section that turns should overlap its parent; where it only touches it, the
   engine sinks it one voxel into the parent near its hinge (`Grid.anchor()`), so build necks, tails and stems growing
   out of the body, not standing on it.
7. **Symmetry:** build the left side (y ≤ 0) and the centre column, call `g.mirror()` once, then add the asymmetric
   pose joints and one-sided details.

## A5 · The look: bulky blocky toy

The library's look (owner, 2026-11-16) is the **bulky blocky-mob** style of block-building games: the object
assembled from a few big rectangular sections, turned a little at their joints so it looks alive. Make it our own from
the brief; never copy a particular game's creature or item.

- **Bulky sections.** One big box for the main mass (wide: about half its length or more); every other section a big
  box too. A second box only for a real feature. **No `ellipsoid`, no stair-stepped curves**: flat faces, sharp
  corners. Exaggerate the brief's features like a toy.
- **Colour in clean shapes** with `paint` after the boxes: bib, socks, mask, patches, rings, stripes. Flat solid
  colours only: never scattered voxels, speckles, noise or shading made with colour.
- **Painted flat, never standing out** (owner, 2026-11-16: "dont extrude the mouth and eyebrow ... they should flat"):
  eyes, brows, mouths and every other detail on a face are colours on the front voxels of a part, flush with the
  surface, never plates or blocks standing out.
- **The 3–5 recognisable features** in the brief matter most; make each one big enough to read at thumbnail size.
- Do not add a base, ground, plinth, food, text or anything that is not the object itself.

## A6 · File format

```python
"""<code> · <Common name> (<Scientific or technical name>) · voxel model, bulky blocky-toy style.
Built from docs/voxel-model.md. Category: <key>. Palette keys: <keys>. Size: <L> x <W> x <H> voxels.
Personality: <...>. Pose: <...>. Expression: <...>."""


def build(g):
    # one short comment per part, in the order: body, limbs, stem or neck, head, details, tail
    ...
    g.mirror()
    # asymmetric pose joints and one-sided details after the mirror
```

Plain Python 3, no imports (you may use `range` and simple loops), no randomness, no file or network access, no
`print`. Only `def build(g):` at top level (helper functions inside it are fine).

## A7 · Worked example (the format only: a generic creature, not an object of the library)

```python
"""Selftest creature · voxel model (format example).
Palette keys: fur, belly, dark."""


def build(g):
    # body: one big bulky box, pale belly
    g.box((0, -4, 5), (14, 4, 12), "fur", part="body")
    g.paint((2, -4, 5), (12, 4, 5), "belly", of="body")
    # legs: 3 x 3 pillars hinged under the body, dark paws
    for name, x in (("leg_hl", 1), ("leg_fl", 10)):
        g.box((x, -4, 0), (x + 2, -2, 4), "fur", part=name)
        g.box((x, -4, 0), (x + 2, -2, 0), "dark", part=name)
        g.joint(name, pivot=(x + 1.5, -3, 5), parent="body")
    # head: a big box on the front of the body, turned to the camera
    g.box((14, -5, 9), (21, 5, 17), "fur", part="head")
    g.joint("head", pivot=(15, 0.5, 12), rotate=(4, 4, -14), parent="body")
    # face, painted flat on the front of the head: a light eye with the dark pupil to the inside, a dark brow
    # stepping down towards the middle (a determined look)
    g.box((21, -4, 13), (21, -4, 14), "belly", part="head")
    g.box((21, -3, 13), (21, -3, 14), "dark", part="head")
    g.box((21, -5, 16), (21, -4, 16), "dark", part="head")
    g.box((21, -3, 15), (21, -2, 15), "dark", part="head")
    # snout: a box on the face, the dark nose on its top front edge, a small smile painted under it
    g.box((22, -2, 9), (24, 2, 12), "belly", part="snout")
    g.paint((24, -1, 12), (24, 1, 12), "dark", of="snout")
    g.set(24, -2, 10, "dark", part="snout")
    g.box((24, -1, 9), (24, 0, 9), "dark", part="snout")
    g.joint("snout", pivot=(22, 0.5, 10.5), parent="head")
    # ears: small blocks on top of the head, tipped outwards
    g.box((17, -5, 18), (17, -3, 20), "fur", part="ear_l")
    g.joint("ear_l", pivot=(17, -4, 18), rotate=(18, 0, 0), parent="head")
    # tail: one block raised from its root
    g.box((-4, -1, 10), (-1, 1, 12), "fur", part="tail")
    g.box((-5, -1, 10), (-5, 1, 12), "belly", part="tail")
    g.joint("tail", pivot=(0, 0.5, 11), rotate=(0, 25, 0), parent="body")
    g.mirror()
    # an asymmetric step: the front-left leg forward, the hind-left back (set after the mirror)
    g.joint("leg_fl", pivot=(11.5, -3, 5), rotate=(0, -18, 0), parent="body")
    g.joint("leg_hl", pivot=(2.5, -3, 5), rotate=(0, 14, 0), parent="body")
```

## A8 · Self-check before you answer (do it, silently)

1. In the rest pose the lowest z is 0 and every foot, root or base reaches it; nothing is below 0.
2. The posed longest side is inside the brief's size range.
3. Every voxel connects to the main body through faces (eyes, ears, tips, spots, leaves overlap their part).
4. Every palette key is used; no other colour names appear.
5. Front at +X, left side at −Y, `g.mirror()` called once; the parts are named only from your category part.
6. The 3–5 features of the brief are each clearly visible from the front-left above.
7. Bulky blocky toy: one box per section (no `ellipsoid`, no stair-stepped curves), each section built whole (sections
   stack, no holes), details painted flat, flat colour shapes.
8. Posed: every turned part has a pivot on it, a `parent` if it sits on another turned part, and turns under 40°;
   the pose matches the brief's personality; `g.mirror()` comes before the asymmetric joints.
9. Your category part's own checklist (B8, C7 or D5) is satisfied.

---

# Part B · fauna (`Category: fauna`)

An animal. Everything below adds to Part A.

## B1 · Section names

Use exactly these (stems from `vf_standards.SECTION_STEMS`; the suffixes are yours): `body`, `head`, `snout` / `muzzle` /
`beak` / `jaw` / `nose`, `neck`, `tail` (+ `tail_tip`), `trunk_1`…, `leg_fl`, `leg_hl` (front and hind left), `shin_fl`,
`leg_l` for a two-legged animal, `foot_l`, `arm_l`, `ear_l`, `horn_l`, `wing_l`, `flipper_l`, `flipper_hl`, `gill_l`,
`tusk_l`, `tongue`, `torso`, `mane`, `flukes`. The rig finds the legs, ears, tails and wings by name to make them walk,
flick and flap, and the loops draw every limb (`leg_*`, `shin_*`, `foot_*`, `flipper_*`, `arm_*`) behind the body and every
other section over it. Any other name (`paw_fl`, `thigh_l`, `hoof_fl`) fails `vf.py check`: a paw or hoof is the end of
its leg or foot, not a part of its own. Eyes, brows and mouths are not parts: they are painted on the head or snout.

## B2 · An animal, posed, with an expression

- **Knees for long legs:** a leg longer than about 8 voxels is two sections, the upper leg (`leg_fl`) and the shin
  (`shin_fl`, parent the leg) hinged at the knee, so a lifted or striding leg can fold. Bird legs (`leg_l` + `shin_l`
  + `foot_l`) and frog legs (`leg_hl` for the thigh + `shin_hl` for the shank and foot) are two parts as well.
- **Stand on four feet:** a four-legged animal stands on all four feet, never sits (owner, 2026-11-17), so it can
  walk; show its character with the head, ears, tail and a stride instead. A big head goes high on the front of the
  body, or it hides the front legs.
- **Long bodies in two sections:** a heavy, long body can be the lower body (`body`, the hindquarters) and the upper
  body (`torso`, the shoulders, parent `body`, hinged at the waist) with the front legs and the head on the torso.
- **Bulky sections:** body = one big box; head = one big box, often as wide as the body or wider; legs = thick pillars
  (3 × 3 for most mammals, 4 × 4 or 5 × 5 for heavy ones, 1 × 1 for long bird legs); tail = one or two blocks; ears =
  small blocks. A second box only for a real feature (a bear's hips, a mane block, a giraffe's shoulder step).
- **A lively pose, looking at the camera** (owner, 2026-11-21: "make it more dynamic", then "make it look at camera
  except for the static basic pose"): the body in motion, a real stride (the diagonal legs 14–22° forward and back,
  a knee folding) or one paw lifted, the tail raised or curled (two blocks), the ears asymmetric, wings or flippers
  held out; the head turned to the camera (yaw `rz` about −14; a neck, mane or torso under it stays straight), roll
  `rx` at most ±5 (never tilted hard), pitch `ry` for the mood (nose down to sniff or stalk, up to look or call).
  Every animal, birds included; every one gets its own pose; keep each turn under 40°.
- **Size:** the brief's Size line gives the budget from the animal's real size: a fox about 29 voxels, a lion about 42,
  a giraffe about 53.

## B3 · An expression, painted flat on the face

Eyes, brows and mouths are colours on the front voxels of the head and snout (`g.set` / `g.box` into the `head` part):

- **eyes:** a white eye with the pupil on the inner side (towards the nose), one voxel wide and two tall, as on a
  character in a block game; or a dark eye with a light glint; sleepy or smug eyes are a dark (or light) line, stepped
  one voxel down at one end for a curve.
- **brows:** a darker strip one row above the eyes; its shape is the mood: stepping down towards the middle =
  determined or sly; stepping up towards the middle = curious or worried; level = calm; one brow higher = sly.
- **mouth:** dark voxels on the front of the snout: a U smile (corners one voxel higher), a lopsided line (a smirk),
  one dark voxel (surprised). The nose is a dark row on the snout's top front edge.

## B4 · Short-legged hoppers and leapers

Rabbits, frogs (owner 2026-11-21, after the block-game rabbit): the body is one block; each hind thigh is a slab two
voxels wide on the flank, one voxel inside the body and one showing on its side, its hinge inside the body (`leg_hl`);
the lower leg and long foot (`shin_hl`) hinge at the knee or heel; a frog's hind leg is two flat boards hinged like a
clapperboard. Front legs start beside the chest (on the flank); a frog's arm is one piece (no elbow). Small leapers on
four feet (tarsier, squirrel) are built the same way; the kangaroo stands upright in two sections: a big lower `body`
with the thighs on its flanks and the thick `tail` to the ground, and a smaller upper `torso` carrying the forepaws and
the head.

## B5 · Other body plans

Name the sections so the motion library drives them:

- Knuckle-walkers and crawlers (gorilla, orangutan, sloth): the arms are the front legs, `leg_fl` + `shin_fl` (the
  elbow), so the walk moves them; high shoulders are a `torso` on the hips (`body`).
- Birds that walk (cassowary, secretarybird, shoebill, peafowl, kiwi): `leg_l` + `shin_l` + `foot_l` like the
  flamingo; perching birds `leg_l` + `foot_l`; folded wings are `wing_l` slabs on the flanks, a crest is part of the
  `head`.
- Snakes: the coil is the `body`, the reared upper body with its hood the `neck`, then `head` and `tongue`; the rest
  trails as `tail` + `tail_tip`.
- Whales, dolphins, sharks and fish: `body`, `head`, `flipper_l` (pectoral fins), then `tail` → `tail_tip` → `flukes` (a
  shark's crescent tail and a manatee's paddle are `flukes` too); a dorsal fin is part of the body. Fish and sharks (a
  vertical tail): `animal.json → motion.options.tail_side: 1`, so the tail sweeps from side to side.
- Spread wings (butterflies, moths, rays): one flat `wing_l` per side, laid out sideways; antennae and a ray's
  cephalic fins are `horn_l`.
- Octopuses: the mantle and the crown of the arms are the `body`; the eight arms are `leg_fl`, `leg_hl`, `foot_l` and
  `arm_l` (each with its `_r`), so the walk moves four and the idle lifts the raised pair.
- Six legs (beetles): `leg_fl`, `leg_hl` and the middle pair `arm_l`; the pronotum is the `torso`, a thoracic horn
  `horn` and a head horn `jaw` (it opens and closes like a pincer).
- Lizards and salamanders: a `sprawler` (stubby legs out from the flanks, swept about the vertical) or a walker on
  bowed legs; a forked `tongue` flicks in the idle.
- L-shaped hind legs (a thigh and a long foot or a folded lower leg) are a clapperboard in the hop and the walk: build
  them as two boards, `leg_hl` and `shin_hl`, at an angle; the motion finds the hinge from their shape.
- A detail on one side only (a narwhal's tusk, an octopus's siphon) is added after `g.mirror()`. Every part must touch
  the body in the rest pose: arms, tongues and antennae included.

## B8 · Fauna checklist

Every foot reaches z = 0 and the animal stands on all of them; the head is turned to the camera (yaw about −14); the
expression is painted flat on the front of the head and snout; the legs are thick pillars with knees where they are
long; every section name is in B1.

---

# Part C · flora (`Category: flora`)

A plant: a tree, a cactus, a flower, a shrub, a mushroom. Everything below adds to Part A.

**State of the engine (2026-12-05):** flora uses the same engine as the fauna, with the same section stems. The stems
are borrowed (below); the motion is the gentle `sitter` idle, a sway. A section list of its own (`stem`, `leaf`,
`petal`, `root`) and a swaying motion come with the standards' next version (`_system/log/PLAN.md`); until then use the
names in C1 and the brief will say the same.

## C1 · Section names (the plant's parts, in the engine's words)

| The plant's part | Section name | Notes |
|---|---|---|
| the trunk, the main stem, the cap of a mushroom's stalk | `body` | one big block standing on z = 0; it carries everything else |
| a stem or trunk in stacked segments that can bend | `trunk_1`, `trunk_2` … | each a block, parent the one below |
| a thin stem under a flower or fruit | `neck` | parent `body` |
| the flower, the fruit, the crown, the mushroom cap | `head` | parent `body` (or `neck`) |
| branches, arms, pads, big leaves growing from the side | `arm_l` (+ `arm_r` by `g.mirror()`) | limbs: drawn behind the trunk; one section per branch, parent `body` |
| spread broad leaves | `wing_l` | one flat slab per side, parent `body` |
| a hanging vine, a drooping leaf | `tail` (+ `tail_tip`) | parent `body` |
| a tuft or a mane of foliage | `mane` | parent `head` or `body` |

Roots, pots, soil and ground are not modelled: the base of the `body` stands on z = 0 and the engine adds the ground.

## C2 · How to build a plant

- **A strong silhouette:** a plant is read by its outline from far away. Build the one big shape (the trunk, the
  stalk, the rosette) first, then the two or three features of the brief (arms, a crown, a flower) as big separate
  blocks. Flat faces and sharp corners, like everything else.
- **Layers, not leaves one by one:** a crown of leaves is one or two big blocks (a stepped pyramid of two or three
  boxes at most), never hundreds of single voxels. Fruits, flowers and berries are single colour patches on a block.
- **Colour:** two greens at most for the body (a light and a dark band), plus the features' colours; painted stripes,
  ribs or rings follow the plant's real pattern, in flat shapes.
- **Pose:** a plant has no stride. Give it a character: a lean (the `body` is the root and does not turn, so lean
  through `trunk_1` / `trunk_2` or the `neck`), one branch higher than the other, a flower turned to the camera (yaw
  `rz` about −14 on the `head`), leaves held out. Every turn under 40°, most under 15°.
- **No face.** Flora has no eyes, brows or mouth (owner, 2026-12-05): its character comes from its silhouette, its colours and
  its pose. Do not paint a face, whatever the brief's palette or Part B says.
- **Size:** the brief's Size line gives the budget from the plant's real size, as for animals.

## C7 · Flora checklist

No face; the base touches z = 0 on one block; every section is named from C1; the 3–5 features of the brief read at thumbnail
size; no pot, soil or ground; no scattered single-voxel leaves; every part touches the trunk through faces.

---

# Part D · any other object (`Category: <something else>`)

A building, a vehicle, a food, a gem, a tool: whatever the next category is. Everything below adds to Part A.

1. **Read the brief's section "Rules for this object".** It lists what the engine needs to know about this kind of
   object: the section names to use (they must be in `vf_standards.SECTION_STEMS`, or the brief says that the standards
   are extended first), the pose, the face (if any), the size budget and the checklist. Those rules win over this file.
2. **Borrow the engine's section names** the way Part C does, if the brief gives no names of its own: the main mass
   `body`, a stacked tower `trunk_1`, `trunk_2` …, a top feature `head`, side parts `arm_l` (limbs, drawn behind the
   body), flat spread parts `wing_l`, hanging parts `tail`.
3. **Stay in the look:** bulky blocks, flat solid colours, sharp corners, details painted flat, a lively pose within 40°,
   standing on z = 0, nothing that is not the object.
4. **Stop and ask** (one line, no code) if the brief gives neither a known category nor its own rules.
5. **Checklist:** the base touches z = 0; every section is named as the brief says; every part touches the main body
   through faces; the 3–5 features of the brief read at thumbnail size.

*To add a category to the library:* add it to `_system/data/categories.json`, make its folder in `02 Voxels/`, add a row
to the table in section 0 and a part like C or D to this file, and give its briefs a `Category:` line. The steps are in
`02 Voxels/README.md`.
