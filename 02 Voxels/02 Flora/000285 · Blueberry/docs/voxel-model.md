# 000285 · Blueberry · voxel brief

*Vaccinium corymbosum* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `berry` | `#4A5AB0` | the dusty blue berries |
| `leaf` | `#4F9A4A` | the small oval green leaves |
| `stem` | `#8A5A4A` | the thin red-brown stems |
| `bloom` | `#F8EEF0` | the small white bell flowers |

Background (not modelled): `#FCC8A6` (apricot): OKLCH lightness 0.87, chroma 0.075, hue 54.7: The apricot is the complement of the berry colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 28–38 voxels (target 33) from the real size 1.5 m (height 1–4 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: round, juicy and sweet; no face: flora has none.
- Pose: Standing as a round bush with the berry clusters hanging, tipped toward the camera.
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

1. clusters of dusty-blue berries
2. small oval green leaves
3. star-shaped crown on each berry
4. thin woody stems
5. rounded bush

## Colour map

- `berry`: the dusty blue berries
- `leaf`: the small oval green leaves
- `stem`: the thin red-brown stems
- `bloom`: the small white bell flowers
