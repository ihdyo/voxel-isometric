# 000240 · Fiddle-leaf Fig · voxel brief

*Ficus lyrata* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#3E8A3E` | the huge glossy violin-shaped leaves |
| `trunk` | `#7A6048` | the slim brown trunk |
| `vein` | `#9AC25A` | the pale leaf veins |
| `dark` | `#2E6A3A` | the leaf shadows |

Background (not modelled): `#FEC3C6` (rose pink): OKLCH lightness 0.871, chroma 0.068, hue 15.2: The rose pink is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 31–43 voxels (target 37) from the real size 2.0 m (height of a houseplant about 2 m; wild trees 12–15 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: fancy, leafy and a bit fussy; no face: flora has none.
- Pose: Standing with the big leaves spread and the crown tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, trunk_1, head, arm_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the trunk: one thick block standing on z = 0, about 40 % of the height |
| trunk_1 | the upper trunk, a block on `body`, so the tree can lean |
| head | the crown: one or two big blocks (a stepped pyramid at most), wider than the trunk, the colours painted in flat bands |
| arm_l | a big branch or two, as blocks from the trunk (arm_r by the mirror), optional |

## Recognisable features (in order of importance)

1. huge violin-shaped leaves
2. glossy green with pale veins
3. wavy leaf edges
4. slim brown trunk
5. crown of big leaves

## Colour map

- `leaf`: the huge glossy violin-shaped leaves
- `trunk`: the slim brown trunk
- `vein`: the pale leaf veins
- `dark`: the leaf shadows
