# 000099 · Atlas Moth · voxel brief

*Attacus atlas* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `wing` | `#BB4D00` | primary body / main colour |
| `band` | `#FFCCD3` | band |
| `window` | `#FAFAF9` | window |
| `tip` | `#FFD230` | tip |
| `body` | `#973C00` | body |
| `antenna` | `#FEE685` | antenna |

Background (not modelled): `#FDC3CB` (soft rose).

## Size and pose

- Size: 15 × 17 × 6 voxels posed (L × W × H); longest side 17, budget 16–18 (target 16) from the real size 0.25 m (wingspan 24–27 cm (among the largest moths in the world by wing area)).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `bird` (pose, idle, flap).

## Personality, pose and expression

- Personality: velvety and nocturnal, a gentle giant of tropical nights.
- Pose: resting with the immense patterned wings spread nearly flat, the hooked snake-head tips at their corners, the wide feathery antennae angled forward, the head turned to the camera.
- Expression: dark compound eyes framed by the wide golden-cream feathery antennae, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, wing_l, head, horn_l, leg_r, wing_r, horn_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 4 to 4 | -1 to -1 | 0 to 1 | on body |
| body | 0 to 6 | -1 to 1 | 2 to 4 |  |
| wing_l | -2 to 10 | -8 to -2 | 3 to 3 | turned rx -6°; on body |
| head | 6 to 8 | -1 to 1 | 2 to 4 | turned rx +3°, rz -14°; on body |
| horn_l | 8 to 11 | -3 to -1 | 4 to 5 | turned rx +8°, ry -8°; on head |
| leg_r | 4 to 4 | 1 to 1 | 0 to 1 | on body |
| wing_r | -2 to 10 | 2 to 8 | 3 to 3 | turned rx +6°; on body |
| horn_r | 8 to 11 | 1 to 3 | 4 to 5 | turned rx -8°, ry -8°; on head |

## Recognisable features (in order of importance)

1. immense rust-brown wings with hooked snake-head tips
2. four triangular translucent wing windows
3. wavy cream and blush-pink crossbands
4. wide feathery comb-like antennae
5. plump velvety thorax and abdomen

## Colour map

- `wing`: `#BB4D00`
- `band`: `#FFCCD3`
- `window`: `#FAFAF9`
- `tip`: `#FFD230`
- `body`: `#973C00`
- `antenna`: `#FEE685`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
