# 000032 · Arctic Fox · voxel brief

*Vulpes lagopus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#FAFAF9` | thick winter-white body, head, rounded ears, legs and plume tail |
| `shade` | `#E2E8F0` | subtle cool-grey shading under belly, chin and tail underside |
| `nose` | `#171717` | small black nose tip |
| `pad` | `#D6D3D1` | furred winter paw undersides |
| `white` | `#DFF2FE` | eye sclera highlight |
| `eye` | `#FE9A00` | golden-amber pupils |

Background (not modelled): `#98E3EB` (soft teal).

## Size and pose

- Size: 30 × 13 × 18 voxels posed (L × W × H); longest side 30, budget 22–30 (target 26) from the real size 0.85 m (nose to tail tip, about 0.85 m (body 46–68 cm plus 25–35 cm bushy tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: plucky and cozy, wrapped in a thick winter coat.
- Pose: a brisk trot on short furry legs, the front left paw forward, the round head turned to the camera, the small rounded ears perked, the big bottle-brush tail held out behind and a little up.
- Expression: bright golden-amber eyes with black pupils to the inside under faint grey brows, a cheerful smile under the black button nose, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `hop`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 11 | -4 to 4 | 4 to 10 |  |
| leg_hl | 1 to 3 | -4 to -2 | 0 to 3 | turned ry +16°; on body |
| leg_fl | 8 to 10 | -4 to -2 | 0 to 3 | turned ry -20°; on body |
| head | 11 to 17 | -5 to 5 | 7 to 14 | turned rx +3°, ry +4°, rz -14°; on body |
| muzzle | 17 to 19 | -2 to 2 | 7 to 9 | on head |
| ear_l | 13 to 14 | -4 to -3 | 14 to 16 | turned rx +10°; on head |
| tail | -5 to 0 | -2 to 2 | 6 to 10 | turned ry +12°, rz +12°; on body |
| tail_tip | -9 to -5 | -2 to 2 | 6 to 9 | turned ry +14°, rz +8°; on tail |
| leg_hr | 1 to 3 | 2 to 4 | 0 to 3 | turned ry -14°; on body |
| leg_fr | 8 to 10 | 2 to 4 | 0 to 3 | turned ry +14°; on body |
| ear_r | 13 to 14 | 3 to 4 | 14 to 16 | turned rx -14°, ry +10°; on head |

## Recognisable features (in order of importance)

1. dense, puffy snow-white winter coat
2. thick, cylindrical plume tail used as a blanket
3. short muzzle and small, heavily furred rounded ears
4. short legs with fur-covered soles (lagopus = 'hare-foot')
5. subtle cool-slate shadow planes

## Colour map

- `coat`: thick winter-white body, head, rounded ears, legs and plume tail
- `shade`: subtle cool-grey shading under belly, chin and tail underside
- `nose`: small black nose tip
- `pad`: furred winter paw undersides
- `white`: eye sclera highlight
- `eye`: golden-amber pupils

## Photos used

- `assets/photos/01-side-profile.jpg`: adult arctic fox profile reference (CC BY 2.0)
