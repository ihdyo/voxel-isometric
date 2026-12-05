# 000053 · American Bison · voxel brief

*Bison bison* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `shag` | `#1C1917` | massive woolly head, beard, shoulders and front legs |
| `coat` | `#973C00` | shorter golden-brown coat on back and hindquarters |
| `horn` | `#A6A09B` | short curved black-tipped horns |
| `hoof` | `#171717` | cloven hooves and nose |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils |

Background (not modelled): `#E3D59C` (soft straw).

## Size and pose

- Size: 41 × 17 × 31 voxels posed (L × W × H); longest side 41, budget 38–52 (target 45) from the real size 3.2 m (head-and-body length, 2.1–3.8 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, torso, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, horn_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, horn_r.

## Personality, pose and expression

- Personality: mighty and grounded, thunder of the open prairie.
- Pose: a heavy forward stance in two sections: the golden-brown hindquarters and the towering shaggy hump and cape over the shoulders, the front left hoof stepping forward, the huge bearded head lowered and turned to the camera, the short curved horns, the tufted tail flicking.
- Expression: determined white eyes with the pupils to the inside peeking out under the woolly brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `shake`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): torso, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, horn_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, horn_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 14 | -6 to 6 | 11 to 20 |  |
| torso | 13 to 27 | -8 to 8 | 10 to 29 | turned ry -4°; on body |
| leg_hl | 1 to 4 | -6 to -3 | 5 to 10 | turned ry +12°; on body |
| shin_hl | 1 to 4 | -6 to -3 | 0 to 4 | turned ry -8°; on leg_hl |
| leg_fl | 21 to 24 | -7 to -4 | 5 to 9 | turned ry -16°; on torso |
| shin_fl | 21 to 24 | -7 to -4 | 0 to 4 | turned ry +22°; on leg_fl |
| head | 26 to 33 | -5 to 5 | 6 to 19 | turned rx +3°, ry +14°, rz -14°; on torso |
| muzzle | 33 to 35 | -3 to 3 | 9 to 13 | on head |
| horn_l | 29 to 30 | -7 to -5 | 17 to 20 | turned ry -10°; on head |
| tail | -3 to 0 | 0 to 0 | 17 to 18 | turned ry -30°, rz +14°; on body |
| tail_tip | -5 to -3 | -1 to 1 | 16 to 18 | turned ry +14°, rz +10°; on tail |
| leg_hr | 1 to 4 | 3 to 6 | 5 to 10 | turned ry -12°; on body |
| shin_hr | 1 to 4 | 3 to 6 | 0 to 4 | on leg_hr |
| leg_fr | 21 to 24 | 4 to 7 | 5 to 9 | turned ry +10°; on torso |
| shin_fr | 21 to 24 | 4 to 7 | 0 to 4 | on leg_fr |
| horn_r | 29 to 30 | 5 to 7 | 17 to 20 | turned ry -10°; on head |

## Recognisable features (in order of importance)

1. the towering shaggy shoulder hump and woolly cape
2. the huge bearded head with short curved horns
3. the contrasting shorter tan hindquarters
4. four sturdy legs with cloven hooves
5. the tufted tail

## Colour map

- `shag`: massive woolly head, beard, shoulders and front legs
- `coat`: shorter golden-brown coat on back and hindquarters
- `horn`: short curved black-tipped horns
- `hoof`: cloven hooves and nose
- `white`: the white of each eye
- `eye`: the pupils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
