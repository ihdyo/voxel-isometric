# 000219 · Coast Redwood · voxel brief

*Sequoia sempervirens* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `trunk` | `#9A4A30` | the red-brown grooved trunk |
| `leaf` | `#3A6A3E` | the dark green needles |
| `bark` | `#7A3A28` | the deep dark bark grooves |
| `mist` | `#C8D8CE` | the pale fog |

Background (not modelled): `#FCC8A6` (apricot): OKLCH lightness 0.87, chroma 0.075, hue 54.7: The apricot is the complement of the trunk colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 90.0 m (height 60–115 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: tall, calm and misty; no face: flora has none.
- Pose: Standing very tall and straight with the tall crown tipped toward the camera.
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

1. very tall straight trunk
2. red-brown grooved bark
3. narrow cone of dark green foliage
4. flat needle sprays
5. buttressed base

## Colour map

- `trunk`: the red-brown grooved trunk
- `leaf`: the dark green needles
- `bark`: the deep dark bark grooves
- `mist`: the pale fog
