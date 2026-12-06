# 000261 · Sensitive Plant · voxel brief

*Mimosa pudica* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#5AAA4A` | the feathery green leaves |
| `bloom` | `#E86AA8` | the fluffy pink pom-pom flowers |
| `stem` | `#8A6A4A` | the thorny brown stems |
| `dark` | `#3E7A3A` | the shaded leaf folds |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 16–20 voxels (target 17) from the real size 0.3 m (height 15–50 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: shy, quick and fluffy; no face: flora has none.
- Pose: Standing with half the leaves folded shut and a pink pom-pom flower, tipped toward the camera.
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

1. feathery fern-like leaves
2. leaves that fold when touched
3. fluffy pink pom-pom flowers
4. thorny stems
5. low bushy shape

## Colour map

- `leaf`: the feathery green leaves
- `bloom`: the fluffy pink pom-pom flowers
- `stem`: the thorny brown stems
- `dark`: the shaded leaf folds
