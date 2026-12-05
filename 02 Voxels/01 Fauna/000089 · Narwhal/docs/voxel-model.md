# 000089 · Narwhal · voxel brief

*Monodon monoceros* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#90A1B9` | primary body / main colour |
| `mottle` | `#314158` | mottle |
| `belly` | `#F5F5F4` | belly |
| `tusk` | `#FEF3C6` | tusk |
| `eye` | `#171717` | eye |

Background (not modelled): `#98E3EC` (soft aqua).

## Size and pose

- Size: 53 × 18 × 10 voxels posed (L × W × H); longest side 53, budget 44–56 (target 52) from the real size 4.7 m (body length 4–5 m, plus spiral ivory tusk up to 2–3 m).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: mysterious and hardy, the unicorn of Arctic seas.
- Pose: gliding calmly forward, the long spiral tusk from the left side of the jaw angled a little up, the smooth low ridge instead of a dorsal fin, the small upturned flippers, the head turned to the camera, the fan flukes curving up.
- Expression: gentle dark eyes with a pale glint on the blunt rounded face, a soft smile, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, head, tail, tail_tip, flukes, flipper_r, tusk.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 17 | -5 to 5 | 0 to 9 |  |
| flipper_l | 14 to 16 | -8 to -6 | 1 to 1 | turned rx -18°, rz -10°; on body |
| head | 17 to 24 | -5 to 5 | 0 to 8 | turned rx +3°, ry -2°, rz -14°; on body |
| tail | -8 to 0 | -3 to 3 | 1 to 6 | turned ry +10°; on body |
| tail_tip | -14 to -8 | -2 to 2 | 2 to 5 | turned ry +10°; on tail |
| flukes | -17 to -14 | -6 to 6 | 3 to 4 | turned ry +10°; on tail_tip |
| flipper_r | 14 to 16 | 6 to 8 | 1 to 1 | turned rx +18°, rz +10°; on body |
| tusk | 24 to 37 | -1 to -1 | 4 to 4 | turned ry -10°; on head |

## Recognisable features (in order of importance)

1. long straight spiral ivory tusk
2. mottled slate-grey and white skin
3. no dorsal fin (smooth low ridge instead)
4. blunt rounded forehead
5. upturned small flippers and fan tail flukes

## Colour map

- `skin`: `#90A1B9`
- `mottle`: `#314158`
- `belly`: `#F5F5F4`
- `tusk`: `#FEF3C6`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
