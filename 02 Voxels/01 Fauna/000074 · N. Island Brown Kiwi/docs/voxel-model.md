# 000074 · N. Island Brown Kiwi · voxel brief

*Apteryx mantelli* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `plumage` | `#7B3306` | streaked chestnut-brown hair-like plumage |
| `shade` | `#44403B` | darker back and rump feather tips |
| `beak` | `#FEF3C6` | long slender ivory-cream probing bill |
| `leg` | `#79716B` | short stout grey-brown legs and four-toed feet |
| `eye` | `#171717` | small dark button eyes and whisker bristles |

Background (not modelled): `#CADEA8` (soft lime green).

## Size and pose

- Size: 20 × 9 × 13 voxels posed (L × W × H); longest side 20, budget 16–22 (target 19) from the real size 0.4 m (body length 35–45 cm).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, foot_l, leg_r, foot_r, body, head, beak.

## Personality, pose and expression

- Personality: curious and endearing, whisker-twitching midnight forager.
- Pose: a low bustling waddle on short stout legs, the left foot stepping forward, the pear-shaped tailless body pitched forward, the small head turned to the camera and the extremely long ivory bill probing downward.
- Expression: tiny bright black button eyes with a pale glint and the cat-like bristles at the base of the bill, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, foot_l, leg_r, foot_r, head, beak.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 4 to 5 | -2 to -2 | 1 to 4 | turned ry -16°; on body |
| foot_l | 3 to 7 | -2 to -2 | 0 to 0 | on leg_l |
| leg_r | 4 to 5 | 2 to 2 | 1 to 4 | turned ry +10°; on body |
| foot_r | 3 to 7 | 2 to 2 | 0 to 0 | on leg_r |
| body | 0 to 9 | -4 to 4 | 4 to 12 |  |
| head | 9 to 12 | -3 to 3 | 7 to 11 | turned rx +3°, ry +8°, rz -14°; on body |
| beak | 12 to 19 | 0 to 0 | 8 to 9 | turned ry +14°; on head |

## Recognisable features (in order of importance)

1. the pear-shaped tailless body covered in streaked brown plumage
2. the extremely long slender ivory-cream bill
3. the short stout grey-brown legs
4. the tiny dark eyes and sensory whiskers
5. the hidden vestigial wings

## Colour map

- `plumage`: streaked chestnut-brown hair-like plumage
- `shade`: darker back and rump feather tips
- `beak`: long slender ivory-cream probing bill
- `leg`: short stout grey-brown legs and four-toed feet
- `eye`: small dark button eyes and whisker bristles

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
