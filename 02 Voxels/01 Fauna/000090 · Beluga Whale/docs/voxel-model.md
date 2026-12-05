# 000090 · Beluga Whale · voxel brief

*Delphinapterus leucas* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#FAFAF9` | primary body / main colour |
| `shade` | `#E2E8F0` | shade |
| `lip` | `#D6D3D1` | lip |
| `eye` | `#171717` | eye |

Background (not modelled): `#A7DCFD` (soft sky blue).

## Size and pose

- Size: 50 × 20 × 13 voxels posed (L × W × H); longest side 50, budget 43–56 (target 51) from the real size 4.5 m (total length 3.5–5.5 m).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: playful and expressive, the canary of the sea.
- Pose: swimming smoothly, the flexible neck turning the head to the camera, the big round melon on the forehead, no dorsal fin, the short upturned flippers out, the tail curving up to the flukes.
- Expression: dark eyes with a glint and a wide cheerful U smile under the grey lips, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, neck, head, snout, tail, tail_tip, flukes, flipper_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 18 | -6 to 6 | 0 to 10 |  |
| flipper_l | 16 to 18 | -9 to -7 | 1 to 2 | turned rx -16°, rz -12°; on body |
| neck | 18 to 21 | -5 to 5 | 1 to 8 | turned rz -6°; on body |
| head | 21 to 27 | -5 to 5 | 0 to 11 | turned rx +3°, ry -2°, rz -10°; on neck |
| snout | 27 to 30 | -3 to 3 | 0 to 3 | on head |
| tail | -9 to 0 | -4 to 4 | 1 to 7 | turned ry +10°; on body |
| tail_tip | -16 to -9 | -2 to 2 | 2 to 5 | turned ry +12°; on tail |
| flukes | -19 to -16 | -7 to 7 | 3 to 4 | turned ry +10°; on tail_tip |
| flipper_r | 16 to 18 | 7 to 9 | 1 to 2 | turned rx +16°, rz +12°; on body |

## Recognisable features (in order of importance)

1. pure snow-white skin
2. prominent bulbous forehead melon
3. flexible neck able to turn and nod
4. smooth back with no dorsal fin
5. short upturned paddle flippers

## Colour map

- `skin`: `#FAFAF9`
- `shade`: `#E2E8F0`
- `lip`: `#D6D3D1`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
