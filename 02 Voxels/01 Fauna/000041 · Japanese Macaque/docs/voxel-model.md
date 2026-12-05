# 000041 · Japanese Macaque · voxel brief

*Macaca fuscata* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#A6A09B` | thick woolly grey-brown winter fur across body, limbs and head |
| `face` | `#FF637E` | iconic bare rosy-red face, ears and rump |
| `belly` | `#E7E5E4` | lighter silver-grey chest and belly |
| `shade` | `#57534D` | darker brown-grey shading on shoulders and back |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#973C00` | warm brown expressive eyes |

Background (not modelled): `#FDC3CB` (soft rose).

## Size and pose

- Size: 22 × 12 × 18 voxels posed (L × W × H); longest side 22, budget 20–28 (target 24) from the real size 0.65 m (head to rump about 0.5–0.65 m plus short 8–10 cm tail (body 47–60 cm per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, muzzle, ear_l, tail, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: serene and sociable, cozy in a thick winter coat.
- Pose: a compact walk on all four stocky legs, the fluffy shoulders forward, the front left hand lifted, the bright red face turned to the camera, the stubby tail up.
- Expression: warm brown eyes with the pupils to the inside under brows lifting to the middle, a small content smile on the rosy-red face, framed by pale cheek whiskers, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, muzzle, ear_l, tail, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 12 | -5 to 5 | 5 to 12 |  |
| leg_hl | 1 to 3 | -4 to -2 | 0 to 4 | turned ry +14°; on body |
| leg_fl | 9 to 11 | -4 to -2 | 0 to 4 | turned ry -24°; on body |
| head | 12 to 17 | -4 to 4 | 9 to 16 | turned rx +3°, ry +4°, rz -14°; on body |
| muzzle | 17 to 18 | -2 to 2 | 10 to 12 | on head |
| ear_l | 14 to 15 | -5 to -4 | 13 to 14 | on head |
| tail | -2 to 0 | -1 to 1 | 9 to 10 | turned ry +24°; on body |
| leg_hr | 1 to 3 | 2 to 4 | 0 to 4 | turned ry -12°; on body |
| leg_fr | 9 to 11 | 2 to 4 | 0 to 4 | turned ry +12°; on body |
| ear_r | 14 to 15 | 4 to 5 | 13 to 14 | on head |

## Recognisable features (in order of importance)

1. distinctive bare rosy-red face and ears
2. dense, fluffy grey-brown winter fur coat
3. short stubby tail (8–10 cm) adapted to cold climates
4. stocky, sturdy limbs
5. pale cheek whiskers framing the red muzzle

## Colour map

- `coat`: thick woolly grey-brown winter fur across body, limbs and head
- `face`: iconic bare rosy-red face, ears and rump
- `belly`: lighter silver-grey chest and belly
- `shade`: darker brown-grey shading on shoulders and back
- `white`: eye sclera highlight
- `eye`: warm brown expressive eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult japanese macaque profile reference (CC BY 3.0)
