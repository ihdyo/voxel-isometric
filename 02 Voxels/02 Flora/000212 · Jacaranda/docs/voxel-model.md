# 000212 · Jacaranda · voxel brief

*Jacaranda mimosifolia* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#9A7AD6` | the purple-blue flower clouds |
| `leaf` | `#6AA04A` | the feathery green leaves |
| `bark` | `#7A6A60` | the grey-brown trunk |
| `petal` | `#C9B0EE` | the fallen pale-violet petals |

Background (not modelled): `#DBD89E` (butter yellow): OKLCH lightness 0.871, chroma 0.076, hue 105.4: The butter yellow is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 12.0 m (height 10–15 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: dreamy, soft and dramatic; no face: flora has none.
- Pose: Standing with the crown full of purple blossoms tipped toward the camera, a few petals falling.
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

1. purple-blue flower clusters
2. feathery fern-like leaves
3. spreading crown
4. grey-brown trunk
5. carpet of fallen petals

## Colour map

- `bloom`: the purple-blue flower clouds
- `leaf`: the feathery green leaves
- `bark`: the grey-brown trunk
- `petal`: the fallen pale-violet petals
