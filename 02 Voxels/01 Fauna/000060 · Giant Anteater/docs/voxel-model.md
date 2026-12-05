# 000060 · Giant Anteater · voxel brief

*Myrmecophaga tridactyla* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#57534D` | coarse grizzled grey-brown body and head |
| `stripe` | `#171717` | bold black wedge stripe on chest and shoulders |
| `trim` | `#F5F5F4` | crisp white border along the shoulder stripe and front legs |
| `tail` | `#44403B` | massive long-haired plumed tail |
| `eye` | `#171717` | small dark eyes and nostrils |

Background (not modelled): `#E3D59C` (soft straw).

## Size and pose

- Size: 40 × 11 × 18 voxels posed (L × W × H); longest side 40, budget 32–44 (target 38) from the real size 2.1 m (total length, 1.8–2.4 m including bushy tail).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, snout, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: focused and eccentric, methodical termite-mound inspector.
- Pose: a knuckle-walking stride, the white front left foot forward with its claws tucked, the small head turned to the camera and the extremely long snout sweeping low, the huge plumed tail streaming behind.
- Expression: small earnest eyes set high on the head under a focused brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, snout, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 16 | -5 to 5 | 8 to 16 |  |
| leg_hl | 1 to 4 | -5 to -2 | 0 to 7 | turned ry +14°; on body |
| leg_fl | 12 to 15 | -5 to -2 | 0 to 7 | turned ry -16°; on body |
| head | 16 to 19 | -3 to 3 | 10 to 15 | turned rx +3°, ry +10°, rz -14°; on body |
| snout | 19 to 26 | -1 to 1 | 10 to 12 | turned ry +12°; on head |
| ear_l | 17 to 17 | -3 to -3 | 15 to 16 | turned rx +10°; on head |
| tail | -8 to 0 | -2 to 2 | 10 to 17 | turned ry -4°, rz +8°; on body |
| tail_tip | -12 to -8 | -2 to 2 | 9 to 16 | turned ry -6°, rz +6°; on tail |
| leg_hr | 1 to 4 | 2 to 5 | 0 to 7 | turned ry -12°; on body |
| leg_fr | 12 to 15 | 2 to 5 | 0 to 7 | turned ry +12°; on body |
| ear_r | 17 to 17 | 3 to 3 | 15 to 16 | turned rx -10°; on head |

## Recognisable features (in order of importance)

1. the extremely long slender tubular snout
2. the huge plumed broom-like tail
3. the bold black shoulder wedge bordered in white
4. the white front legs with tucked digging claws
5. the small rounded ears

## Colour map

- `coat`: coarse grizzled grey-brown body and head
- `stripe`: bold black wedge stripe on chest and shoulders
- `trim`: crisp white border along the shoulder stripe and front legs
- `tail`: massive long-haired plumed tail
- `eye`: small dark eyes and nostrils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
