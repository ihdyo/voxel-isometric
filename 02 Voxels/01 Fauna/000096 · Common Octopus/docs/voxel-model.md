# 000096 · Common Octopus · voxel brief

*Octopus vulgaris* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#EC003F` | primary body / main colour |
| `shade` | `#A50036` | shade |
| `sucker` | `#FFCCD3` | sucker |
| `iris` | `#FFD230` | iris |
| `eye` | `#171717` | eye |

Background (not modelled): `#E2C7FB` (soft lilac).

## Size and pose

- Size: 25 × 23 × 17 voxels posed (L × W × H); longest side 25, budget 24–32 (target 28) from the real size 1.0 m (total arm span 0.6–1.0 m, up to 1.3 m).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality, pose and expression

- Personality: clever and inquisitive, a nimble seafloor escape artist.
- Pose: perched on six curled arms on the sea floor (the front pair, the side pair and the back pair), the two front arms raised inquisitively, the big bulbous mantle tilted back, the head turned to the camera, the breathing siphon on its side.
- Expression: expressive golden eyes with dark horizontal bar pupils, a curious lifted brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): head, leg_fl, foot_l, leg_hl, arm_l, leg_fr, foot_r, leg_hr, arm_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 11 | -6 to 5 | 0 to 16 |  |
| head | 5 to 12 | -5 to 5 | 2 to 8 | turned rx +3°, ry -4°, rz -14°; on body |
| leg_fl | 12 to 18 | -5 to -4 | 0 to 2 | on body |
| foot_l | 4 to 5 | -11 to -6 | 0 to 1 | on body |
| leg_hl | -6 to 0 | -5 to -4 | 0 to 1 | on body |
| arm_l | 12 to 15 | -3 to -2 | 1 to 10 | turned rx +10°, ry -10°; on body |
| leg_fr | 12 to 18 | 4 to 5 | 0 to 2 | turned rz +14°; on body |
| foot_r | 4 to 5 | 6 to 11 | 0 to 1 | turned rz -12°; on body |
| leg_hr | -6 to 0 | 4 to 5 | 0 to 1 | on body |
| arm_r | 12 to 15 | 2 to 3 | 1 to 10 | turned rx -4°, ry -18°; on body |

## Recognisable features (in order of importance)

1. bulbous rounded mantle head
2. eight flexible arms with double rows of pale suckers
3. horizontal-pupil golden eyes
4. side breathing siphon tube
5. rich coral-terracotta skin

## Colour map

- `skin`: `#EC003F`
- `shade`: `#A50036`
- `sucker`: `#FFCCD3`
- `iris`: `#FFD230`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
