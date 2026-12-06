# 000205 · Sugar Maple · voxel brief

*Acer saccharum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#E8742A` | the orange-red autumn leaves |
| `bark` | `#6E5A48` | the grey-brown trunk |
| `red` | `#C9362A` | the red leaf patches |
| `gold` | `#F2B33A` | the golden leaf patches |

Background (not modelled): `#99E2F0` (sky blue): OKLCH lightness 0.87, chroma 0.075, hue 210.9: The sky blue is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 30.0 m (height 25–35 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: bright, proud and cosy; no face: flora has none.
- Pose: Standing straight with the crown glowing orange and red and tipped toward the camera.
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

1. five-lobed maple leaves
2. orange and red autumn crown
3. straight grey trunk
4. rounded crown
5. winged seeds

## Colour map

- `leaf`: the orange-red autumn leaves
- `bark`: the grey-brown trunk
- `red`: the red leaf patches
- `gold`: the golden leaf patches
