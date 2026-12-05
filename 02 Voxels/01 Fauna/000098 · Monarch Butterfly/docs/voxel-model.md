# 000098 · Monarch Butterfly · voxel brief

*Danaus plexippus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `wing` | `#FF6900` | primary body / main colour |
| `vein` | `#171717` | vein |
| `spot` | `#FAFAF9` | spot |
| `body` | `#171717` | body |
| `eye` | `#171717` | eye |

Background (not modelled): `#E3D59C` (soft straw).

## Size and pose

- Size: 15 × 17 × 8 voxels posed (L × W × H); longest side 17, budget 16–18 (target 16) from the real size 0.1 m (wingspan 8.9–10.2 cm).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: buoyant and tireless, a long-distance sky traveler.
- Pose: gliding with the broad patterned wings spread open in a gentle V, the clubbed antennae swept forward, the head turned to the camera, the tiny legs tucked.
- Expression: large dark compound eyes with a white glint, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, wing_l, head, horn_l, leg_r, wing_r, horn_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 5 to 5 | -1 to -1 | 0 to 1 | on body |
| body | 0 to 7 | -1 to 1 | 2 to 3 |  |
| wing_l | -1 to 9 | -8 to -2 | 3 to 3 | turned rx -14°; on body |
| head | 7 to 9 | -1 to 1 | 2 to 4 | turned rx +3°, rz -14°; on body |
| horn_l | 9 to 13 | -1 to -1 | 4 to 6 | turned rx +10°, ry -10°; on head |
| leg_r | 5 to 5 | 1 to 1 | 0 to 1 | on body |
| wing_r | -1 to 9 | 2 to 8 | 3 to 3 | turned rx +14°; on body |
| horn_r | 9 to 13 | 1 to 1 | 4 to 6 | turned rx -10°, ry -10°; on head |

## Recognisable features (in order of importance)

1. vivid orange wings with bold black veins
2. black wing borders dotted with double rows of white spots
3. white-spotted black body
4. slender clubbed antennae
5. broad forewings and rounded hindwings

## Colour map

- `wing`: `#FF6900`
- `vein`: `#171717`
- `spot`: `#FAFAF9`
- `body`: `#171717`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
