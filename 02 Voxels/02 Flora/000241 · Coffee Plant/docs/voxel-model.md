# 000241 · Coffee Plant · voxel brief

*Coffea arabica* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#2E7A3E` | the glossy dark green leaves |
| `cherry` | `#D8362A` | the red coffee cherries |
| `flower` | `#F7F5EC` | the white flowers |
| `stem` | `#7A5A3A` | the brown stems |

Background (not modelled): `#FEC4BE` (coral): OKLCH lightness 0.871, chroma 0.067, hue 25.3: The coral is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 37–49 voxels (target 43) from the real size 3.0 m (height 2–5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: perky, fresh and warm; no face: flora has none.
- Pose: Standing with the red cherries hanging in clusters, tipped toward the camera.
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

1. glossy dark green leaves
2. clusters of red cherries
3. white flowers
4. brown stems
5. compact bushy shape

## Colour map

- `leaf`: the glossy dark green leaves
- `cherry`: the red coffee cherries
- `flower`: the white flowers
- `stem`: the brown stems
