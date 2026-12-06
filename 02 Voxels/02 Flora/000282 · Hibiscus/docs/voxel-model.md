# 000282 · Hibiscus · voxel brief

*Hibiscus rosa-sinensis* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#3E8A3E` | the glossy toothed green leaves |
| `bloom` | `#E0302A` | the big red ruffled petals |
| `column` | `#F2C230` | the yellow-tipped column |
| `dark` | `#8A1A1A` | the dark red petal bases |

Background (not modelled): `#9BE5DB` (aqua): OKLCH lightness 0.871, chroma 0.075, hue 185.3: The aqua is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 34–46 voxels (target 40) from the real size 2.5 m (height 1–4 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: bold, bright and warm; no face: flora has none.
- Pose: Standing as a bush with one big red flower open toward the camera.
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

1. big red trumpet-shaped flowers
2. long central column
3. glossy toothed leaves
4. five ruffled petals
5. bushy shape

## Colour map

- `leaf`: the glossy toothed green leaves
- `bloom`: the big red ruffled petals
- `column`: the yellow-tipped column
- `dark`: the dark red petal bases
