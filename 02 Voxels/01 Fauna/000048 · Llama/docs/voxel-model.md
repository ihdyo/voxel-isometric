# 000048 · Llama · voxel brief

*Lama glama* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#FEF3C6` | thick woolly cream fleece covering body, long neck and upper legs |
| `patch` | `#973C00` | warm chestnut-brown saddle patches on back and neck |
| `face` | `#44403B` | short-haired dark-grey muzzle, lower legs and inner ears |
| `pad` | `#57534D` | leathery two-toed foot pads |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#1C1917` | large dark long-lashed eyes |

Background (not modelled): `#C6B880` (soft straw).

## Size and pose

- Size: 26 × 12 × 37 voxels posed (L × W × H); longest side 37, budget 30–40 (target 35) from the real size 1.8 m (standing height at head about 1.7–1.8 m (body 1.2–2.2 m plus 20–25 cm tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: proud and composed, steady-footed pack companion of the high Andes.
- Pose: an upright, confident stride on long legs with knees, the front left foot forward with its knee folding, the level back, the tall woolly neck held straight, the head turned to the camera, the curved banana ears perked and leaning in, the short tail up.
- Expression: large dark eyes with the pupils to the inside under a level chestnut brow (composed), a little smile on the dark muzzle, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 15 | -5 to 5 | 12 to 19 |  |
| leg_hl | 1 to 3 | -5 to -3 | 6 to 11 | turned ry +14°; on body |
| shin_hl | 1 to 3 | -5 to -3 | 0 to 5 | turned ry -10°; on leg_hl |
| leg_fl | 12 to 14 | -5 to -3 | 6 to 11 | turned ry -16°; on body |
| shin_fl | 12 to 14 | -5 to -3 | 0 to 5 | turned ry +24°; on leg_fl |
| neck | 12 to 16 | -3 to 3 | 18 to 28 | turned ry -2°; on body |
| head | 13 to 20 | -4 to 4 | 27 to 32 | turned rx +3°, ry +2°, rz -14°; on neck |
| muzzle | 20 to 23 | -2 to 2 | 27 to 29 | on head |
| ear_l | 15 to 16 | -3 to -1 | 32 to 36 | turned rx +4°, ry -4°; on head |
| tail | -2 to 0 | -1 to 1 | 16 to 18 | turned ry +22°; on body |
| leg_hr | 1 to 3 | 3 to 5 | 6 to 11 | turned ry -12°; on body |
| shin_hr | 1 to 3 | 3 to 5 | 0 to 5 | on leg_hr |
| leg_fr | 12 to 14 | 3 to 5 | 6 to 11 | turned ry +10°; on body |
| shin_fr | 12 to 14 | 3 to 5 | 0 to 5 | on leg_fr |
| ear_r | 15 to 16 | 1 to 3 | 32 to 36 | turned rx -10°, ry +6°; on head |

## Recognisable features (in order of importance)

1. tall vertical neck covered in fluffy cream-and-chestnut fleece
2. distinctive long banana-shaped ears
3. clean short-haired dark muzzle and slender lower legs
4. level back without humps
5. two-toed padded camelid feet

## Colour map

- `coat`: thick woolly cream fleece covering body, long neck and upper legs
- `patch`: warm chestnut-brown saddle patches on back and neck
- `face`: short-haired dark-grey muzzle, lower legs and inner ears
- `pad`: leathery two-toed foot pads
- `white`: eye sclera highlight
- `eye`: large dark long-lashed eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult llama profile reference (CC0)
