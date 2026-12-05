# 000100 · Hercules Beetle · voxel brief

*Dynastes hercules* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `elytra` | `#7CCF00` | primary body / main colour |
| `spot` | `#171717` | spot |
| `thorax` | `#171717` | thorax |
| `horn` | `#262626` | horn |
| `leg` | `#171717` | leg |

Background (not modelled): `#CADEA8` (soft pastel).

## Size and pose

- Size: 17 × 13 × 11 voxels posed (L × W × H); longest side 17, budget 16–18 (target 16) from the real size 0.17 m (total length 5–17 cm in adult males including the long thoracic horn).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: armored and mighty, the heavyweight champion of the rainforest floor.
- Pose: braced firmly on six clawed legs (the front left one reaching), the glossy black pronotum raised, the giant thoracic horn curving forward over the head horn like a pair of pincers, the head turned to the camera.
- Expression: the gleaming black armour and the two opposing horns, a tough glint in the eyes, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, arm_l, leg_fl, torso, horn, head, jaw, leg_hr, arm_r, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 7 | -4 to 4 | 2 to 7 |  |
| leg_hl | 1 to 2 | -6 to -4 | 0 to 3 | turned ry +10°; on body |
| arm_l | 4 to 5 | -6 to -4 | 0 to 3 | on body |
| leg_fl | 8 to 9 | -6 to -4 | 0 to 3 | turned ry -16°; on torso |
| torso | 7 to 10 | -3 to 3 | 3 to 7 | turned ry -6°; on body |
| horn | 9 to 16 | -1 to 1 | 6 to 8 | turned ry -8°; on torso |
| head | 10 to 12 | -2 to 2 | 2 to 4 | turned rx +2°, rz -14°; on torso |
| jaw | 12 to 15 | -1 to 1 | 2 to 4 | turned ry -6°; on head |
| leg_hr | 1 to 2 | 4 to 6 | 0 to 3 | on body |
| arm_r | 4 to 5 | 4 to 6 | 0 to 3 | on body |
| leg_fr | 8 to 9 | 4 to 6 | 0 to 3 | on torso |

## Recognisable features (in order of importance)

1. giant forward-curving thoracic horn and lower head horn
2. olive-lime wing covers speckled with black spots
3. glossy black armoured pronotum shield
4. six sturdy jointed legs with hooked claws
5. compact heavy scarab body

## Colour map

- `elytra`: `#7CCF00`
- `spot`: `#171717`
- `thorax`: `#171717`
- `horn`: `#262626`
- `leg`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
