# 000026 · Snow Leopard · voxel brief

*Panthera uncia* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#D6D3D1` | body, head, legs, ears, long fluffy tail |
| `spot` | `#57534D` | rosettes across back, flanks, head and tail bands |
| `belly` | `#F5F5F4` | chest, underbelly, chin and inner paws |
| `nose` | `#FFA1AD` | small pink-grey nose pad |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#00BC7D` | pale green-grey pupils and brows |

Background (not modelled): `#98D0F2` (soft sky blue).

## Size and pose

- Size: 42 × 13 × 23 voxels posed (L × W × H); longest side 42, budget 32–44 (target 38) from the real size 2.1 m (nose to tail tip, about 2.1 m including the 0.9 m tail (body length 1–1.3 m per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: quiet and elusive, the ghost of the high peaks.
- Pose: a low, stealthy stride on thick legs with wide snow paws, the front left paw reaching with its knee folding, the head low and turned to the camera, the extra-long banded tail sweeping low and curling up at the end.
- Expression: calm pale-green eyes with the pupils to the inside under level brows, a small pink nose and a soft closed smile, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 16 | -5 to 5 | 8 to 15 |  |
| leg_hl | 1 to 4 | -5 to -2 | 4 to 7 | turned ry +14°; on body |
| shin_hl | 1 to 5 | -5 to -2 | 0 to 3 | turned ry -12°; on leg_hl |
| leg_fl | 12 to 15 | -5 to -2 | 4 to 7 | turned ry -18°; on body |
| shin_fl | 12 to 16 | -5 to -2 | 0 to 3 | turned ry +28°; on leg_fl |
| head | 16 to 23 | -5 to 5 | 11 to 19 | turned rx +3°, ry +8°, rz -14°; on body |
| muzzle | 23 to 26 | -2 to 2 | 11 to 14 | on head |
| ear_l | 18 to 19 | -5 to -3 | 19 to 21 | turned rx +8°; on head |
| tail | -7 to 0 | -2 to 2 | 12 to 15 | turned ry -12°, rz +14°; on body |
| tail_tip | -14 to -7 | -2 to 2 | 12 to 15 | turned ry +30°, rz +10°; on tail |
| leg_hr | 1 to 4 | 2 to 5 | 4 to 7 | turned ry -12°; on body |
| shin_hr | 1 to 5 | 2 to 5 | 0 to 3 | on leg_hr |
| leg_fr | 12 to 15 | 2 to 5 | 4 to 7 | turned ry +10°; on body |
| shin_fr | 12 to 16 | 2 to 5 | 0 to 3 | on leg_fr |
| ear_r | 18 to 19 | 3 to 5 | 19 to 21 | turned rx -14°, ry +10°; on head |

## Recognisable features (in order of importance)

1. the extra-long, thick, dark-banded tail
2. the smoky-grey coat patterned with dark rosettes
3. wide, fur-padded paws built for deep snow
4. compact round head with small rounded ears
5. creamy white chest and underbelly

## Colour map

- `coat`: body, head, legs, ears, long fluffy tail
- `spot`: rosettes across back, flanks, head and tail bands
- `belly`: chest, underbelly, chin and inner paws
- `nose`: small pink-grey nose pad
- `white`: the white of each eye
- `eye`: pale green-grey pupils and brows

## Photos used

- `assets/photos/01-side-profile.jpg`: adult snow leopard profile reference (CC BY 2.0)
