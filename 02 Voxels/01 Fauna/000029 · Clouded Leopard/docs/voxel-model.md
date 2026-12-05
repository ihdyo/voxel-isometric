# 000029 · Clouded Leopard · voxel brief

*Neofelis nebulosa* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#A6A09B` | supple body, head, short stout legs and long thick tail |
| `cloud` | `#44403B` | large cloud-shaped dark-edged blotches on flanks and tail rings |
| `belly` | `#F5F5F4` | chin, throat, chest and underbelly |
| `muzzle` | `#E7E5E4` | pale muzzle and whisker area |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#FE9A00` | amber-green pupils |
| `cloud_in` | `#79716B` | the darker insides of the clouds |

Background (not modelled): `#A6E4C7` (soft mint).

## Size and pose

- Size: 39 × 11 × 19 voxels posed (L × W × H); longest side 39, budget 30–40 (target 35) from the real size 1.8 m (nose to tail tip, about 1.8 m (body 0.69–1.08 m plus 0.61–0.91 m tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: acrobatic and secretive, master of the forest canopy.
- Pose: a low, agile crouch on short stout legs, the front left paw reaching, the long head low and turned to the camera, the very long thick tail trailing low for balance and curving up at the end.
- Expression: wide amber eyes with the pupils to the inside under brows lifting to the middle (curious), dark cheek stripes, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 15 | -4 to 4 | 6 to 12 |  |
| leg_hl | 1 to 4 | -4 to -1 | 0 to 5 | turned ry +14°; on body |
| leg_fl | 11 to 14 | -4 to -1 | 0 to 5 | turned ry -18°; on body |
| head | 15 to 22 | -4 to 4 | 9 to 16 | turned rx +3°, ry +8°, rz -14°; on body |
| muzzle | 22 to 24 | -2 to 2 | 9 to 12 | on head |
| ear_l | 17 to 18 | -4 to -3 | 16 to 18 | turned rx +10°; on head |
| tail | -7 to 0 | -2 to 2 | 8 to 11 | turned ry -8°, rz +12°; on body |
| tail_tip | -13 to -7 | -2 to 2 | 8 to 11 | turned ry +22°, rz +12°; on tail |
| leg_hr | 1 to 4 | 1 to 4 | 0 to 5 | turned ry -12°; on body |
| leg_fr | 11 to 14 | 1 to 4 | 0 to 5 | turned ry +12°; on body |
| ear_r | 17 to 18 | 3 to 4 | 16 to 18 | turned rx -14°, ry +8°; on head |

## Recognisable features (in order of importance)

1. large cloud-shaped blotches edged in dark brown-black
2. exceptionally long, thick tail nearly equal to body length
3. short, stout legs with large paws for gripping branches
4. elongated skull with distinct cheek stripes
5. pale creamy chest and underbelly

## Colour map

- `coat`: supple body, head, short stout legs and long thick tail
- `cloud`: large cloud-shaped dark-edged blotches on flanks and tail rings
- `belly`: chin, throat, chest and underbelly
- `muzzle`: pale muzzle and whisker area
- `white`: the white of each eye
- `eye`: amber-green pupils
- `cloud_in`: the darker insides of the clouds

## Photos used

- `assets/photos/01-side-profile.jpg`: adult clouded leopard profile reference (CC BY-SA 3.0)
