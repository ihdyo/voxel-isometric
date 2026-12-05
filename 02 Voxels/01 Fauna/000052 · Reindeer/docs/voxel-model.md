# 000052 · Reindeer · voxel brief

*Rangifer tarandus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#79716B` | back, flanks and face |
| `ruff` | `#F5F5F4` | creamy white neck mane, rump and belly |
| `antler` | `#FEE685` | tall branching antlers with brow tines |
| `hoof` | `#262626` | broad snowshoe hooves and nose |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils |

Background (not modelled): `#98E3EC` (soft aqua).

## Size and pose

- Size: 30 × 15 × 39 voxels posed (L × W × H); longest side 39, budget 31–43 (target 37) from the real size 2.0 m (head-and-body length, 1.6–2.2 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, horn_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r, horn_r.

## Personality, pose and expression

- Personality: resilient and spirited, tireless traveller of the frozen north.
- Pose: a brisk trot on legs with knees and broad snowshoe hooves, the front left hoof forward with its knee folding, the white neck ruff puffed out, the head turned to the camera, the tall branching antlers swept back with their brow tines over the face, the white tail up.
- Expression: bright alert eyes with the pupils to the inside under brows lifting to the middle, a cheerful smile under the fuzzy dark nose, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, horn_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r, horn_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 18 | -5 to 5 | 12 to 20 |  |
| leg_hl | 1 to 3 | -5 to -3 | 7 to 11 | turned ry +14°; on body |
| shin_hl | 1 to 4 | -6 to -3 | 0 to 6 | turned ry -10°; on leg_hl |
| leg_fl | 15 to 17 | -5 to -3 | 7 to 11 | turned ry -18°; on body |
| shin_fl | 15 to 18 | -6 to -3 | 0 to 6 | turned ry +28°; on leg_fl |
| neck | 15 to 20 | -3 to 3 | 17 to 24 | turned ry +8°; on body |
| head | 17 to 23 | -4 to 4 | 23 to 28 | turned rx +3°, ry -4°, rz -14°; on neck |
| muzzle | 23 to 26 | -2 to 2 | 23 to 25 | on head |
| ear_l | 19 to 20 | -4 to -4 | 28 to 29 | turned rx +14°; on head |
| horn_l | 17 to 22 | -5 to -2 | 28 to 38 | turned rx +10°, ry -10°; on head |
| tail | -2 to 0 | -1 to 1 | 17 to 19 | turned ry +24°; on body |
| leg_hr | 1 to 3 | 3 to 5 | 7 to 11 | turned ry -14°; on body |
| shin_hr | 1 to 4 | 3 to 6 | 0 to 6 | on leg_hr |
| leg_fr | 15 to 17 | 3 to 5 | 7 to 11 | turned ry +12°; on body |
| shin_fr | 15 to 18 | 3 to 6 | 0 to 6 | on leg_fr |
| ear_r | 19 to 20 | 4 to 4 | 28 to 29 | turned rx -18°, ry +6°; on head |
| horn_r | 17 to 22 | 2 to 5 | 28 to 38 | turned rx -10°, ry -10°; on head |

## Recognisable features (in order of importance)

1. the tall multi-pointed branching antlers
2. the fluffy white chest and neck ruff
3. the broad crescent snowshoe hooves
4. the fur-covered muzzle
5. the short white-edged tail

## Colour map

- `coat`: back, flanks and face
- `ruff`: creamy white neck mane, rump and belly
- `antler`: tall branching antlers with brow tines
- `hoof`: broad snowshoe hooves and nose
- `white`: the white of each eye
- `eye`: the pupils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
