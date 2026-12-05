# 000082 · Galapagos Tortoise · voxel brief

*Chelonoidis niger* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `shell` | `#44403B` | primary body / main colour |
| `scute` | `#57534D` | scute |
| `skin` | `#79716B` | skin |
| `nail` | `#D6D3D1` | nail |
| `white` | `#FAFAF9` | white |
| `eye` | `#171717` | eye |

Background (not modelled): `#E3D59C` (soft straw).

## Size and pose

- Size: 31 × 17 × 18 voxels posed (L × W × H); longest side 31, budget 28–38 (target 33) from the real size 1.5 m (carapace length 1.2–1.5 m (largest living tortoise species)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: unhurried and venerable, a centenarian island wanderer.
- Pose: standing steady on four stumpy pillar legs, the front left foot stepping forward, the high domed shell with its plates, the long wrinkled neck stretched forward and up, the head turned to the camera.
- Expression: gentle dark eyes under heavy wise lids, a calm little smile on the beak, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, neck, head, beak, tail, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 18 | -8 to 8 | 5 to 17 |  |
| leg_hl | 1 to 4 | -8 to -5 | 0 to 4 | turned ry +10°; on body |
| leg_fl | 14 to 17 | -8 to -5 | 0 to 4 | turned ry -14°; on body |
| neck | 17 to 23 | -2 to 2 | 7 to 10 | turned ry -24°; on body |
| head | 23 to 27 | -2 to 2 | 7 to 11 | turned rx +3°, ry +10°, rz -14°; on neck |
| beak | 27 to 28 | -1 to 1 | 7 to 9 | on head |
| tail | -2 to 0 | 0 to 0 | 6 to 7 | turned ry -14°, rz +10°; on body |
| leg_hr | 1 to 4 | 5 to 8 | 0 to 4 | turned ry -8°; on body |
| leg_fr | 14 to 17 | 5 to 8 | 0 to 4 | turned ry +8°; on body |

## Recognisable features (in order of importance)

1. high domed carapace with polygonal scutes
2. long wrinkled neck extended from the shell
3. stumpy elephant-like scaly legs
4. small blunt tail
5. beaked toothless head

## Colour map

- `shell`: `#44403B`
- `scute`: `#57534D`
- `skin`: `#79716B`
- `nail`: `#D6D3D1`
- `white`: `#FAFAF9`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
