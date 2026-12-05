# 000028 · Jaguar · voxel brief

*Panthera onca* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#FFB900` | stocky muscular body, broad head, legs, ears and tail |
| `rosette` | `#171717` | large black rosettes with central spots across coat |
| `belly` | `#FFFBEB` | chin, throat, chest and underbelly |
| `muzzle` | `#FEE685` | broad jaw and whisker pads |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#FE9A00` | golden-amber pupils |

Background (not modelled): `#F4CC9E` (soft sand).

## Size and pose

- Size: 40 × 15 × 24 voxels posed (L × W × H); longest side 40, budget 33–45 (target 39) from the real size 2.3 m (nose to tail tip, about 2.3 m for a large adult (body 1.1–1.85 m plus 0.45–0.75 m tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: powerful and unhurried, sovereign of river and forest.
- Pose: a heavy, confident walk on thick legs, the front left paw forward with its knee folding, the broad head low and turned to the camera, the sturdy tail curving down and up again.
- Expression: steady golden-amber eyes with the pupils to the inside under heavy level brows, a firm closed mouth under the black nose, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 19 | -5 to 5 | 8 to 16 |  |
| leg_hl | 1 to 4 | -5 to -2 | 4 to 7 | turned ry +12°; on body |
| shin_hl | 1 to 4 | -5 to -2 | 0 to 3 | turned ry -8°; on leg_hl |
| leg_fl | 15 to 18 | -5 to -2 | 4 to 7 | turned ry -16°; on body |
| shin_fl | 15 to 18 | -5 to -2 | 0 to 3 | turned ry +24°; on leg_fl |
| head | 19 to 26 | -6 to 6 | 11 to 20 | turned rx +3°, ry +8°, rz -14°; on body |
| muzzle | 26 to 29 | -3 to 3 | 11 to 15 | on head |
| ear_l | 21 to 22 | -6 to -4 | 20 to 22 | turned rx +8°; on head |
| tail | -6 to 0 | -1 to 1 | 13 to 15 | turned ry -22°, rz +10°; on body |
| tail_tip | -10 to -6 | -1 to 1 | 13 to 15 | turned ry +24°, rz +6°; on tail |
| leg_hr | 1 to 4 | 2 to 5 | 4 to 7 | turned ry -14°; on body |
| shin_hr | 1 to 4 | 2 to 5 | 0 to 3 | on leg_hr |
| leg_fr | 15 to 18 | 2 to 5 | 4 to 7 | turned ry +12°; on body |
| shin_fr | 15 to 18 | 2 to 5 | 0 to 3 | on leg_fr |
| ear_r | 21 to 22 | 4 to 6 | 20 to 22 | turned rx -10°, ry +8°; on head |

## Recognisable features (in order of importance)

1. broad, muscular head and heavy jaw
2. golden-orange coat marked with large dark rosettes enclosing spots
3. compact, stocky torso and thick muscular legs
4. shorter, sturdy tail compared to a leopard
5. pale cream chest and underbelly

## Colour map

- `coat`: stocky muscular body, broad head, legs, ears and tail
- `rosette`: large black rosettes with central spots across coat
- `belly`: chin, throat, chest and underbelly
- `muzzle`: broad jaw and whisker pads
- `white`: the white of each eye
- `eye`: golden-amber pupils

## Photos used

- `assets/photos/01-side-profile.jpg`: adult jaguar profile reference (CC BY-SA 4.0)
