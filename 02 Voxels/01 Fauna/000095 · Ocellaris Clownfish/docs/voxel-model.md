# 000095 · Ocellaris Clownfish · voxel brief

*Amphiprion ocellaris* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#FF6900` | primary body / main colour |
| `stripe` | `#FAFAF9` | stripe |
| `outline` | `#171717` | outline |
| `iris` | `#FFB900` | iris |
| `eye` | `#171717` | eye |

Background (not modelled): `#F4CC9E` (soft sand).

## Size and pose

- Size: 16 × 10 × 11 voxels posed (L × W × H); longest side 16, budget 16–18 (target 16) from the real size 0.11 m (total length 8–11 cm).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: lively and plucky, a colorful reef guardian.
- Pose: darting forward, the rounded pectoral fins flared, the notched two-part dorsal fin up, the head turned to the camera, the rounded fan tail curving.
- Expression: bright orange-rimmed eyes with a dark pupil to the inside, a cheerful little open mouth, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`; options: {"tail_side": 1}.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): flipper_l, head, tail, tail_tip, flipper_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 5 | -2 to 2 | 0 to 10 |  |
| flipper_l | 4 to 6 | -4 to -3 | 3 to 5 | turned rz +20°; on body |
| head | 5 to 10 | -2 to 2 | 2 to 8 | turned rx +3°, rz -14°; on body |
| tail | -2 to 0 | -1 to 1 | 2 to 7 | turned rz +10°; on body |
| tail_tip | -5 to -2 | 0 to 0 | 1 to 8 | turned rz +12°; on tail |
| flipper_r | 4 to 6 | 3 to 4 | 3 to 5 | turned rz -20°; on body |

## Recognisable features (in order of importance)

1. vivid orange body with three white vertical bands
2. thin black outlines bordering the white stripes and fins
3. rounded paddle-like pectoral fins
4. notched two-part dorsal fin
5. rounded fan tail

## Colour map

- `body`: `#FF6900`
- `stripe`: `#FAFAF9`
- `outline`: `#171717`
- `iris`: `#FFB900`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
