# 000207 · Japanese Cherry · voxel brief

*Prunus serrulata* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#F8B8CF` | the pale pink blossoms |
| `bark` | `#5A3E34` | the dark glossy trunk |
| `bud` | `#E8789A` | the deeper pink buds |
| `leaf` | `#8DB05A` | the first young leaves |

Background (not modelled): `#9DE5D6` (aqua): OKLCH lightness 0.87, chroma 0.075, hue 180.0: The aqua is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 10.0 m (height 8–12 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: soft, dreamy and cheerful; no face: flora has none.
- Pose: Standing with the branches arching wide and the crown tipped toward the camera, a few petals falling.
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

1. clouds of pale pink blossoms
2. dark glossy trunk
3. wide arching branches
4. deeper pink buds
5. falling petals

## Colour map

- `bloom`: the pale pink blossoms
- `bark`: the dark glossy trunk
- `bud`: the deeper pink buds
- `leaf`: the first young leaves
