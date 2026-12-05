# 000067 · Atlantic Puffin · voxel brief

*Fratercula arctica* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#171717` | glossy black crown, back, wings and collar |
| `belly` | `#FAFAF9` | crisp white chest and belly |
| `face` | `#D6D3D1` | pale grey rounded cheek patches |
| `beak` | `#FF6900` | large grooved orange-red and slate-blue breeding bill and webbed feet |
| `eye` | `#171717` | dark triangular-rimmed eyes |

Background (not modelled): `#98E3EC` (soft aqua).

## Size and pose

- Size: 15 × 12 × 17 voxels posed (L × W × H); longest side 17, budget 16–20 (target 17) from the real size 0.3 m (body length 26–30 cm; wingspan 47–63 cm).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, foot_l, body, wing_l, tail, head, beak, leg_r, foot_r, wing_r.

## Personality, pose and expression

- Personality: plucky and dapper, charming clown of the North Atlantic cliffs.
- Pose: standing upright on the bright orange webbed feet, the chest puffed, the stubby wings out a little, the head cocked and turned to the camera with the big striped triangular beak.
- Expression: soulful dark eyes in their orange eye rings on the pale grey cheeks, a cheeky little grin at the beak's base, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `waddle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, foot_l, wing_l, tail, head, beak, leg_r, foot_r, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 3 to 3 | -2 to -2 | 1 to 1 | on body |
| foot_l | 2 to 5 | -3 to -1 | 0 to 0 | on leg_l |
| body | 0 to 7 | -4 to 4 | 2 to 10 |  |
| wing_l | 0 to 6 | -5 to -5 | 4 to 9 | turned rx -10°; on body |
| tail | -2 to 0 | -1 to 1 | 3 to 4 | turned ry +14°; on body |
| head | 3 to 8 | -3 to 3 | 10 to 15 | turned rx +5°, ry -4°, rz -14°; on body |
| beak | 8 to 12 | -1 to 1 | 10 to 13 | on head |
| leg_r | 3 to 3 | 2 to 2 | 1 to 1 | on body |
| foot_r | 2 to 5 | 1 to 3 | 0 to 0 | on leg_r |
| wing_r | 0 to 6 | 5 to 5 | 4 to 9 | turned rx +4°; on body |

## Recognisable features (in order of importance)

1. the large colorful striped orange-and-blue triangular beak
2. the pale grey rounded cheek patches
3. the black tuxedo back and crisp white belly
4. the bright orange webbed feet
5. the compact stubby wings

## Colour map

- `back`: glossy black crown, back, wings and collar
- `belly`: crisp white chest and belly
- `face`: pale grey rounded cheek patches
- `beak`: large grooved orange-red and slate-blue breeding bill and webbed feet
- `eye`: dark triangular-rimmed eyes

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
