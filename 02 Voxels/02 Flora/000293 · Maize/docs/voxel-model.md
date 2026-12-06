# 000293 · Maize · voxel brief

*Zea mays* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `stalk` | `#5AAA3A` | the thick green stalk and leaves |
| `ear` | `#F2C82A` | the golden corn kernels |
| `husk` | `#8AC25A` | the pale green husks |
| `silk` | `#C9824A` | the brown silk |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the stalk colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 34–46 voxels (target 40) from the real size 2.5 m (height 2–3 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: tall, golden and steady; no face: flora has none.
- Pose: Standing tall with one husk peeled to show the golden ear, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, trunk_1, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the stalk: a slim tall block on z = 0 with node rings painted |
| trunk_1 | the upper stalk, so it can lean |
| head | the ear, the plume, the flower head or the fruit |
| wing_l | long leaves as flat slabs arching out from the stalk (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. tall thick stalk
2. long arching leaves
3. feathery tassel on top
4. ears wrapped in husks
5. golden kernels

## Colour map

- `stalk`: the thick green stalk and leaves
- `ear`: the golden corn kernels
- `husk`: the pale green husks
- `silk`: the brown silk
