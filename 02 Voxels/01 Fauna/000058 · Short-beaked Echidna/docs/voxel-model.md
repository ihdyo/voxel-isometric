# 000058 · Short-beaked Echidna · voxel brief

*Tachyglossus aculeatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#292524` | coarse dark-brown fur beneath the spines |
| `spine` | `#FEF3C6` | long cream-yellow keratin spines with dark tips |
| `snout` | `#44403B` | slender tubular snout and stout digging claws |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils and nostrils |

Background (not modelled): `#DED69D` (soft straw).

## Size and pose

- Size: 21 × 11 × 9 voxels posed (L × W × H); longest side 21, budget 17–23 (target 20) from the real size 0.45 m (total length, 35–53 cm).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, snout, tail, leg_hr, leg_fr.

## Personality, pose and expression

- Personality: shy and tenacious, a walking pincushion with a curious nose.
- Pose: a low waddle on stout clawed feet, the front left foot forward, the dome of spines bristling in neat rows, the small head turned to the camera with the long tubular snout angled down to sniff out an anthill, the spiky tail tuft up.
- Expression: tiny bright eyes with a white glint at the base of the snout, a determined little brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, snout, tail, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 11 | -5 to 5 | 2 to 8 |  |
| leg_hl | 1 to 3 | -4 to -3 | 0 to 1 | turned ry +14°; on body |
| leg_fl | 8 to 10 | -4 to -3 | 0 to 1 | turned ry -18°; on body |
| head | 11 to 13 | -2 to 2 | 2 to 6 | turned rx +3°, ry +6°, rz -14°; on body |
| snout | 13 to 18 | -1 to 1 | 2 to 3 | turned ry +12°; on head |
| tail | -2 to 0 | -1 to 1 | 5 to 6 | turned ry +24°; on body |
| leg_hr | 1 to 3 | 3 to 4 | 0 to 1 | turned ry -12°; on body |
| leg_fr | 8 to 10 | 3 to 4 | 0 to 1 | turned ry +12°; on body |

## Recognisable features (in order of importance)

1. the dome of long cream-and-black spines
2. the long slender tubular snout
3. the stout clawed feet
4. the low rounded body
5. the spiky tail tuft

## Colour map

- `coat`: coarse dark-brown fur beneath the spines
- `spine`: long cream-yellow keratin spines with dark tips
- `snout`: slender tubular snout and stout digging claws
- `white`: the white of each eye
- `eye`: the pupils and nostrils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
