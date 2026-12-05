# 000088 · Orca · voxel brief

*Orcinus orca* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `black` | `#171717` | primary body / main colour |
| `white` | `#FAFAF9` | white |
| `saddle` | `#90A1B9` | saddle |
| `eye` | `#171717` | eye |

Background (not modelled): `#C7D2FD` (soft lavender).

## Size and pose

- Size: 50 × 23 × 20 voxels posed (L × W × H); longest side 50, budget 48–56 (target 56) from the real size 8.0 m (total length 6–8 m in adult males, up to 9.8 m).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: intelligent and cohesive, a strategic ocean apex predator.
- Pose: surging forward, the tall triangular dorsal fin upright, the grey saddle behind it, the paddle flippers angled out, the head turned to the camera, the tail arching up to the flukes.
- Expression: the iconic white eye patch with the dark eye at its front edge, the confident smile line where the black meets the white chin, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, head, tail, tail_tip, flukes, flipper_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 20 | -6 to 6 | 0 to 19 |  |
| flipper_l | 16 to 19 | -10 to -7 | 1 to 2 | turned rx +16°, rz -16°; on body |
| head | 20 to 30 | -5 to 5 | 0 to 8 | turned rx +3°, ry -2°, rz -14°; on body |
| tail | -9 to 0 | -4 to 4 | 1 to 7 | turned ry +12°; on body |
| tail_tip | -16 to -9 | -2 to 2 | 2 to 5 | turned ry +12°; on tail |
| flukes | -19 to -16 | -8 to 8 | 3 to 4 | turned ry +10°; on tail_tip |
| flipper_r | 16 to 19 | 7 to 10 | 1 to 2 | turned rx -16°, rz +16°; on body |

## Recognisable features (in order of importance)

1. striking jet-black and snow-white coloration
2. large white patch behind each eye
3. tall erect triangular dorsal fin
4. grey saddle patch behind the dorsal fin
5. broad rounded paddle flippers

## Colour map

- `black`: `#171717`
- `white`: `#FAFAF9`
- `saddle`: `#90A1B9`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
