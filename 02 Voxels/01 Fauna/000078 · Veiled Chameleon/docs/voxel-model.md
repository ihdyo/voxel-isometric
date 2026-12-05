# 000078 · Veiled Chameleon · voxel brief

*Chamaeleo calyptratus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#00BC7D` | primary body / main colour |
| `stripe` | `#FFDF20` | stripe |
| `band` | `#00BCFF` | band |
| `casque` | `#5EA500` | casque |
| `eye_cone` | `#FFB900` | eye cone |
| `eye` | `#171717` | eye |

Background (not modelled): `#CADEA8` (soft lime green).

## Size and pose

- Size: 21 × 10 × 16 voxels posed (L × W × H); longest side 21, budget 19–25 (target 22) from the real size 0.55 m (total length 45–60 cm in adult males (including coiled prehensile tail)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: deliberate and observant, a master of disguise.
- Pose: stepping carefully forward, the front left grasping foot raised, the tall narrow body with its yellow and turquoise bars and a ridged back, the head under its tall casque crest turned to the camera, the turret eyes swivelled forward, the tail curled down into a tight spiral.
- Expression: the conical turret eyes with their pupils to the front, intensely curious, a small knowing smile, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, tail, tail_tip, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 9 | -3 to 3 | 5 to 13 |  |
| leg_hl | 0 to 3 | -4 to -2 | 0 to 4 | turned ry +10°; on body |
| leg_fl | 6 to 9 | -4 to -2 | 0 to 4 | turned ry -30°; on body |
| head | 7 to 13 | -4 to 4 | 6 to 15 | turned rx +3°, ry -4°, rz -14°; on body |
| tail | -4 to 0 | -1 to 1 | 6 to 8 | turned ry -30°; on body |
| tail_tip | -7 to -4 | -1 to 1 | 6 to 7 | turned ry -40°; on tail |
| leg_hr | 0 to 3 | 2 to 4 | 0 to 4 | on body |
| leg_fr | 6 to 9 | 2 to 4 | 0 to 4 | turned ry +8°; on body |

## Recognisable features (in order of importance)

1. tall helmet-like casque on top of the head
2. tightly coiled prehensile tail
3. conical turret eyes
4. vertical yellow and turquoise flank bars
5. pincer-like zygodactylous feet

## Colour map

- `skin`: `#00BC7D`
- `stripe`: `#FFDF20`
- `band`: `#00BCFF`
- `casque`: `#5EA500`
- `eye_cone`: `#FFB900`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
