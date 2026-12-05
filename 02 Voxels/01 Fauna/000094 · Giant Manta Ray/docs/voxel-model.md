# 000094 · Giant Manta Ray · voxel brief

*Mobula birostris* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#171717` | primary body / main colour |
| `shoulder` | `#E7E5E4` | shoulder |
| `belly` | `#FAFAF9` | belly |
| `spot` | `#404040` | spot |
| `eye` | `#171717` | eye |

Background (not modelled): `#C7D2FD` (soft lavender).

## Size and pose

- Size: 38 × 51 × 6 voxels posed (L × W × H); longest side 51, budget 48–56 (target 56) from the real size 7.0 m (disc width (wingspan) 4.5–7 m (largest ray species in the world)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: graceful and curious, a flying wing of the reef.
- Pose: soaring with the wide triangular wings spread and arched gently up, the two cephalic fins curled forward beside the mouth, the head turned to the camera, the long whip tail trailing.
- Expression: wide-set eyes with a white rim on the sides of the head, the broad dark mouth, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): wing_l, head, horn_l, tail, tail_tip, wing_r, horn_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 12 | -5 to 5 | 0 to 3 |  |
| wing_l | 0 to 12 | -25 to -6 | 1 to 2 | turned rx -10°; on body |
| head | 12 to 15 | -4 to 4 | 0 to 3 | turned rx +2°, rz -12°; on body |
| horn_l | 15 to 17 | -5 to -4 | 0 to 2 | turned rz +10°; on head |
| tail | -9 to 0 | 0 to 0 | 1 to 1 | turned rz +6°; on body |
| tail_tip | -19 to -9 | 0 to 0 | 1 to 1 | turned rz +10°; on tail |
| wing_r | 0 to 12 | 6 to 25 | 1 to 2 | turned rx +10°; on body |
| horn_r | 15 to 17 | 4 to 5 | 0 to 2 | turned rz -10°; on head |

## Recognisable features (in order of importance)

1. broad triangular wing-like pectoral fins
2. two forward-curled cephalic fins flanking the mouth
3. jet-black back with white shoulder patches
4. white spotted underbelly
5. long slender whip-like tail

## Colour map

- `back`: `#171717`
- `shoulder`: `#E7E5E4`
- `belly`: `#FAFAF9`
- `spot`: `#404040`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
