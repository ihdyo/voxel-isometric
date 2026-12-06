# 000264 · Dog Rose · voxel brief

*Rosa canina* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `leaf` | `#4F9A3A` | the toothed green leaves |
| `bloom` | `#F2B8CE` | the pale pink five-petalled flowers |
| `hip` | `#D8362A` | the red rose hips |
| `thorn` | `#8A5A3A` | the hooked brown thorns |

Background (not modelled): `#DBCAFD` (lavender): OKLCH lightness 0.869, chroma 0.072, hue 300.2: The lavender is the complement of the leaf colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 31–43 voxels (target 37) from the real size 2.0 m (height 1–5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: sweet, prickly and wild; no face: flora has none.
- Pose: Standing with the arching branches carrying open flowers and red hips, tipped toward the camera.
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

1. five pale pink petals
2. toothed green leaflets
3. hooked thorns
4. red oval hips
5. arching bush shape

## Colour map

- `leaf`: the toothed green leaves
- `bloom`: the pale pink five-petalled flowers
- `hip`: the red rose hips
- `thorn`: the hooked brown thorns
