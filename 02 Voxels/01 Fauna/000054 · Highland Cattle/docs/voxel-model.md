# 000054 · Highland Cattle · voxel brief

*Bos taurus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#CA3500` | long wavy ginger-red double coat |
| `fringe` | `#F54900` | shaggy forehead fringe (dossan) hanging over the eyes |
| `horn` | `#FEF3C6` | long wide-sweeping pale horns with dark tips |
| `muzzle` | `#FEE685` | broad wet pale nose and hooves |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils |

Background (not modelled): `#F7CBA0` (soft sand).

## Size and pose

- Size: 38 × 24 × 24 voxels posed (L × W × H); longest side 38, budget 34–46 (target 40) from the real size 2.4 m (head-and-body length, 2.0–2.5 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, horn_l, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, horn_r, ear_r.

## Personality, pose and expression

- Personality: gentle and cozy, unbothered by Scottish drizzle.
- Pose: a relaxed pasture stroll on stocky legs with knees, the front left hoof forward, the shaggy head turned to the camera and tilted a little, the wide pale horns sweeping out and up, the tufted tail swinging.
- Expression: one warm friendly eye peeking out under the thick ginger fringe (the other hidden), a broad happy smile under the pale nose, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, horn_l, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, horn_r, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 22 | -6 to 6 | 9 to 18 |  |
| leg_hl | 1 to 4 | -6 to -3 | 5 to 8 | turned ry +12°; on body |
| shin_hl | 1 to 4 | -6 to -3 | 0 to 4 | turned ry -8°; on leg_hl |
| leg_fl | 18 to 21 | -6 to -3 | 5 to 8 | turned ry -16°; on body |
| shin_fl | 18 to 21 | -6 to -3 | 0 to 4 | turned ry +22°; on leg_fl |
| head | 22 to 29 | -6 to 6 | 10 to 20 | turned rx +4°, ry +4°, rz -14°; on body |
| muzzle | 28 to 31 | -3 to 3 | 10 to 14 | on head |
| horn_l | 24 to 25 | -12 to -6 | 17 to 21 | turned rx -8°, rz +6°; on head |
| ear_l | 23 to 24 | -7 to -6 | 14 to 15 | turned rx -10°; on head |
| tail | -3 to 0 | 0 to 0 | 15 to 16 | turned ry -32°, rz +16°; on body |
| tail_tip | -5 to -3 | -1 to 1 | 14 to 16 | turned ry -6°, rz +8°; on tail |
| leg_hr | 1 to 4 | 3 to 6 | 5 to 8 | turned ry -12°; on body |
| shin_hr | 1 to 4 | 3 to 6 | 0 to 4 | on leg_hr |
| leg_fr | 18 to 21 | 3 to 6 | 5 to 8 | turned ry +10°; on body |
| shin_fr | 18 to 21 | 3 to 6 | 0 to 4 | on leg_fr |
| horn_r | 24 to 25 | 6 to 12 | 17 to 21 | turned rx +8°, rz -6°; on head |
| ear_r | 23 to 24 | 6 to 7 | 14 to 15 | turned rx +10°; on head |

## Recognisable features (in order of importance)

1. the shaggy ginger fringe (dossan) hanging over the eyes
2. the wide sweeping pale horns
3. the long wavy ginger-red coat
4. the broad pale muzzle
5. the stocky legs and tufted tail

## Colour map

- `coat`: long wavy ginger-red double coat
- `fringe`: shaggy forehead fringe (dossan) hanging over the eyes
- `horn`: long wide-sweeping pale horns with dark tips
- `muzzle`: broad wet pale nose and hooves
- `white`: the white of each eye
- `eye`: the pupils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
