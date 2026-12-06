# 000278 · Peony · voxel brief

*Paeonia lactiflora* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `bloom` | `#F2A0C0` | the layered ruffled pink petals |
| `leaf` | `#4F9A5A` | the deeply cut glossy leaves |
| `centre` | `#F2C82A` | the golden centre |
| `dark` | `#C9508A` | the deeper pink petal base |

Background (not modelled): `#A9E4C3` (mint): OKLCH lightness 0.87, chroma 0.076, hue 159.8: The mint is the complement of the bloom colour, so the model pops against it.

## Size and pose

- Size: the longest side is the height; budget 22–30 voxels (target 26) from the real size 0.8 m (height 60–100 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. The base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric where it is symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality and pose

- Personality: lush, ruffled and proud; no face: flora has none.
- Pose: Standing with the big pink flower open toward the camera, the leaves curled around it.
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

1. big ruffled layered pink flower
2. golden centre
3. deeply cut glossy leaves
4. bushy shape
5. round bloom

## Colour map

- `bloom`: the layered ruffled pink petals
- `leaf`: the deeply cut glossy leaves
- `centre`: the golden centre
- `dark`: the deeper pink petal base
