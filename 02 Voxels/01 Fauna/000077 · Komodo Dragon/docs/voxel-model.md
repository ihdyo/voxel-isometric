# 000077 · Komodo Dragon · voxel brief

*Varanus komodoensis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `scales` | `#57534D` | primary body / main colour |
| `shade` | `#44403B` | shade |
| `belly` | `#A6A09B` | belly |
| `claw` | `#262626` | claw |
| `tongue` | `#FFD230` | tongue |
| `eye` | `#171717` | eye |

Background (not modelled): `#F4CC9E` (soft sand).

## Size and pose

- Size: 48 × 17 × 12 voxels posed (L × W × H); longest side 48, budget 37–49 (target 43) from the real size 3.0 m (total length 2–3 m from snout to tail tip (heaviest living lizard)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, sniff).

## Personality, pose and expression

- Personality: ancient and formidable, an unhurried island apex predator.
- Pose: striding low on bowed muscular legs, the front left foot forward, the broad armoured head turned to the camera, the forked yellow tongue flicking out, the heavy tail curving behind.
- Expression: calm, watchful dark eyes under heavy lids, the long reptile smile along the jaw, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, snout, tongue, tail, tail_tip, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 16 | -5 to 5 | 4 to 10 |  |
| leg_hl | 2 to 5 | -8 to -5 | 0 to 6 | turned ry +14°; on body |
| leg_fl | 12 to 15 | -8 to -5 | 0 to 6 | turned ry -18°; on body |
| head | 16 to 23 | -4 to 4 | 5 to 10 | turned rx +3°, ry +2°, rz -14°; on body |
| snout | 23 to 27 | -3 to 3 | 5 to 8 | on head |
| tongue | 27 to 31 | -1 to 1 | 6 to 6 | turned ry +6°; on snout |
| tail | -9 to 0 | -3 to 3 | 4 to 8 | turned ry -4°, rz +16°; on body |
| tail_tip | -16 to -9 | -2 to 2 | 4 to 6 | turned ry -4°, rz +18°; on tail |
| leg_hr | 2 to 5 | 5 to 8 | 0 to 6 | turned ry -12°; on body |
| leg_fr | 12 to 15 | 5 to 8 | 0 to 6 | turned ry +12°; on body |

## Recognisable features (in order of importance)

1. heavy muscular tail nearly half its length
2. broad armored head with forked yellow tongue
3. bowed muscular legs with curved claws
4. textured charcoal-brown osteoderm scales
5. thick, low-slung torso

## Colour map

- `scales`: `#57534D`
- `shade`: `#44403B`
- `belly`: `#A6A09B`
- `claw`: `#262626`
- `tongue`: `#FFD230`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
