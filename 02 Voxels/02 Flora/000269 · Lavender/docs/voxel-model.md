# 000269 · Lavender · voxel brief

*Lavandula angustifolia* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#8A6AC9` | the purple flower spikes |
| `leaf` | `#8AA878` | the narrow grey-green leaves |
| `stem` | `#6A8A58` | the slim green stalks |
| `dark` | `#5A3A9A` | the deeper purple tips |

Background (not modelled): `#DBD89E` (butter yellow): OKLCH lightness 0.871, chroma 0.076, hue 105.4: The butter yellow is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 20–26 voxels (target 23) from the real size 0.6 m (height 40–80 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: calm, fragrant and soft; no face: flora has none.
- Pose: Standing as a round bush with many purple spikes, tipped toward the camera.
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

1. spikes of tiny purple flowers
2. narrow grey-green leaves
3. slim upright stalks
4. rounded bushy shape
5. soft colour

## Colour map

- `bloom`: the purple flower spikes
- `leaf`: the narrow grey-green leaves
- `stem`: the slim green stalks
- `dark`: the deeper purple tips
