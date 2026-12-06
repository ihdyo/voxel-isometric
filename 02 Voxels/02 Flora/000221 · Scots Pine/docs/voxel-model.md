# 000221 · Scots Pine · voxel brief

*Pinus sylvestris* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#3E7A4A` | the blue-green needle clusters |
| `bark` | `#C9703A` | the orange upper trunk |
| `trunk` | `#6A5A4E` | the grey scaly lower trunk |
| `cone` | `#9A7A4A` | the small brown cones |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 25.0 m (height 20–35 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: hardy, lean and sunny; no face: flora has none.
- Pose: Standing tall with the orange upper trunk lit and the crown tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, trunk_1, trunk_2, trunk_3, head.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the trunk base: a thick block on z = 0, with the lowest, widest tier of branches around it |
| trunk_1, trunk_2, trunk_3 | the tiers: stacked blocks, each narrower than the one below, parent the one below |
| head | the narrow top block, with the cone or the leader |

## Recognisable features (in order of importance)

1. orange upper trunk
2. grey scaly lower trunk
3. rounded flat-topped crown
4. twisted needles in pairs
5. small brown cones

## Colour map

- `leaf`: the blue-green needle clusters
- `bark`: the orange upper trunk
- `trunk`: the grey scaly lower trunk
- `cone`: the small brown cones
