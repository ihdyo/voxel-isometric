# 000295 · Banana Plant · voxel brief

*Musa acuminata* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#4DAA4A` | the huge paddle-shaped leaves |
| `stem` | `#7AB05A` | the thick green false trunk |
| `banana` | `#F2D030` | the yellow bananas |
| `bud` | `#8A2A5A` | the purple flower bud |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 45–56 voxels (target 53) from the real size 5.0 m (height 3–8 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: lush, droopy and sunny; no face: flora has none.
- Pose: Standing tall with the bunch of bananas hanging under the purple bud, tipped toward the camera.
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

1. huge paddle-shaped leaves
2. thick smooth false trunk
3. hanging bunch of bananas
4. purple flower bud
5. tall shape

## Colour map

- `leaf`: the huge paddle-shaped leaves
- `stem`: the thick green false trunk
- `banana`: the yellow bananas
- `bud`: the purple flower bud
