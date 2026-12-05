# 000047 · Okapi · voxel brief

*Okapia johnstoni* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#7B3306` | velvety dark chestnut-chocolate torso, neck and upper thighs |
| `stripe` | `#FAFAF9` | horizontal white zebra-like stripes on hindquarters and forelegs |
| `sock` | `#F5F5F4` | white lower legs above dark fetlocks |
| `face` | `#D6D3D1` | pale silver-grey cheeks, muzzle and throat |
| `horn` | `#44403B` | skin-covered ossicones on males and large mobile ears |
| `eye` | `#1C1917` | large dark gentle eyes |

Background (not modelled): `#ADE4C0` (soft leaf green).

## Size and pose

- Size: 32 × 15 × 37 voxels posed (L × W × H); longest side 37, budget 34–46 (target 40) from the real size 2.4 m (nose to tail tip, about 2.4 m (body 1.9–2.5 m plus 30–42 cm tufted tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, horn_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r, horn_r.

## Personality, pose and expression

- Personality: elusive and gentle, secret forest cousin of the giraffe.
- Pose: a quiet, graceful step on long legs with knees, the front left hoof forward with its knee folding, the back sloping down from the shoulders, the tall neck upright, the pale-faced head turned to the camera, the big ears out, the tufted tail hanging.
- Expression: large dark eyes with a pale glint on the pale grey face, a gentle closed smile, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `reach`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, horn_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r, horn_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 18 | -5 to 5 | 13 to 23 |  |
| leg_hl | 1 to 3 | -5 to -3 | 7 to 12 | turned ry +14°; on body |
| shin_hl | 1 to 3 | -5 to -3 | 0 to 6 | turned ry -10°; on leg_hl |
| leg_fl | 15 to 17 | -5 to -3 | 7 to 12 | turned ry -16°; on body |
| shin_fl | 15 to 17 | -5 to -3 | 0 to 6 | turned ry +24°; on leg_fl |
| neck | 15 to 18 | -3 to 3 | 21 to 29 | turned ry -4°; on body |
| head | 15 to 22 | -4 to 4 | 29 to 34 | turned rx +3°, ry +4°, rz -14°; on neck |
| muzzle | 22 to 24 | -2 to 2 | 29 to 31 | on head |
| ear_l | 18 to 19 | -6 to -4 | 33 to 35 | turned rx +22°, ry -4°; on head |
| horn_l | 18 to 18 | -2 to -2 | 34 to 36 | on head |
| tail | -5 to 0 | 0 to 0 | 19 to 20 | turned ry -36°, rz +10°; on body |
| tail_tip | -8 to -5 | -1 to 1 | 18 to 20 | turned ry -10°; on tail |
| leg_hr | 1 to 3 | 3 to 5 | 7 to 12 | turned ry -12°; on body |
| shin_hr | 1 to 3 | 3 to 5 | 0 to 6 | on leg_hr |
| leg_fr | 15 to 17 | 3 to 5 | 7 to 12 | turned ry +10°; on body |
| shin_fr | 15 to 17 | 3 to 5 | 0 to 6 | on leg_fr |
| ear_r | 18 to 19 | 4 to 6 | 33 to 35 | turned rx -14°, ry +4°; on head |
| horn_r | 18 to 18 | 2 to 2 | 34 to 36 | on head |

## Recognisable features (in order of importance)

1. velvety dark chocolate-brown body contrasting with white-striped rump and white lower legs
2. sloping giraffe-like back and tall graceful neck
3. pale silver-grey cheeks and tapering muzzle
4. large mobile ears and short skin-covered ossicone horns
5. slender tufted tail

## Colour map

- `coat`: velvety dark chestnut-chocolate torso, neck and upper thighs
- `stripe`: horizontal white zebra-like stripes on hindquarters and forelegs
- `sock`: white lower legs above dark fetlocks
- `face`: pale silver-grey cheeks, muzzle and throat
- `horn`: skin-covered ossicones on males and large mobile ears
- `eye`: large dark gentle eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult okapi profile reference (CC0)
