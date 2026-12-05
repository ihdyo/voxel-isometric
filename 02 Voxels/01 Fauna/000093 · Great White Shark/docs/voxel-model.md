# 000093 · Great White Shark · voxel brief

*Carcharodon carcharias* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#62748E` | primary body / main colour |
| `belly` | `#FAFAF9` | belly |
| `gill` | `#314158` | gill |
| `tooth` | `#F5F5F4` | tooth |
| `eye` | `#171717` | eye |

Background (not modelled): `#B5D8FE` (soft periwinkle).

## Size and pose

- Size: 53 × 28 × 20 voxels posed (L × W × H); longest side 53, budget 45–56 (target 53) from the real size 5.0 m (total length 4–6 m).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim, yawn).

## Personality, pose and expression

- Personality: swift and focused, the ocean's iconic apex shark.
- Pose: cruising forward, the tall triangular dorsal fin up, the long pectoral fins swept back, the conical snout turned to the camera with the jaws slightly open to show the triangular teeth, the crescent tail behind.
- Expression: pitch-black eyes above the jagged toothy smile, the gill slits behind, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`, `yawn`; options: {"tail_side": 1}.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, head, snout, jaw, tail, tail_tip, flukes, flipper_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 20 | -6 to 6 | 1 to 18 |  |
| flipper_l | 14 to 19 | -13 to -7 | 2 to 2 | turned rx +10°, rz -22°; on body |
| head | 20 to 28 | -5 to 5 | 2 to 9 | turned rx +3°, ry -2°, rz -14°; on body |
| snout | 28 to 32 | -3 to 3 | 3 to 7 | on head |
| jaw | 22 to 29 | -4 to 4 | 0 to 2 | turned ry +6°; on head |
| tail | -9 to 0 | -4 to 4 | 2 to 8 | turned rz +8°; on body |
| tail_tip | -15 to -9 | -2 to 2 | 3 to 7 | turned rz +8°; on tail |
| flukes | -20 to -15 | -1 to 1 | 0 to 13 | on tail_tip |
| flipper_r | 14 to 19 | 7 to 13 | 2 to 2 | turned rx -10°, rz +22°; on body |

## Recognisable features (in order of importance)

1. countershaded slate-grey back and white belly
2. pointed conical snout with serrated teeth
3. tall triangular dorsal fin and five gill slits
4. long swept-back pectoral fins
5. symmetrical crescent caudal fin

## Colour map

- `back`: `#62748E`
- `belly`: `#FAFAF9`
- `gill`: `#314158`
- `tooth`: `#F5F5F4`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
