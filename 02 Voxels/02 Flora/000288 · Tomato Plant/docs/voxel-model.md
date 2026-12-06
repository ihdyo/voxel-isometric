# 000288 · Tomato Plant · voxel brief

*Solanum lycopersicum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `fruit` | `#E03A2A` | the round red tomatoes |
| `leaf` | `#4F8A3A` | the deeply cut green leaves |
| `stem` | `#7AAA5A` | the hairy green stems |
| `bloom` | `#F2D030` | the yellow star flowers |

Background (not modelled): `#9BE5DB` (aqua): OKLCH lightness 0.871, chroma 0.075, hue 185.3: The aqua is the complement of the fruit colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 28–38 voxels (target 33) from the real size 1.5 m (height 1–2 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: juicy, sprawling and cheerful; no face: flora has none.
- Pose: Standing as a staked plant with the red tomatoes hanging in clusters, tipped toward the camera.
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

1. round red tomatoes in clusters
2. deeply cut green leaves
3. hairy stems
4. small yellow star flowers
5. staked shape

## Colour map

- `fruit`: the round red tomatoes
- `leaf`: the deeply cut green leaves
- `stem`: the hairy green stems
- `bloom`: the yellow star flowers
