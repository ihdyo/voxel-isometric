# 000031 · Fennec Fox · voxel brief

*Vulpes zerda* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#FEE685` | small body, head, outer ears, legs and bushy tail |
| `ear_in` | `#FFCCD3` | warm pinkish-cream inner surfaces of the giant ears |
| `belly` | `#FAFAF9` | face mask, throat, chest and underbelly |
| `tip` | `#171717` | black tail tip and tiny black nose |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#1C1917` | large dark desert-adapted eyes |

Background (not modelled): `#EABE94` (soft straw).

## Size and pose

- Size: 25 × 14 × 21 voxels posed (L × W × H); longest side 25, budget 20–28 (target 24) from the real size 0.65 m (nose to tail tip, about 0.65 m (body 24–41 cm plus 18–31 cm tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: curious and bright-eyed, listening to every rustle in the dunes.
- Pose: a light, nimble trot, the front left paw lifted, the head turned to the camera and tilted up a little, the enormous ears angled outwards, the bushy black-tipped tail held up.
- Expression: big dark eyes with a bright glint, brows lifting to the middle (curious), a small open smile under the tiny black nose, painted flat on the cream face mask.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 9 | -3 to 3 | 4 to 8 |  |
| leg_hl | 1 to 2 | -3 to -2 | 0 to 3 | turned ry -14°; on body |
| leg_fl | 7 to 8 | -3 to -2 | 0 to 3 | turned ry +30°; on body |
| head | 9 to 14 | -4 to 4 | 6 to 12 | turned rx +3°, ry -6°, rz -14°; on body |
| muzzle | 14 to 16 | -1 to 1 | 6 to 8 | on head |
| ear_l | 10 to 11 | -4 to -2 | 12 to 19 | turned rx +18°, ry +4°; on head |
| tail | -4 to 0 | -2 to 2 | 5 to 8 | turned ry +28°, rz +10°; on body |
| tail_tip | -7 to -4 | -2 to 2 | 5 to 8 | turned ry +12°; on tail |
| leg_hr | 1 to 2 | 2 to 3 | 0 to 3 | turned ry +12°; on body |
| leg_fr | 7 to 8 | 2 to 3 | 0 to 3 | turned ry -12°; on body |
| ear_r | 10 to 11 | 2 to 4 | 12 to 19 | turned rx -22°, ry -2°; on head |

## Recognisable features (in order of importance)

1. enormous triangular ears nearly half as tall as the body
2. petite sandy-cream body and delicate legs
3. fluffy bushy tail with a black tip
4. pointed muzzle and large dark eyes
5. pale cream face mask and chest

## Colour map

- `coat`: small body, head, outer ears, legs and bushy tail
- `ear_in`: warm pinkish-cream inner surfaces of the giant ears
- `belly`: face mask, throat, chest and underbelly
- `tip`: black tail tip and tiny black nose
- `white`: the white of each eye
- `eye`: large dark desert-adapted eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult fennec fox profile reference (CC BY 2.0)
