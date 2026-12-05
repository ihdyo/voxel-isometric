# 000036 · Binturong · voxel brief

*Arctictis binturong* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#292524` | shaggy body, thick prehensile tail, short legs and head |
| `frost` | `#A6A09B` | silver-grey frosted guard hairs across shoulders, head and flanks |
| `ear` | `#F5F5F4` | white-rimmed rounded ears with long dark ear tufts |
| `muzzle` | `#79716B` | grizzled grey-brown muzzle and long white whiskers |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#BB4D00` | warm reddish-brown pupils |

Background (not modelled): `#ADE4C0` (soft leaf green).

## Size and pose

- Size: 37 × 13 × 21 voxels posed (L × W × H); longest side 37, budget 29–39 (target 34) from the real size 1.65 m (nose to tail tip, about 1.65 m (body 61–96 cm plus thick prehensile tail 56–89 cm per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: unhurried and mellow, ambling along high rainforest boughs.
- Pose: a low, heavy-footed amble on short sturdy legs, the front left paw forward, the frosted head turned to the camera, the long thick prehensile tail trailing behind and curling down at the tip.
- Expression: warm reddish-brown eyes with the pupils to the inside under bushy pale brows, a mellow half smile on the grizzled muzzle, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 14 | -5 to 5 | 5 to 12 |  |
| leg_hl | 1 to 4 | -5 to -3 | 0 to 4 | turned ry +12°; on body |
| leg_fl | 10 to 13 | -5 to -3 | 0 to 4 | turned ry -16°; on body |
| head | 14 to 20 | -5 to 5 | 8 to 15 | turned rx +3°, ry +6°, rz -14°; on body |
| muzzle | 20 to 23 | -2 to 2 | 8 to 11 | on head |
| ear_l | 15 to 16 | -5 to -4 | 15 to 19 | turned rx +12°; on head |
| tail | -7 to 0 | -2 to 2 | 6 to 10 | turned ry +4°, rz +12°; on body |
| tail_tip | -12 to -7 | -1 to 1 | 6 to 8 | turned ry -32°, rz +14°; on tail |
| leg_hr | 1 to 4 | 3 to 5 | 0 to 4 | turned ry -12°; on body |
| leg_fr | 10 to 13 | 3 to 5 | 0 to 4 | turned ry +10°; on body |
| ear_r | 15 to 16 | 4 to 5 | 15 to 19 | turned rx -16°, ry +6°; on head |

## Recognisable features (in order of importance)

1. long, muscular, thick-based prehensile tail curled at the tip
2. shaggy black coat frosted with silver-grey guard hairs
3. white-rimmed rounded ears with long black hair tufts
4. short, sturdy legs with broad plantigrade paws
5. grizzled pale muzzle

## Colour map

- `coat`: shaggy body, thick prehensile tail, short legs and head
- `frost`: silver-grey frosted guard hairs across shoulders, head and flanks
- `ear`: white-rimmed rounded ears with long dark ear tufts
- `muzzle`: grizzled grey-brown muzzle and long white whiskers
- `white`: eye sclera highlight
- `eye`: warm reddish-brown pupils

## Photos used

- `assets/photos/01-side-profile.jpg`: adult binturong profile reference (CC BY 3.0)
