# 000287 · Chili Pepper · voxel brief

*Capsicum annuum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `pod` | `#D8362A` | the bright red hanging pods |
| `leaf` | `#3E8A3E` | the glossy green oval leaves |
| `green` | `#8AC25A` | the unripe green pods |
| `bloom` | `#F7F5EE` | the small white flowers |

Background (not modelled): `#9BE5DB` (aqua): OKLCH lightness 0.871, chroma 0.075, hue 185.3: The aqua is the complement of the pod colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 22–30 voxels (target 26) from the real size 0.8 m (height 0.5–1.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: fiery, bright and cheeky; no face: flora has none.
- Pose: Standing as a small bush with the red pods hanging, tipped toward the camera.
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

1. bright red hanging pods
2. glossy green oval leaves
3. small white star flowers
4. green unripe pods
5. compact bushy shape

## Colour map

- `pod`: the bright red hanging pods
- `leaf`: the glossy green oval leaves
- `green`: the unripe green pods
- `bloom`: the small white flowers
