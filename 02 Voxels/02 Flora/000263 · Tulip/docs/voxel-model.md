# 000263 · Tulip · voxel brief

*Tulipa gesneriana* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#E03A3A` | the red cup-shaped petals |
| `stem` | `#4F9A3A` | the smooth green stem and leaves |
| `inner` | `#F2C230` | the yellow inside of the cup |
| `dark` | `#2E6A3A` | the shaded leaf edges |

Background (not modelled): `#9DE5D6` (aqua): OKLCH lightness 0.87, chroma 0.075, hue 180.0: The aqua is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–22 voxels (target 19) from the real size 0.4 m (height 20–60 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: neat, cheerful and bright; no face: flora has none.
- Pose: Standing with the cup open toward the camera and the two leaves curling away.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, neck, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the stem: a thick block on z = 0 (thicker than real, like a toy) |
| neck | the upper stem under the flower, so the flower can nod |
| head | the flower: a flat disc of petals as one or two blocks, with a centre colour painted flat, turned to the camera |
| wing_l | the leaves: one or two flat slabs from the stem (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. cup-shaped red bloom
2. smooth green stem
3. two broad curving leaves
4. yellow inside
5. upright shape

## Colour map

- `bloom`: the red cup-shaped petals
- `stem`: the smooth green stem and leaves
- `inner`: the yellow inside of the cup
- `dark`: the shaded leaf edges
