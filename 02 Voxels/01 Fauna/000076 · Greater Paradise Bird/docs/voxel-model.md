# 000076 · Greater Paradise Bird · voxel brief

*Paradisaea apoda* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `plumage` | `#BB4D00` | primary body / main colour |
| `crown` | `#FFDF20` | crown |
| `throat` | `#00BC7D` | throat |
| `plume` | `#FFD230` | plume |
| `beak` | `#74D4FF` | beak |
| `eye` | `#171717` | eye |

Background (not modelled): `#FDC3CB` (soft rose).

## Size and pose

- Size: 22 × 13 × 16 voxels posed (L × W × H); longest side 22, budget 17–23 (target 20) from the real size 0.43 m (body length 43–44 cm (excluding long ornamental tail wires up to ~75 cm)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: flamboyant and theatrical, a proud canopy dancer.
- Pose: perched upright in courtship display, the wings raised, the cascading golden flank plumes fanned up and out behind, the two long tail wires trailing, the head turned to the camera.
- Expression: bright dark eyes under the golden crown with a proud brow, the emerald throat, the pale blue bill, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, foot_l, wing_l, tail, tail_tip, head, beak, leg_r, foot_r, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 4 to 4 | -1 to -1 | 1 to 2 | on body |
| foot_l | 3 to 5 | -2 to -1 | 0 to 0 | on leg_l |
| body | 0 to 7 | -3 to 3 | 3 to 10 |  |
| wing_l | 1 to 6 | -4 to -4 | 5 to 10 | turned rx -26°; on body |
| tail | -6 to 0 | -5 to 5 | 5 to 11 | turned ry +24°; on body |
| tail_tip | -11 to -6 | -1 to 1 | 7 to 7 | turned ry -20°; on tail |
| head | 5 to 9 | -3 to 3 | 10 to 14 | turned rx +4°, ry -4°, rz -14°; on body |
| beak | 9 to 11 | -1 to 1 | 11 to 12 | on head |
| leg_r | 4 to 4 | 1 to 1 | 1 to 2 | on body |
| foot_r | 3 to 5 | 1 to 2 | 0 to 0 | on leg_r |
| wing_r | 1 to 6 | 4 to 4 | 5 to 10 | turned rx +26°; on body |

## Recognisable features (in order of importance)

1. cascading golden-yellow flank plumes
2. iridescent emerald throat and yellow crown
3. two long wire-like central tail feathers
4. pale blue-grey bill
5. compact chestnut-brown body

## Colour map

- `plumage`: `#BB4D00`
- `crown`: `#FFDF20`
- `throat`: `#00BC7D`
- `plume`: `#FFD230`
- `beak`: `#74D4FF`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
