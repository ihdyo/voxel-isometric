# 000087 · Humpback Whale · voxel brief

*Megaptera novaeangliae* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#262626` | primary body / main colour |
| `belly` | `#F5F5F4` | belly |
| `flipper` | `#E7E5E4` | flipper |
| `tubercle` | `#79716B` | tubercle |
| `eye` | `#171717` | eye |

Background (not modelled): `#B8D7FF` (soft periwinkle).

## Size and pose

- Size: 51 × 37 × 13 voxels posed (L × W × H); longest side 51, budget 48–56 (target 56) from the real size 15.0 m (total length 12–16 m with pectoral flippers up to 5 m long).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: acrobatic and soulful, an ocean singer and leaper.
- Pose: banking gracefully, the extraordinarily long white flippers spread like wings (the left one raised, the right one lowered), the arched back with its stubby humped fin, the head turned to the camera, the notched flukes curving up.
- Expression: a gentle dark eye with a pale glint behind the knobbly rostrum, the white pleated throat, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, head, tail, tail_tip, flukes, flipper_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 20 | -6 to 6 | 0 to 11 |  |
| flipper_l | 16 to 20 | -18 to -7 | 2 to 3 | turned rx -24°, rz -10°; on body |
| head | 20 to 31 | -5 to 5 | 0 to 9 | turned rx +3°, ry -2°, rz -14°; on body |
| tail | -9 to 0 | -4 to 4 | 1 to 7 | turned ry +10°; on body |
| tail_tip | -16 to -9 | -2 to 2 | 2 to 5 | turned ry +12°; on tail |
| flukes | -19 to -16 | -9 to 9 | 3 to 4 | turned ry +12°; on tail_tip |
| flipper_r | 16 to 20 | 7 to 18 | 2 to 3 | turned rx -14°, rz +10°; on body |

## Recognisable features (in order of importance)

1. extraordinarily long white scalloped pectoral flippers
2. knobby tubercles along the snout and jaw
3. arched back with a stubby humped dorsal fin
4. pleated white-and-black throat grooves
5. broad notched tail flukes

## Colour map

- `skin`: `#262626`
- `belly`: `#F5F5F4`
- `flipper`: `#E7E5E4`
- `tubercle`: `#79716B`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
