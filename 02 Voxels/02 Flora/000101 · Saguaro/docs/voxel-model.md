# 000101 · Saguaro · voxel brief

*Carnegiea gigantea* · **Category: flora** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour | Where |
|---|---|---|
| `green` | `#3F8F4F` | the trunk, the upper trunk and the arms |
| `dark` | `#2A6A3B` | the ribs: flat stripes down the left side, the front edges and the arms |
| `bloom` | `#FAFAF9` | the crown and the flowers on the arm tips |
| `gold` | `#FACC15` | the heart of each flower |

Background (not modelled): `#FCC8A6` (desert-dusk apricot): OKLCH lightness 0.87, chroma 0.075, hue 54.7: the warm apricot of
a Sonoran Desert sunset, the complement of the cactus green.

## Size and pose

- Size: 29 × 29 × 54 voxels posed (W × D × H); the longest side is the height, 54, budget 48–56 (target 56) from the real
  height of a mature plant, about 12 m (NPS: typically about 40 ft). Width odd, centred on y = 0.
- Pose: the base of the trunk on z = 0, the front towards +X, the left side at −Y; modelled symmetric (the arms by the
  mirror), then posed at the joints.
- Parts: body, trunk_1, head, arm_l, arm_r.

## Personality and pose

- Personality: patient and calm (a plant that waits decades for its first arm); no face: flora has none.
- Pose: the upper trunk (`trunk_1`) leans 3° towards the camera, the white crown (`head`) turns 14° towards it, the left arm
  tips 8° outwards and the right arm is held closer (−3°) and swung 6° towards the camera: an uneven pair.
- Face: none.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: `sitter`, actions `pose`, `idle` (a gentle sway).
- Sections, named as in `_for human_/key-prompt.md` Part C: `body` (the trunk), `trunk_1` (the upper trunk), `head` (the
  crown), `arm_l` and `arm_r` (the arms: limbs, drawn behind the trunk).

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 8 | -4 to 4 | 0 to 35 | the root |
| trunk_1 | 0 to 8 | -4 to 4 | 36 to 48 | turned ry +3°; on body |
| head | 1 to 7 | -3 to 3 | 49 to 53 | turned ry +2°, rz -14°; on trunk_1 |
| arm_l | 2 to 6 | -11 to -4 | 22 to 43 | turned rx +8°; on body |
| arm_r | 2 to 6 | 4 to 11 | 22 to 43 | turned rx -3°, rz +6°; on body |

## Recognisable features (in order of importance)

1. the tall, thick, ribbed green column
2. two arms that go out and then straight up
3. the white flowers: one crown on top, one on each arm tip
4. the vertical ribs (pleats) down the trunk
5. an uneven pair of arms, one tipped out and one held close

## Colour map

- `green`: the trunk, the upper trunk, the arms
- `dark`: the ribs (left side, front edges, arm ends)
- `bloom`: the crown and the arm-tip flowers
- `gold`: the centre of each flower

## Photos used

None yet (the owner's OK is needed to download a batch; see `docs/references.md`). The shape is the saguaro's well-known one.
