# 000256 · Jade Plant · voxel brief

*Crassula ovata* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#4F9A5A` | the plump glossy green leaves |
| `trunk` | `#8A6A4A` | the thick brown woody trunk |
| `edge` | `#D8503A` | the red leaf edges |
| `bloom` | `#F8E0EA` | the pink-white star flowers |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 24–32 voxels (target 28) from the real size 1.0 m (height 0.6–1.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: plump, steady and lucky; no face: flora has none.
- Pose: Sitting with the branches spread and the leaves glossy, tipped toward the camera.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part C): body, head, mane, arm_l.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | the main mass: a wide low block on z = 0 |
| head | the flowers, the fruit or the crown on the top, painted as flat colour patches |
| mane | a tuft of foliage as a block, optional |
| arm_l | side shoots, optional |

## Recognisable features (in order of importance)

1. thick brown woody trunk
2. plump oval glossy leaves
3. red leaf edges
4. many branches
5. tiny star flowers

## Colour map

- `leaf`: the plump glossy green leaves
- `trunk`: the thick brown woody trunk
- `edge`: the red leaf edges
- `bloom`: the pink-white star flowers
