# 000283 · Hydrangea · voxel brief

*Hydrangea macrophylla* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#6A8AE0` | the round blue flower heads |
| `leaf` | `#4F9A4A` | the big glossy toothed leaves |
| `pink` | `#E8A0C8` | the pink flower heads |
| `stem` | `#7A8A5A` | the woody stems |

Background (not modelled): `#F7CBA1` (apricot): OKLCH lightness 0.87, chroma 0.074, hue 65.3: The apricot is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 28–38 voxels (target 33) from the real size 1.5 m (height 1–2 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: round, fluffy and cool; no face: flora has none.
- Pose: Standing as a round bush with the flower heads turned toward the camera.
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

1. huge round flower heads
2. tiny four-petalled flowers
3. big glossy toothed leaves
4. rounded bush shape
5. blue colour

## Colour map

- `bloom`: the round blue flower heads
- `leaf`: the big glossy toothed leaves
- `pink`: the pink flower heads
- `stem`: the woody stems
