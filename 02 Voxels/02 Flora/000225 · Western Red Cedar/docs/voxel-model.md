# 000225 · Western Red Cedar · voxel brief

*Thuja plicata* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#3A7A4A` | the flat sprays of green foliage |
| `trunk` | `#8A5A3E` | the flared reddish-brown trunk |
| `bark` | `#6A4430` | the grooved dark bark |
| `light` | `#7AB05A` | the lighter new growth |

Background (not modelled): `#FEC3C2` (rose pink): OKLCH lightness 0.87, chroma 0.068, hue 19.7: The rose pink is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 50.0 m (height 40–60 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: warm, calm and sturdy; no face: flora has none.
- Pose: Standing tall with the branches drooping in sprays and the top tipped toward the camera.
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

1. flared grooved reddish trunk
2. drooping branches
3. flat sprays of scale-like foliage
4. narrow cone crown
5. small upright cones

## Colour map

- `leaf`: the flat sprays of green foliage
- `trunk`: the flared reddish-brown trunk
- `bark`: the grooved dark bark
- `light`: the lighter new growth
