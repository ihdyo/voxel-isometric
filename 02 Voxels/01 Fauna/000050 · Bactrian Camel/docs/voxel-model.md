# 000050 · Bactrian Camel · voxel brief

*Camelus bactrianus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#973C00` | body, neck, head, legs and twin humps |
| `shag` | `#461901` | thick winter mane under the throat, shoulders and hump tips |
| `muzzle` | `#FEE685` | split upper lip, inner ears and foot pads |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils, long lashes and nostrils |

Background (not modelled): `#F4CC9E` (soft sand).

## Size and pose

- Size: 44 × 15 × 31 voxels posed (L × W × H); longest side 44, budget 38–52 (target 45) from the real size 3.2 m (head-and-body length, 2.25–3.5 m plus tail).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: steadfast and unhurried, a seasoned desert navigator.
- Pose: a measured desert stride on long legs with knees and broad padded feet, the front left foot forward with its knee folding, the two tall humps standing up, the neck dipping forward in an S and the head raised proudly and turned to the camera, the tufted tail hanging.
- Expression: calm half-lidded eyes under long dark lashes, a gentle closed smile on the split lip, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, neck, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 22 | -6 to 6 | 15 to 30 |  |
| leg_hl | 1 to 4 | -6 to -3 | 7 to 14 | turned ry +12°; on body |
| shin_hl | 1 to 5 | -7 to -3 | 0 to 6 | turned ry -8°; on leg_hl |
| leg_fl | 17 to 20 | -6 to -3 | 7 to 14 | turned ry -14°; on body |
| shin_fl | 17 to 21 | -7 to -3 | 0 to 6 | turned ry +22°; on leg_fl |
| neck | 20 to 27 | -4 to 4 | 15 to 23 | turned ry +18°; on body |
| head | 26 to 33 | -4 to 4 | 20 to 27 | turned rx +3°, ry -30°, rz -14°; on neck |
| muzzle | 33 to 36 | -3 to 3 | 20 to 24 | on head |
| ear_l | 27 to 28 | -4 to -4 | 27 to 29 | turned rx +10°; on head |
| tail | -4 to 0 | 0 to 0 | 21 to 22 | turned ry -36°, rz +8°; on body |
| tail_tip | -6 to -4 | -1 to 1 | 20 to 22 | turned ry -8°; on tail |
| leg_hr | 1 to 4 | 3 to 6 | 7 to 14 | turned ry -10°; on body |
| shin_hr | 1 to 5 | 3 to 7 | 0 to 6 | on leg_hr |
| leg_fr | 17 to 20 | 3 to 6 | 7 to 14 | turned ry +10°; on body |
| shin_fr | 17 to 21 | 3 to 7 | 0 to 6 | on leg_fr |
| ear_r | 27 to 28 | 4 to 4 | 27 to 29 | turned rx -12°; on head |

## Recognisable features (in order of importance)

1. the two tall dorsal humps
2. the curved S-shaped neck and shaggy throat mane
3. the split upper lip and long eyelashes
4. four sturdy legs with broad padded feet
5. the tufted tail

## Colour map

- `coat`: body, neck, head, legs and twin humps
- `shag`: thick winter mane under the throat, shoulders and hump tips
- `muzzle`: split upper lip, inner ears and foot pads
- `white`: the white of each eye
- `eye`: the pupils, long lashes and nostrils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
