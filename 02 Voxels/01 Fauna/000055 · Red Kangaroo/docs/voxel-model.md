# 000055 · Red Kangaroo · voxel brief

*Osphranter rufus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#F54900` | rusty red-brown back, head and muscular tail |
| `belly` | `#FEF3C6` | pale cream chest, belly and inner limbs |
| `muzzle` | `#D6D3D1` | pale grey-white muzzle stripe and inner ears |
| `claw` | `#262626` | toes, claws and nose |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils |

Background (not modelled): `#F4CC9E` (soft sand).

## Size and pose

- Size: 28 × 15 × 37 voxels posed (L × W × H); longest side 37, budget 34–46 (target 40) from the real size 2.4 m (head-and-body 1.3–1.6 m plus tail 1.0–1.2 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, torso, leg_hl, shin_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: energetic and alert, spring-loaded sprinter of the red centre.
- Pose: upright and poised on the long hind feet and the heavy tail, the body in two sections (owner, 2026-11-22: "the kangaroo body should separated from upper and bottom body while the upper body smaller"): the big lower body with the thighs on its flanks, the smaller upper body leaning a little forward with the short forepaws held up near the chest (the left one higher), the head turned to the camera, the tall pointed ears perked (one swivelled back).
- Expression: bright curious eyes with the pupils to the inside under brows lifting to the middle, a small smile under the twitching dark nose, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: hopper; actions: `pose`, `idle`, `hop`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): torso, leg_hl, shin_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 9 | -5 to 5 | 6 to 15 |  |
| torso | 2 to 8 | -4 to 4 | 15 to 24 | turned ry +6°; on body |
| leg_hl | 0 to 7 | -7 to -5 | 5 to 13 | on body |
| shin_hl | 0 to 10 | -7 to -5 | 0 to 4 | on leg_hl |
| leg_fl | 9 to 10 | -4 to -3 | 17 to 21 | turned ry -30°; on torso |
| head | 3 to 10 | -4 to 4 | 24 to 31 | turned rx +3°, ry -4°, rz -14°; on torso |
| muzzle | 10 to 13 | -2 to 2 | 25 to 27 | on head |
| ear_l | 5 to 6 | -4 to -3 | 31 to 36 | turned rx +6°, ry -4°; on head |
| tail | -7 to 0 | -2 to 2 | 6 to 10 | turned ry -18°; on body |
| tail_tip | -13 to -7 | -1 to 1 | 6 to 8 | turned ry -14°; on tail |
| leg_hr | 0 to 7 | 5 to 7 | 5 to 13 | on body |
| shin_hr | 0 to 10 | 5 to 7 | 0 to 4 | on leg_hr |
| leg_fr | 9 to 10 | 3 to 4 | 17 to 21 | turned ry -12°; on torso |
| ear_r | 5 to 6 | 3 to 4 | 31 to 36 | turned rx -12°, ry +14°; on head |

## Recognisable features (in order of importance)

1. the huge hind legs and long narrow feet
2. the thick muscular balancing tail
3. the tall pointed ears
4. the short forepaws held near the chest
5. the pale cream belly

## Colour map

- `coat`: rusty red-brown back, head and muscular tail
- `belly`: pale cream chest, belly and inner limbs
- `muzzle`: pale grey-white muzzle stripe and inner ears
- `claw`: toes, claws and nose
- `white`: the white of each eye
- `eye`: the pupils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
