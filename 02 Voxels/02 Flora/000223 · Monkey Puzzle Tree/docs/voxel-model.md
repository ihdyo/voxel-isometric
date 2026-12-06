# 000223 · Monkey Puzzle Tree · voxel brief

*Araucaria araucana* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#4A7A3A` | the stiff spiky green leaves |
| `trunk` | `#6A5E58` | the grey scaly trunk |
| `branch` | `#7A8A4A` | the lighter green branches |
| `cone` | `#8A6A3A` | the big round cones |

Background (not modelled): `#FEC3C2` (rose pink): OKLCH lightness 0.87, chroma 0.068, hue 19.7: The rose pink is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 30.0 m (height 30–40 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: odd, spiky and proud; no face: flora has none.
- Pose: Standing straight with the branches in tiers and the umbrella top tipped toward the camera.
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

1. straight bare grey trunk
2. whorls of snaking branches
3. stiff triangular spiky leaves
4. flat umbrella-like top
5. big round cones

## Colour map

- `leaf`: the stiff spiky green leaves
- `trunk`: the grey scaly trunk
- `branch`: the lighter green branches
- `cone`: the big round cones
