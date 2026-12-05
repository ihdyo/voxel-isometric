# 000092 · Walrus · voxel brief

*Odobenus rosmarus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#973C00` | primary body / main colour |
| `fold` | `#7B3306` | fold |
| `whisker` | `#E7E5E4` | whisker |
| `tusk` | `#FFFBEB` | tusk |
| `eye` | `#171717` | eye |

Background (not modelled): `#F1CF9D` (soft sand).

## Size and pose

- Size: 41 × 25 × 18 voxels posed (L × W × H); longest side 41, budget 38–52 (target 45) from the real size 3.2 m (total length 2.7–3.6 m in adult males).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, yawn).

## Personality, pose and expression

- Personality: gruff yet sociable, a whiskered Arctic heavyweight.
- Pose: propped up on its front flippers, the bulky wrinkled body behind, the hind flippers splayed back, the head lifted and turned to the camera, the two long ivory tusks pointing down.
- Expression: small expressive eyes above the bushy cream moustache, a gruff brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `waddle`, `yawn`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, flipper_hl, head, muzzle, jaw, tusk_l, flipper_r, flipper_hr, tusk_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 24 | -8 to 8 | 0 to 12 |  |
| flipper_l | 18 to 23 | -12 to -9 | 0 to 4 | on body |
| flipper_hl | -5 to 0 | -7 to -4 | 0 to 1 | turned rz -16°; on body |
| head | 24 to 30 | -6 to 6 | 9 to 16 | turned rx +3°, ry -10°, rz -14°; on body |
| muzzle | 30 to 33 | -5 to 5 | 9 to 13 | on head |
| jaw | 30 to 32 | -2 to 2 | 7 to 9 | on head |
| tusk_l | 31 to 32 | -4 to -3 | 1 to 9 | on muzzle |
| flipper_r | 18 to 23 | 9 to 12 | 0 to 4 | on body |
| flipper_hr | -5 to 0 | 4 to 7 | 0 to 1 | turned rz +16°; on body |
| tusk_r | 31 to 32 | 3 to 4 | 1 to 9 | on muzzle |

## Recognisable features (in order of importance)

1. two long downward-pointing ivory tusks
2. broad muzzle covered in dense cream whiskers
3. thick wrinkled cinnamon-brown skin folds
4. four wide paddle flippers
5. bulky barrel-shaped torso

## Colour map

- `skin`: `#973C00`
- `fold`: `#7B3306`
- `whisker`: `#E7E5E4`
- `tusk`: `#FFFBEB`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
