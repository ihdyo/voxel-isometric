# 000043 · Spectral Tarsier · voxel brief

*Tarsius tarsier* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#A6A09B` | soft velvety grey-buff fur on body, head and limbs |
| `ear` | `#FFCCD3` | large thin membranous bat-like ears |
| `belly` | `#E7E5E4` | pale buff chest and underbelly |
| `finger` | `#FFA1AD` | elongated suction-pad fingers, toes and naked tail shaft |
| `white` | `#FAFAF9` | eye sclera rim |
| `eye` | `#FE9A00` | enormous golden-amber nocturnal eyes |
| `pupil` | `#1C1917` | the big dark pupils and the tiny mouth |

Background (not modelled): `#C7D2FD` (soft lavender).

## Size and pose

- Size: 21 × 14 × 19 voxels posed (L × W × H); longest side 21, budget 16–21 (target 18) from the real size 0.35 m (nose to tail tip, about 0.35 m (body 9.5–14 cm plus 20–26 cm tufted tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, head, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: wide-eyed and spring-loaded, tiny nocturnal acrobat of Sulawesi.
- Pose: crouched on all fours and ready to leap: the long hind legs folded at the flanks over their long feet, the thin arms in front, the huge round head turned to the camera, the big ears spread, the thin tufted tail held up behind.
- Expression: enormous golden eyes with big dark pupils and a white glint, a tiny surprised mouth, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: hopper; actions: `pose`, `idle`, `hop`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, head, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 5 | -3 to 3 | 3 to 8 |  |
| leg_hl | 0 to 3 | -4 to -3 | 2 to 7 | on body |
| shin_hl | -1 to 4 | -4 to -3 | 0 to 1 | on leg_hl |
| leg_fl | 5 to 6 | -3 to -2 | 0 to 2 | turned ry -20°; on body |
| head | 4 to 10 | -5 to 5 | 7 to 13 | turned rx +3°, ry -6°, rz -14°; on body |
| ear_l | 6 to 7 | -5 to -3 | 13 to 17 | turned rx +20°; on head |
| tail | -6 to 0 | 0 to 0 | 4 to 4 | turned ry +26°, rz +10°; on body |
| tail_tip | -9 to -6 | -1 to 1 | 3 to 5 | turned ry +14°; on tail |
| leg_hr | 0 to 3 | 3 to 4 | 2 to 7 | on body |
| shin_hr | -1 to 4 | 3 to 4 | 0 to 1 | on leg_hr |
| leg_fr | 5 to 6 | 2 to 3 | 0 to 2 | on body |
| ear_r | 6 to 7 | 3 to 5 | 13 to 17 | turned rx -26°, ry +8°; on head |

## Recognisable features (in order of importance)

1. enormous forward-facing golden eyes
2. large thin membranous ears
3. long elongated hind legs and slender pad-tipped fingers
4. long thin naked tail with a furry tuft at the tip
5. compact round body covered in velvety grey-buff fur

## Colour map

- `coat`: soft velvety grey-buff fur on body, head and limbs
- `ear`: large thin membranous bat-like ears
- `belly`: pale buff chest and underbelly
- `finger`: elongated suction-pad fingers, toes and naked tail shaft
- `white`: eye sclera rim
- `eye`: enormous golden-amber nocturnal eyes
- `pupil`: the big dark pupils and the tiny mouth

## Photos used

- `assets/photos/01-side-profile.jpg`: adult spectral tarsier profile reference (CC BY 2.0)
