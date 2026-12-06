# 000259 · Round-leaved Sundew · voxel brief

*Drosera rotundifolia* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#9AB84A` | the round green-yellow leaves |
| `hair` | `#D8362A` | the red sticky hairs |
| `drop` | `#F5F0E0` | the shiny sticky drops |
| `bloom` | `#F7F4EC` | the tiny white flowers |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–18 voxels (target 16) from the real size 0.1 m (height 5–25 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: sparkly, sticky and sly; no face: flora has none.
- Pose: Sitting as a flat rosette with the dewy hairs raised, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, neck, head, wing_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the base: a short thick block on z = 0 |
| neck | the stem or the pitcher's tube |
| head | the trap, the pitcher or the flower: a hinged block with the teeth or the rim painted flat |
| wing_l | leaves as flat slabs (mirror to `wing_r`) |

## Recognisable features (in order of importance)

1. round leaves covered in red hairs
2. shiny sticky drops
3. flat rosette
4. thin flower stalk
5. tiny white flowers

## Colour map

- `leaf`: the round green-yellow leaves
- `hair`: the red sticky hairs
- `drop`: the shiny sticky drops
- `bloom`: the tiny white flowers
