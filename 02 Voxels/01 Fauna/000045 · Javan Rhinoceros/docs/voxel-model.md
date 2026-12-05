# 000045 · Javan Rhinoceros · voxel brief

*Rhinoceros sondaicus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#A6A09B` | dusky grey mosaic-textured skin plates on torso, head and legs |
| `fold` | `#57534D` | deep armor-like skin folds across neck, shoulders, back and rump |
| `horn` | `#FEF3C6` | single short horn on adult males |
| `nail` | `#E7E5E4` | three pale toenails per foot |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#171717` | small dark eyes |

Background (not modelled): `#A7E4C6` (soft mint).

## Size and pose

- Size: 45 × 17 × 22 voxels posed (L × W × H); longest side 45, budget 39–53 (target 46) from the real size 3.5 m (lip to tail tip, about 3.5 m (body 3.1–3.2 m plus 60–70 cm tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, horn, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: quiet and elusive, ancient forest wanderer of Ujung Kulon.
- Pose: a steady rainforest stride on pillar legs, the front left foot forward with its knee folding, the big head turned to the camera and reaching a little up to browse, the single short horn on the nose, the pointed upper lip out, the ears up.
- Expression: calm dark eyes on the sides of the head under a heavy fold, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `reach`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, horn, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 26 | -8 to 8 | 8 to 19 |  |
| leg_hl | 2 to 6 | -8 to -4 | 4 to 7 | turned ry +12°; on body |
| shin_hl | 2 to 6 | -8 to -4 | 0 to 3 | turned ry -8°; on leg_hl |
| leg_fl | 20 to 24 | -8 to -4 | 4 to 7 | turned ry -16°; on body |
| shin_fl | 20 to 24 | -8 to -4 | 0 to 3 | turned ry +22°; on leg_fl |
| head | 26 to 34 | -6 to 6 | 8 to 17 | turned rx +3°, ry -4°, rz -14°; on body |
| muzzle | 34 to 39 | -4 to 4 | 7 to 12 | on head |
| horn | 35 to 37 | -1 to 1 | 12 to 16 | turned ry -8°; on muzzle |
| ear_l | 28 to 29 | -6 to -5 | 17 to 20 | turned rx +8°, ry -4°; on head |
| tail | -3 to 0 | 0 to 0 | 15 to 17 | turned ry -32°, rz +10°; on body |
| tail_tip | -5 to -3 | 0 to 0 | 15 to 17 | turned ry -6°; on tail |
| leg_hr | 2 to 6 | 4 to 8 | 4 to 7 | turned ry -12°; on body |
| shin_hr | 2 to 6 | 4 to 8 | 0 to 3 | on leg_hr |
| leg_fr | 20 to 24 | 4 to 8 | 4 to 7 | turned ry +10°; on body |
| shin_fr | 20 to 24 | 4 to 8 | 0 to 3 | on leg_fr |
| ear_r | 28 to 29 | 5 to 6 | 17 to 20 | turned rx -12°, ry +6°; on head |

## Recognisable features (in order of importance)

1. deep armor-like skin folds forming a saddle over the shoulders and back
2. single short keratin horn (unlike two-horned African rhinos)
3. pointed, prehensile upper lip for browsing forest twigs
4. sturdy pillar legs with three pale toenails
5. dusky slate-grey skin

## Colour map

- `skin`: dusky grey mosaic-textured skin plates on torso, head and legs
- `fold`: deep armor-like skin folds across neck, shoulders, back and rump
- `horn`: single short horn on adult males
- `nail`: three pale toenails per foot
- `white`: eye sclera highlight
- `eye`: small dark eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult javan rhinoceros profile reference (CC BY 3.0)
