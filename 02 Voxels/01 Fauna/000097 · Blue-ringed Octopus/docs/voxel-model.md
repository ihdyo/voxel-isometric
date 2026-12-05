# 000097 · Blue-ringed Octopus · voxel brief

*Hapalochlaena lunulata* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#FFB900` | primary body / main colour |
| `patch` | `#BB4D00` | patch |
| `ring` | `#00D3F2` | ring |
| `ring_dark` | `#171717` | ring dark |
| `sucker` | `#FEF3C6` | sucker |
| `eye` | `#171717` | eye |

Background (not modelled): `#CBC38A` (soft straw).

## Size and pose

- Size: 16 × 15 × 10 voxels posed (L × W × H); longest side 16, budget 16–18 (target 16) from the real size 0.12 m (mantle length ~5 cm, total length with arms 10–12 cm).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality, pose and expression

- Personality: tiny yet formidable, a neon-ringed reef jewel.
- Pose: poised alertly, the eight short arms splayed out radially on the reef (the front pair lifted a little), the golden mantle up behind the head, the glowing cyan rings on show, the head turned to the camera.
- Expression: sharp dark eyes with a pale glint under a stern brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): head, leg_fl, arm_l, foot_l, leg_hl, leg_fr, arm_r, foot_r, leg_hr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 6 | -3 to 3 | 0 to 9 |  |
| head | 3 to 7 | -3 to 3 | 1 to 5 | turned rx +3°, ry -4°, rz -14°; on body |
| leg_fl | 7 to 11 | -2 to -2 | 0 to 0 | turned ry -10°; on body |
| arm_l | 6 to 6 | -7 to -4 | 0 to 0 | on body |
| foot_l | 2 to 2 | -7 to -4 | 0 to 0 | on body |
| leg_hl | -4 to -1 | -2 to -2 | 0 to 0 | on body |
| leg_fr | 7 to 11 | 2 to 2 | 0 to 0 | turned ry -10°; on body |
| arm_r | 6 to 6 | 4 to 7 | 0 to 0 | on body |
| foot_r | 2 to 2 | 4 to 7 | 0 to 0 | on body |
| leg_hr | -4 to -1 | 2 to 2 | 0 to 0 | on body |

## Recognisable features (in order of importance)

1. iridescent electric-cyan rings outlined in black
2. golden-ochre compact mantle and eight short arms
3. tiny golf-ball body proportion
4. pale undersides with small suckers
5. prominent lateral eyes

## Colour map

- `skin`: `#FFB900`
- `patch`: `#BB4D00`
- `ring`: `#00D3F2`
- `ring_dark`: `#171717`
- `sucker`: `#FEF3C6`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
