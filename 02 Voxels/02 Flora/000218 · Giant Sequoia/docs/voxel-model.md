# 000218 · Giant Sequoia · voxel brief

*Sequoiadendron giganteum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `trunk` | `#9A5A3A` | the massive reddish-brown trunk |
| `leaf` | `#4A7A4A` | the blue-green foliage |
| `bark` | `#7A4430` | the deep dark bark furrows |
| `light` | `#C9835A` | the sunlit bark |

Background (not modelled): `#A2E5CD` (mint): OKLCH lightness 0.87, chroma 0.075, hue 170.2: The mint is the complement of the trunk colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 70.0 m (height 50–85 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: huge, calm and ancient; no face: flora has none.
- Pose: Standing tall with the massive trunk and the crown tipped slightly toward the camera.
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

1. massive reddish-brown trunk
2. thick spongy bark
3. rounded crown of blue-green foliage
4. straight tall shape
5. lowest branches high above the ground

## Colour map

- `trunk`: the massive reddish-brown trunk
- `leaf`: the blue-green foliage
- `bark`: the deep dark bark furrows
- `light`: the sunlit bark
