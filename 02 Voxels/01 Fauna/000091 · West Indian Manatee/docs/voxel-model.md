# 000091 · West Indian Manatee · voxel brief

*Trichechus manatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#A6A09B` | primary body / main colour |
| `shade` | `#79716B` | shade |
| `snout` | `#D6D3D1` | snout |
| `nail` | `#E7E5E4` | nail |
| `eye` | `#171717` | eye |

Background (not modelled): `#9DE5D6` (soft mint).

## Size and pose

- Size: 46 × 22 × 11 voxels posed (L × W × H); longest side 46, budget 38–52 (target 45) from the real size 3.2 m (total length 2.7–3.5 m).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim, sniff).

## Personality, pose and expression

- Personality: gentle and placid, a slow-drifting sea cow.
- Pose: floating serenely, the plump barrel body, the wrinkled neck folds, the small paddle flippers tucked forward, the head turned to the camera with the chubby whiskered snout, the broad rounded spoon-shaped tail curving.
- Expression: small gentle eyes, the whisker dots and a contented little mouth on the chubby snout, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, head, snout, tail, flukes, flipper_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 20 | -7 to 7 | 0 to 10 |  |
| flipper_l | 18 to 22 | -10 to -8 | 1 to 2 | turned rx +10°, rz +16°; on body |
| head | 20 to 26 | -5 to 5 | 1 to 8 | turned rx +3°, ry -2°, rz -14°; on body |
| snout | 26 to 30 | -4 to 4 | 1 to 5 | on head |
| tail | -6 to 0 | -4 to 4 | 2 to 6 | turned ry +6°; on body |
| flukes | -14 to -6 | -7 to 7 | 3 to 4 | turned ry +10°; on tail |
| flipper_r | 18 to 22 | 8 to 10 | 1 to 2 | turned rx -10°, rz -16°; on body |

## Recognisable features (in order of importance)

1. broad flat spoon-shaped paddle tail
2. chubby whiskered prehensile snout
3. plump barrel-shaped grey-brown torso
4. small paddle forelimbs with tiny nails
5. wrinkled neck folds

## Colour map

- `skin`: `#A6A09B`
- `shade`: `#79716B`
- `snout`: `#D6D3D1`
- `nail`: `#E7E5E4`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
