# 000086 · Blue Whale · voxel brief

*Balaenoptera musculus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#62748E` | primary body / main colour |
| `mottle` | `#90A1B9` | mottle |
| `pleat` | `#CAD5E2` | pleat |
| `belly` | `#DFF2FE` | belly |
| `eye` | `#171717` | eye |

Background (not modelled): `#A0DFFC` (soft sky blue).

## Size and pose

- Size: 56 × 22 × 12 voxels posed (L × W × H); longest side 56, budget 48–56 (target 56) from the real size 28.0 m (total length 24–30 m (largest animal ever known to have lived on Earth)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: majestic and serene, a gentle titan of the open ocean.
- Pose: gliding forward, the long body arching gently up through the tail to the wide flukes, the broad flat U-shaped head turned to the camera, a flipper out.
- Expression: a calm dark eye with a pale glint above the long sweeping jawline, the pale throat pleats below, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, head, tail, tail_tip, flukes, flipper_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 23 | -6 to 6 | 0 to 11 |  |
| flipper_l | 19 to 22 | -10 to -7 | 2 to 2 | turned rx +14°, rz -14°; on body |
| head | 23 to 34 | -6 to 6 | 0 to 8 | turned rx +3°, ry -2°, rz -14°; on body |
| tail | -9 to 0 | -4 to 4 | 1 to 7 | turned ry +8°; on body |
| tail_tip | -17 to -9 | -2 to 2 | 2 to 5 | turned ry +10°; on tail |
| flukes | -20 to -17 | -9 to 9 | 3 to 4 | turned ry +10°; on tail_tip |
| flipper_r | 19 to 22 | 7 to 10 | 2 to 2 | turned rx -14°, rz +14°; on body |

## Recognisable features (in order of importance)

1. enormous streamlined slate-blue body
2. pleated ventral throat grooves
3. broad flat U-shaped head with twin blowholes
4. tiny dorsal fin set far toward the tail
5. wide horizontal tail flukes

## Colour map

- `skin`: `#62748E`
- `mottle`: `#90A1B9`
- `pleat`: `#CAD5E2`
- `belly`: `#DFF2FE`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
