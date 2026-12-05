# 000085 · Japan Giant Salamander · voxel brief

*Andrias japonicus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#7B3306` | primary body / main colour |
| `mottle` | `#292524` | mottle |
| `fold` | `#44403B` | fold |
| `belly` | `#A6A09B` | belly |
| `eye` | `#171717` | eye |

Background (not modelled): `#9DE5D6` (soft mint).

## Size and pose

- Size: 36 × 20 × 6 voxels posed (L × W × H); longest side 36, budget 27–37 (target 32) from the real size 1.4 m (total length 1.0–1.5 m (second-largest amphibian in the world)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `sprawler` (pose, idle, walk).

## Personality, pose and expression

- Personality: ancient and tranquil, a living fossil of mountain rivers.
- Pose: crawling smoothly along the riverbed in a sprawling stride, the stubby legs swept forward and back, the wrinkled skin folds along the flanks, the broad flat head turned to the camera, the paddle tail curving.
- Expression: tiny bead eyes set wide on the broad flat head, a wide friendly smile, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: sprawler; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, tail, tail_tip, leg_hr, leg_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 16 | -6 to 6 | 1 to 4 |  |
| leg_hl | 2 to 5 | -9 to -7 | 0 to 1 | turned rz -24°; on body |
| leg_fl | 12 to 15 | -9 to -7 | 0 to 1 | turned rz +26°; on body |
| head | 16 to 23 | -6 to 6 | 1 to 4 | turned rx +3°, ry +4°, rz -14°; on body |
| tail | -7 to 0 | -2 to 2 | 1 to 5 | turned rz +16°; on body |
| tail_tip | -11 to -7 | -1 to 1 | 1 to 5 | turned rz +22°; on tail |
| leg_hr | 2 to 5 | 7 to 9 | 0 to 1 | turned rz +14°; on body |
| leg_fr | 12 to 15 | 7 to 9 | 0 to 1 | turned rz -14°; on body |

## Recognisable features (in order of importance)

1. broad flat head with tiny widely spaced eyes
2. wrinkled lateral skin folds along the flanks
3. mottled dark brown and black skin
4. short stubby four- and five-toed legs
5. vertically flattened paddle tail

## Colour map

- `skin`: `#7B3306`
- `mottle`: `#292524`
- `fold`: `#44403B`
- `belly`: `#A6A09B`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
