# 000081 · Saltwater Crocodile · voxel brief

*Crocodylus porosus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `scales` | `#474739` | primary body / main colour |
| `ridge` | `#44403B` | ridge |
| `belly` | `#FEF3C6` | belly |
| `tooth` | `#FAFAF9` | tooth |
| `iris` | `#FFD230` | iris |
| `eye` | `#171717` | eye |

Background (not modelled): `#ADE4C0` (soft leaf green).

## Size and pose

- Size: 54 × 19 × 12 voxels posed (L × W × H); longest side 54, budget 47–56 (target 55) from the real size 5.5 m (total length 4.3–5.2 m in adult males, up to 6+ m (largest living reptile)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, yawn).

## Personality, pose and expression

- Personality: patient and sovereign, ruler of tidal estuaries.
- Pose: prowling low on short muscular legs, the front left foot forward, the head turned to the camera with the jaws slightly parted to show the interlocking teeth, the long flattened tail sweeping to one side.
- Expression: amber eyes with slit pupils peering from the high-set eye bumps above the toothy crocodile grin, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `yawn`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, snout, jaw, tail, tail_tip, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 18 | -6 to 6 | 3 to 9 |  |
| leg_hl | 1 to 5 | -9 to -6 | 0 to 3 | turned ry +12°; on body |
| leg_fl | 13 to 17 | -9 to -6 | 0 to 3 | turned ry -16°; on body |
| head | 18 to 24 | -5 to 5 | 3 to 10 | turned rx +2°, ry -2°, rz -14°; on body |
| snout | 24 to 33 | -3 to 3 | 5 to 8 | on head |
| jaw | 24 to 33 | -3 to 3 | 3 to 4 | turned ry +6°; on head |
| tail | -10 to 0 | -3 to 3 | 3 to 8 | turned ry -2°, rz +14°; on body |
| tail_tip | -20 to -10 | -2 to 2 | 3 to 7 | turned ry -2°, rz +18°; on tail |
| leg_hr | 1 to 5 | 6 to 9 | 0 to 3 | turned ry -12°; on body |
| leg_fr | 13 to 17 | 6 to 9 | 0 to 3 | turned ry +10°; on body |

## Recognisable features (in order of importance)

1. broad snout with interlocking white teeth
2. rows of armored dorsal scutes
3. long laterally flattened swimming tail
4. short muscular legs with webbed toes
5. high-set amber eyes and nostrils

## Colour map

- `scales`: `#474739`
- `ridge`: `#44403B`
- `belly`: `#FEF3C6`
- `tooth`: `#FAFAF9`
- `iris`: `#FFD230`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
