# 000051 · Moose · voxel brief

*Alces alces* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#292524` | body, neck, head and humped shoulders |
| `antler` | `#FEF3C6` | broad palmate antlers |
| `leg` | `#D6D3D1` | long pale lower legs |
| `muzzle` | `#44403B` | overhanging bulbous snout and throat bell |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils and nostrils |

Background (not modelled): `#A2DEFD` (soft sky blue).

## Size and pose

- Size: 39 × 26 × 37 voxels posed (L × W × H); longest side 39, budget 37–49 (target 43) from the real size 2.9 m (head-and-body length, 2.4–3.1 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, horn_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r, horn_r.

## Personality, pose and expression

- Personality: dignified and tranquil, lord of the misty northern marsh.
- Pose: a high-stepping wade on very long pale legs with knees, the front left hoof lifted high with its knee folding, the tall humped shoulders, the head turned to the camera under the huge palmate antlers tilted forward, the throat bell hanging.
- Expression: steady dark eyes with the pupils to the inside under thick level brows, a mild closed mouth under the big overhanging muzzle, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, horn_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r, horn_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 23 | -7 to 7 | 18 to 30 |  |
| leg_hl | 1 to 4 | -7 to -4 | 10 to 17 | turned ry +12°; on body |
| shin_hl | 1 to 4 | -7 to -4 | 0 to 9 | turned ry -8°; on leg_hl |
| leg_fl | 18 to 21 | -7 to -4 | 10 to 17 | turned ry -22°; on body |
| shin_fl | 18 to 21 | -7 to -4 | 0 to 9 | turned ry +34°; on leg_fl |
| head | 23 to 30 | -4 to 4 | 17 to 28 | turned rx +3°, ry +8°, rz -14°; on body |
| muzzle | 30 to 35 | -3 to 3 | 20 to 25 | turned ry +6°; on head |
| ear_l | 25 to 26 | -6 to -4 | 28 to 29 | turned rx +10°; on head |
| horn_l | 24 to 26 | -11 to -3 | 28 to 36 | turned rx +12°, ry +8°; on head |
| tail | -2 to 0 | -1 to 1 | 23 to 25 | turned ry -20°; on body |
| leg_hr | 1 to 4 | 4 to 7 | 10 to 17 | turned ry -12°; on body |
| shin_hr | 1 to 4 | 4 to 7 | 0 to 9 | on leg_hr |
| leg_fr | 18 to 21 | 4 to 7 | 10 to 17 | turned ry +10°; on body |
| shin_fr | 18 to 21 | 4 to 7 | 0 to 9 | on leg_fr |
| ear_r | 25 to 26 | 4 to 6 | 28 to 29 | turned rx -10°; on head |
| horn_r | 24 to 26 | 3 to 11 | 28 to 36 | turned rx -12°, ry +8°; on head |

## Recognisable features (in order of importance)

1. the huge broad palmate antlers
2. the long overhanging snout and dangling throat bell
3. the tall humped shoulders
4. the very long pale lower legs
5. the stubby tail

## Colour map

- `coat`: body, neck, head and humped shoulders
- `antler`: broad palmate antlers
- `leg`: long pale lower legs
- `muzzle`: overhanging bulbous snout and throat bell
- `white`: the white of each eye
- `eye`: the pupils and nostrils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
