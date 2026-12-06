# 000227 · Cedar of Lebanon · voxel brief

*Cedrus libani* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#3A7A4E` | the dark green needle layers |
| `trunk` | `#6A5448` | the thick dark trunk |
| `branch` | `#7A6A58` | the horizontal branches |
| `cone` | `#A8825A` | the barrel-shaped cones |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 30.0 m (height 25–40 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: majestic, calm and ancient; no face: flora has none.
- Pose: Standing with the layered branches spread wide and the crown tipped toward the camera.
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

1. wide flat layered branches
2. thick dark trunk
3. tufts of dark green needles
4. barrel-shaped cones
5. flat-topped crown

## Colour map

- `leaf`: the dark green needle layers
- `trunk`: the thick dark trunk
- `branch`: the horizontal branches
- `cone`: the barrel-shaped cones
