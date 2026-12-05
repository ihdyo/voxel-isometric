# 000042 · Proboscis Monkey · voxel brief

*Nasalis larvatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#FF6900` | cinnamon-orange cap, back and shoulders |
| `face` | `#FFA1AD` | pinkish-tan bare face and famous oversized pendulous nose |
| `pants` | `#E7E5E4` | pale grey-white lower limbs and long white tail |
| `belly` | `#FEF3C6` | creamy-buff pot-belly and chest |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#1C1917` | dark round eyes |

Background (not modelled): `#9DE5D6` (soft mint).

## Size and pose

- Size: 34 × 11 × 20 voxels posed (L × W × H); longest side 34, budget 27–37 (target 32) from the real size 1.35 m (head to tail tip, about 1.35 m for an adult male (body 66–76 cm plus 55–75 cm white tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, nose, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: quirky and noble, proud river-bank sentinel of Borneo.
- Pose: on all four pale legs with the round pot-belly hanging below, the front left hand forward, the cinnamon-capped head turned to the camera with the big pendulous nose drooping over the mouth, the long white tail curving down behind.
- Expression: calm dark eyes with the pupils to the inside under a level russet brow, a wry little smile half hidden under the nose, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, nose, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 13 | -4 to 4 | 6 to 14 |  |
| leg_hl | 1 to 3 | -4 to -2 | 0 to 7 | turned ry +14°; on body |
| leg_fl | 10 to 12 | -4 to -2 | 0 to 7 | turned ry -16°; on body |
| head | 13 to 18 | -4 to 4 | 12 to 19 | turned rx +3°, ry +4°, rz -14°; on body |
| nose | 18 to 21 | -1 to 1 | 11 to 14 | turned ry +10°; on head |
| ear_l | 15 to 16 | -5 to -4 | 15 to 16 | on head |
| tail | -7 to 0 | -1 to 1 | 11 to 12 | turned ry -30°, rz +8°; on body |
| tail_tip | -13 to -7 | -1 to 1 | 11 to 12 | turned ry +24°, rz +6°; on tail |
| leg_hr | 1 to 3 | 2 to 4 | 0 to 7 | turned ry -14°; on body |
| leg_fr | 10 to 12 | 2 to 4 | 0 to 7 | turned ry +12°; on body |
| ear_r | 15 to 16 | 4 to 5 | 15 to 16 | on head |

## Recognisable features (in order of importance)

1. large, bulbous, pendulous pinkish-tan nose
2. cinnamon-orange cap and mantle over pale grey limbs
3. prominent rounded pot-belly from its four-chambered stomach
4. long, slender white tail
5. pinkish bare face framed by buff cheek fur

## Colour map

- `coat`: cinnamon-orange cap, back and shoulders
- `face`: pinkish-tan bare face and famous oversized pendulous nose
- `pants`: pale grey-white lower limbs and long white tail
- `belly`: creamy-buff pot-belly and chest
- `white`: eye sclera highlight
- `eye`: dark round eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult proboscis monkey profile reference (CC BY 4.0)
