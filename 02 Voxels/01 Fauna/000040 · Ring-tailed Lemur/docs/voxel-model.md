# 000040 · Ring-tailed Lemur · voxel brief

*Lemur catta* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#A6A09B` | slender grey-brown back, shoulders and outer limbs |
| `black` | `#171717` | 13 alternating black tail rings, eye masks, crown and nose |
| `white` | `#FAFAF9` | 13 alternating white tail rings, face cheeks and ears |
| `belly` | `#F5F5F4` | white chest, throat and underbelly |
| `muzzle` | `#292524` | pointed dark-tipped snout |
| `eye` | `#FE9A00` | bright golden-amber eyes |

Background (not modelled): `#CADDA6` (soft lime green).

## Size and pose

- Size: 29 × 10 × 23 voxels posed (L × W × H); longest side 29, budget 24–32 (target 28) from the real size 1.0 m (nose to tail tip, about 1.0 m (body 39–46 cm plus 56–63 cm ringed tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, snout, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: lively and theatrical, waving its striped banner tail.
- Pose: a strut on long hind legs, the front left paw lifted, the head turned to the camera, the extra-long black-and-white ringed tail raised high and curling over like a question mark.
- Expression: golden-amber eyes in black triangular masks on the white face, brows lifting to the middle (bright and showy), a small smile on the dark snout, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `doze`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, snout, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 10 | -3 to 3 | 6 to 11 |  |
| leg_hl | 1 to 3 | -3 to -1 | 0 to 5 | turned ry -14°; on body |
| leg_fl | 8 to 9 | -3 to -2 | 0 to 5 | turned ry +32°; on body |
| head | 10 to 15 | -4 to 4 | 9 to 15 | turned rx +3°, ry -4°, rz -14°; on body |
| snout | 15 to 18 | -1 to 1 | 9 to 11 | on head |
| ear_l | 11 to 12 | -4 to -3 | 15 to 17 | turned rx +12°; on head |
| tail | -8 to 0 | -1 to 1 | 9 to 10 | turned ry +38°, rz +8°; on body |
| tail_tip | -16 to -8 | -1 to 1 | 9 to 10 | turned ry +36°; on tail |
| leg_hr | 1 to 3 | 1 to 3 | 0 to 5 | turned ry +12°; on body |
| leg_fr | 8 to 9 | 2 to 3 | 0 to 5 | turned ry -10°; on body |
| ear_r | 11 to 12 | 3 to 4 | 15 to 17 | turned rx -16°, ry +6°; on head |

## Recognisable features (in order of importance)

1. extra-long tail with alternating black and white rings held aloft
2. black triangular eye patches and black snout on a white face
3. slender grey back with white chest and belly
4. long hind legs built for leaping
5. white triangular ears

## Colour map

- `coat`: slender grey-brown back, shoulders and outer limbs
- `black`: 13 alternating black tail rings, eye masks, crown and nose
- `white`: 13 alternating white tail rings, face cheeks and ears
- `belly`: white chest, throat and underbelly
- `muzzle`: pointed dark-tipped snout
- `eye`: bright golden-amber eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult ring-tailed lemur profile reference (CC BY 4.0)
