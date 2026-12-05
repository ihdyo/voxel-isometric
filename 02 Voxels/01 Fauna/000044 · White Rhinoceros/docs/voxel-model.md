# 000044 · White Rhinoceros · voxel brief

*Ceratotherium simum* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#A6A09B` | massive barrel body, neck hump, square-lipped head and pillar legs |
| `shade` | `#79716B` | heavy skin folds around shoulders, thighs and inner ears |
| `horn` | `#FFFBEB` | long front keratin horn and shorter rear horn |
| `nail` | `#E7E5E4` | three broad pale toenails on each foot |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#171717` | small dark steady eyes |

Background (not modelled): `#B8D7FF` (soft periwinkle).

## Size and pose

- Size: 48 × 20 × 25 voxels posed (L × W × H); longest side 48, budget 42–56 (target 50) from the real size 4.2 m (lip to tail tip, about 4.2 m (body 3.4–4.2 m plus 50–70 cm tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, head, horn_2, muzzle, horn, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: stoic and peaceful, gentle giant of the short-grass plains.
- Pose: a heavy, unhurried grazing stride on thick pillar legs, the front left foot forward with its knee folding, the big long head low and turned to the camera, the long front horn and the shorter rear horn sweeping up, the nuchal hump high behind the head, the tail swishing.
- Expression: calm dark eyes on the sides of the head under a heavy lid, a contented wide square lip, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, head, horn_2, muzzle, horn, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 28 | -9 to 9 | 9 to 24 |  |
| leg_hl | 2 to 6 | -9 to -5 | 5 to 8 | turned ry +12°; on body |
| shin_hl | 2 to 6 | -9 to -5 | 0 to 4 | turned ry -8°; on leg_hl |
| leg_fl | 21 to 25 | -9 to -5 | 5 to 8 | turned ry -14°; on body |
| shin_fl | 21 to 25 | -9 to -5 | 0 to 4 | turned ry +20°; on leg_fl |
| head | 28 to 37 | -7 to 7 | 9 to 19 | turned rx +3°, ry +10°, rz -14°; on body |
| horn_2 | 34 to 36 | -1 to 1 | 19 to 22 | turned ry -8°; on head |
| muzzle | 37 to 41 | -7 to 7 | 8 to 14 | on head |
| horn | 39 to 41 | -1 to 1 | 14 to 22 | turned ry -10°; on muzzle |
| ear_l | 30 to 31 | -7 to -6 | 19 to 22 | turned rx +10°, ry -6°; on head |
| tail | -3 to 0 | 0 to 0 | 17 to 19 | turned ry -34°, rz +10°; on body |
| tail_tip | -5 to -3 | 0 to 0 | 17 to 19 | turned ry -6°; on tail |
| leg_hr | 2 to 6 | 5 to 9 | 5 to 8 | turned ry -10°; on body |
| shin_hr | 2 to 6 | 5 to 9 | 0 to 4 | on leg_hr |
| leg_fr | 21 to 25 | 5 to 9 | 5 to 8 | turned ry +10°; on body |
| shin_fr | 21 to 25 | 5 to 9 | 0 to 4 | on leg_fr |
| ear_r | 30 to 31 | 6 to 7 | 19 to 22 | turned rx -14°, ry +4°; on head |

## Recognisable features (in order of importance)

1. two keratin horns on the snout (long front horn, shorter rear horn)
2. distinctive muscular nuchal hump behind the head
3. wide, flat, square grazing lip
4. massive barrel body with vertical skin folds
5. four thick pillar legs with pale toenails

## Colour map

- `skin`: massive barrel body, neck hump, square-lipped head and pillar legs
- `shade`: heavy skin folds around shoulders, thighs and inner ears
- `horn`: long front keratin horn and shorter rear horn
- `nail`: three broad pale toenails on each foot
- `white`: eye sclera highlight
- `eye`: small dark steady eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult white rhinoceros profile reference (CC BY 4.0)
