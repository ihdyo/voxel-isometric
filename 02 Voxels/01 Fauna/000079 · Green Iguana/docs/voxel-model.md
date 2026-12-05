# 000079 · Green Iguana · voxel brief

*Iguana iguana* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `scales` | `#00C950` | primary body / main colour |
| `crest` | `#BBF451` | crest |
| `dewlap` | `#00D492` | dewlap |
| `stripe` | `#404040` | stripe |
| `claw` | `#44403B` | claw |
| `eye` | `#171717` | eye |

Background (not modelled): `#A6E4C7` (soft mint).

## Size and pose

- Size: 38 × 15 × 13 voxels posed (L × W × H); longest side 38, budget 30–40 (target 35) from the real size 1.8 m (total length 1.5–2.0 m including the long banded whip-like tail).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: sun-loving and serene, a treetop herbivore.
- Pose: basking alertly with the head held high and turned to the camera, the comb of dorsal spines bristling along the back, the big dewlap hanging under the chin, the front left foot forward, the long dark-banded whip tail sweeping behind.
- Expression: bright alert eyes with a pale glint, the round cheek scale, a calm prehistoric smile, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, tail, tail_tip, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 13 | -4 to 4 | 4 to 11 |  |
| leg_hl | 1 to 4 | -6 to -4 | 0 to 4 | turned ry +12°; on body |
| leg_fl | 10 to 13 | -6 to -4 | 0 to 4 | turned ry -16°; on body |
| head | 13 to 18 | -3 to 3 | 1 to 11 | turned rx +3°, ry -10°, rz -14°; on body |
| tail | -9 to 0 | -2 to 2 | 4 to 8 | turned ry -4°, rz +14°; on body |
| tail_tip | -19 to -9 | -1 to 1 | 4 to 5 | turned ry -4°, rz +18°; on tail |
| leg_hr | 1 to 4 | 4 to 6 | 0 to 4 | turned ry -10°; on body |
| leg_fr | 10 to 13 | 4 to 6 | 0 to 4 | turned ry +10°; on body |

## Recognisable features (in order of importance)

1. row of tall comb-like dorsal spines
2. large hanging throat dewlap
3. long dark-banded whip tail
4. round cheek scale below the jaw
5. long toes with climbing claws

## Colour map

- `scales`: `#00C950`
- `crest`: `#BBF451`
- `dewlap`: `#00D492`
- `stripe`: `#404040`
- `claw`: `#44403B`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
