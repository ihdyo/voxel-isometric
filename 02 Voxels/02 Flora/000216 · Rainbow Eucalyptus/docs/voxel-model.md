# 000216 · Rainbow Eucalyptus · voxel brief

*Eucalyptus deglupta* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `trunk` | `#4DB05A` | the fresh green bark stripes |
| `blue` | `#3A8AD6` | the blue bark stripes |
| `orange` | `#F28A2A` | the orange bark stripes |
| `leaf` | `#2E7A3A` | the dark green leaves |

Background (not modelled): `#FDC2CA` (rose pink): OKLCH lightness 0.869, chroma 0.068, hue 9.5: The rose pink is the complement of the trunk colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 48–56 voxels (target 56) from the real size 40.0 m (height 30–75 m; posed shorter, as a young tree about 40 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: bold, bright and tall; no face: flora has none.
- Pose: Standing tall with the colourful bark stripes facing the camera and the crown tipped toward it.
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

1. rainbow-striped peeling bark
2. tall smooth trunk
3. small crown of green leaves
4. stripes of green, blue, orange and red
5. slim shape

## Colour map

- `trunk`: the fresh green bark stripes
- `blue`: the blue bark stripes
- `orange`: the orange bark stripes
- `leaf`: the dark green leaves
