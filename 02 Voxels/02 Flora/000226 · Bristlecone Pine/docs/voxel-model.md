# 000226 · Bristlecone Pine · voxel brief

*Pinus longaeva* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#4A7A4A` | the bottlebrush needle tufts |
| `trunk` | `#A89A88` | the silvery-grey weathered trunk |
| `wood` | `#C9A06A` | the polished golden wood |
| `bark` | `#6A5648` | the strip of dark living bark |

Background (not modelled): `#F1C3EC` (orchid): OKLCH lightness 0.87, chroma 0.075, hue 329.8: The orchid is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 8.0 m (height 5–15 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: old, tough and quiet; no face: flora has none.
- Pose: Standing with the gnarled trunk twisted and the green tufts at the tips, tipped toward the camera.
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

1. gnarled twisted trunk
2. silvery-grey polished wood
3. bottlebrush needle tufts
4. thin strip of living bark
5. windswept shape

## Colour map

- `leaf`: the bottlebrush needle tufts
- `trunk`: the silvery-grey weathered trunk
- `wood`: the polished golden wood
- `bark`: the strip of dark living bark
