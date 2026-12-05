# 000062 · Eurasian Red Squirrel · voxel brief

*Sciurus vulgaris* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#F54900` | bright rufous-chestnut back, head and plume tail |
| `belly` | `#FAFAF9` | crisp white chest and belly |
| `tuft` | `#9F2D00` | long winter ear tufts and darker tail tip |
| `paw` | `#FEE685` | delicate grasping paws and muzzle |
| `eye` | `#171717` | large glossy black eyes and nose |

Background (not modelled): `#F1CF9D` (soft sand).

## Size and pose

- Size: 20 × 9 × 18 voxels posed (L × W × H); longest side 20, budget 17–23 (target 20) from the real size 0.42 m (total length, 34–43 cm including bushy tail).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: nimble and spirited, acrobat of the pine canopy.
- Pose: crouched on all four, ready to bound: the hind thighs on the flanks over the long feet, the delicate front paws together, the head up and turned to the camera with the tall tufted ears, the huge fluffy tail curled up behind the back in an S.
- Expression: big glossy black eyes with a white glint, brows lifting to the middle, a small happy smile, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: hopper; actions: `pose`, `idle`, `hop`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 7 | -3 to 3 | 3 to 8 |  |
| leg_hl | 0 to 3 | -4 to -3 | 2 to 6 | on body |
| shin_hl | -1 to 3 | -4 to -3 | 0 to 1 | on leg_hl |
| leg_fl | 6 to 7 | -2 to -1 | 0 to 2 | on body |
| head | 6 to 11 | -3 to 3 | 7 to 12 | turned rx +3°, ry -6°, rz -14°; on body |
| muzzle | 11 to 13 | -1 to 1 | 7 to 9 | on head |
| ear_l | 7 to 8 | -3 to -2 | 12 to 16 | turned rx +6°, ry -4°; on head |
| tail | -4 to 0 | -2 to 2 | 4 to 12 | turned ry -10°; on body |
| tail_tip | -4 to -1 | -2 to 2 | 12 to 17 | turned ry +34°; on tail |
| leg_hr | 0 to 3 | 3 to 4 | 2 to 6 | on body |
| shin_hr | -1 to 3 | 3 to 4 | 0 to 1 | on leg_hr |
| leg_fr | 6 to 7 | 1 to 2 | 0 to 2 | on body |
| ear_r | 7 to 8 | 2 to 3 | 12 to 16 | turned rx -14°, ry +10°; on head |

## Recognisable features (in order of importance)

1. the huge fluffy rufous tail curled up behind the back
2. the tall winter ear tufts
3. the crisp white chest and belly
4. the delicate front paws clutching a nut
5. the bright chestnut coat

## Colour map

- `coat`: bright rufous-chestnut back, head and plume tail
- `belly`: crisp white chest and belly
- `tuft`: long winter ear tufts and darker tail tip
- `paw`: delicate grasping paws and muzzle
- `eye`: large glossy black eyes and nose

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
