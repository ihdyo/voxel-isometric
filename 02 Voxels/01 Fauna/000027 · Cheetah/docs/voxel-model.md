# 000027 · Cheetah · voxel brief

*Acinonyx jubatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#FFD230` | slender body, head, long legs, ears and tail |
| `spot` | `#171717` | solid round spots across body, legs and tail rings |
| `belly` | `#FFFBEB` | throat, chest and underbelly |
| `tear` | `#1C1917` | characteristic black tear-tracks from eyes to mouth |
| `white` | `#FAFAF9` | the white of each eye and tail tip |
| `eye` | `#E17100` | amber pupils |

Background (not modelled): `#D6C890` (soft straw).

## Size and pose

- Size: 38 × 10 × 25 voxels posed (L × W × H); longest side 38, budget 32–44 (target 38) from the real size 2.1 m (nose to tail tip, about 2.1 m (body length 1.1–1.5 m plus 0.6–0.8 m tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: alert and aerodynamic, built for pure speed.
- Pose: a long, athletic stride on slender legs with knees, the deep chest a step lower than the narrow waist, the front left paw reaching far, the small head lifted a little and turned to the camera, the long ringed tail low and curling up to its white tip.
- Expression: focused amber eyes with the pupils to the inside, brows slanting down to the middle, the black tear marks running from the eyes down to the mouth, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 17 | -4 to 4 | 10 to 18 |  |
| leg_hl | 1 to 3 | -4 to -2 | 6 to 10 | turned ry +18°; on body |
| shin_hl | 1 to 3 | -4 to -2 | 0 to 5 | turned ry -12°; on leg_hl |
| leg_fl | 13 to 15 | -4 to -2 | 6 to 9 | turned ry -22°; on body |
| shin_fl | 13 to 15 | -4 to -2 | 0 to 5 | turned ry +30°; on leg_fl |
| head | 17 to 22 | -4 to 4 | 15 to 21 | turned rx +3°, ry -4°, rz -14°; on body |
| muzzle | 22 to 24 | -2 to 2 | 15 to 17 | on head |
| ear_l | 18 to 19 | -4 to -3 | 21 to 23 | turned rx +8°, ry +2°; on head |
| tail | -7 to 0 | -1 to 1 | 14 to 15 | turned ry -18°, rz +10°; on body |
| tail_tip | -13 to -7 | -1 to 1 | 14 to 15 | turned ry +30°, rz +8°; on tail |
| leg_hr | 1 to 3 | 2 to 4 | 6 to 10 | turned ry -16°; on body |
| shin_hr | 1 to 3 | 2 to 4 | 0 to 5 | on leg_hr |
| leg_fr | 13 to 15 | 2 to 4 | 6 to 9 | turned ry +14°; on body |
| shin_fr | 13 to 15 | 2 to 4 | 0 to 5 | on leg_fr |
| ear_r | 18 to 19 | 3 to 4 | 21 to 23 | turned rx -10°, ry -4°; on head |

## Recognisable features (in order of importance)

1. bold black tear marks running from the eyes to the mouth
2. sleek golden coat covered in solid round black spots
3. aerodynamic deep chest and narrow waist
4. long, slender legs with semi-retractable claws
5. long ringed tail tipped with white

## Colour map

- `coat`: slender body, head, long legs, ears and tail
- `spot`: solid round spots across body, legs and tail rings
- `belly`: throat, chest and underbelly
- `tear`: characteristic black tear-tracks from eyes to mouth
- `white`: the white of each eye and tail tip
- `eye`: amber pupils

## Photos used

- `assets/photos/01-side-profile.jpg`: adult cheetah profile reference (CC BY-SA 4.0)
