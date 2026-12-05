# 000083 · King Cobra · voxel brief

*Ophiophagus hannah* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `scales` | `#2B2B22` | primary body / main colour |
| `band` | `#FEE685` | band |
| `hood` | `#FFD230` | hood |
| `belly` | `#FEF9C2` | belly |
| `tongue` | `#FF2056` | tongue |
| `eye` | `#171717` | eye |

Background (not modelled): `#DED69D` (soft straw).

## Size and pose

- Size: 44 × 16 × 32 voxels posed (L × W × H); longest side 44, budget 42–56 (target 49) from the real size 4.0 m (total length 3–4 m, up to 5.5 m (longest venomous snake)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `sitter` (pose, idle).

## Personality, pose and expression

- Personality: regal and intimidating, the sovereign of forest snakes.
- Pose: coiled in a sturdy three-tier coil, the upper body reared straight up from the middle of it with the hood flared wide and turned to the front (golden, rimmed in black, the pale throat down its middle), the big plated head on top turned to the camera and bent a little down, the forked red tongue flicking out, the long banded tail trailing out of the coil behind.
- Expression: piercing eyes (pale with a dark pupil to the inside) under a heavy dark brow, a stern mouth line, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: sitter; actions: `pose`, `idle`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): neck, head, tongue, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 14 | -7 to 7 | 0 to 7 |  |
| neck | 8 to 11 | -6 to 6 | 6 to 27 | turned ry -4°; on body |
| head | 8 to 15 | -3 to 3 | 27 to 31 | turned rx +3°, ry +10°, rz -14°; on neck |
| tongue | 15 to 18 | -1 to 1 | 28 to 28 | turned ry +8°; on head |
| tail | -12 to 0 | -7 to -5 | 0 to 1 | turned rz +6°; on body |
| tail_tip | -26 to -12 | -6 to -5 | 0 to 0 | turned rz -10°; on tail |

## Recognisable features (in order of importance)

1. reared upright stance with flared neck hood
2. pale cream throat and chevron body bands
3. coiled muscular lower body
4. large plated cobra head
5. forked red tongue

## Colour map

- `scales`: `#2B2B22`
- `band`: `#FEE685`
- `hood`: `#FFD230`
- `belly`: `#FEF9C2`
- `tongue`: `#FF2056`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
