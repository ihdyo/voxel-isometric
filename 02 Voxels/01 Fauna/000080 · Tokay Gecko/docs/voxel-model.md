# 000080 · Tokay Gecko · voxel brief

*Gekko gecko* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#90A1B9` | primary body / main colour |
| `spot` | `#FF6900` | spot |
| `blue_spot` | `#74D4FF` | blue spot |
| `belly` | `#E7E5E4` | belly |
| `iris` | `#FFB900` | iris |
| `eye` | `#171717` | eye |

Background (not modelled): `#A2DEFD` (soft sky blue).

## Size and pose

- Size: 20 × 14 × 5 voxels posed (L × W × H); longest side 20, budget 16–21 (target 18) from the real size 0.35 m (total length 25–35 cm from snout to tail tip).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `sprawler` (pose, idle, walk).

## Personality, pose and expression

- Personality: bold and vocal, a nocturnal wall-climber.
- Pose: a sprawling stride mid-step, the legs swept forward and back with the wide sticky toe pads splayed, the broad triangular head turned to the camera, the thick banded tail curved in an S.
- Expression: wide golden eyes with dark vertical slit pupils, a confident gecko grin, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: sprawler; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, tail, tail_tip, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 3 to 10 | -2 to 2 | 1 to 3 |  |
| leg_hl | 3 to 5 | -6 to -3 | 0 to 1 | turned rz -22°; on body |
| leg_fl | 8 to 10 | -6 to -3 | 0 to 1 | turned rz +24°; on body |
| head | 10 to 15 | -3 to 3 | 1 to 4 | turned rx +3°, ry +4°, rz -14°; on body |
| tail | 0 to 3 | -1 to 1 | 1 to 2 | turned rz +22°; on body |
| tail_tip | -3 to 0 | -1 to 1 | 1 to 2 | turned rz -30°; on tail |
| leg_hr | 3 to 5 | 3 to 6 | 0 to 1 | turned rz +16°; on body |
| leg_fr | 8 to 10 | 3 to 6 | 0 to 1 | turned rz -14°; on body |

## Recognisable features (in order of importance)

1. bluish-grey skin with bright orange-red spots
2. wide fanned adhesive toe pads
3. large golden eyes with vertical slit pupils
4. broad triangular gecko head
5. thick banded tail

## Colour map

- `skin`: `#90A1B9`
- `spot`: `#FF6900`
- `blue_spot`: `#74D4FF`
- `belly`: `#E7E5E4`
- `iris`: `#FFB900`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
