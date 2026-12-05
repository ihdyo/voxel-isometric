# 000046 · Malayan Tapir · voxel brief

*Tapirus indicus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `dark` | `#171717` | jet-black head, neck, shoulders, front legs, hind legs and rump |
| `saddle` | `#FAFAF9` | crisp white-grey blanket wrapping the middle torso |
| `ear` | `#FAFAF9` | characteristic white tips on the rounded black ears |
| `nail` | `#E7E5E4` | four front and three hind pale hooves |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#1C1917` | small dark gentle eyes |

Background (not modelled): `#9DE5D6` (soft mint).

## Size and pose

- Size: 39 × 16 × 22 voxels posed (L × W × H); longest side 39, budget 33–45 (target 39) from the real size 2.3 m (snout tip to tail tip, about 2.3 m (body 1.8–2.5 m plus 5–10 cm stubby tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, trunk_1, trunk_2, ear_l, tail, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: gentle and shy, nocturnal browser of misty jungle trails.
- Pose: a steady forest walk, the plump body sloping forward from the high rump, the front left foot forward, the head turned to the camera and the short flexible proboscis curling down to probe the ground, the white-tipped ears perked.
- Expression: gentle dark eyes with the pupils to the inside under soft pale brows lifting to the middle, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, trunk_1, trunk_2, ear_l, tail, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 22 | -7 to 7 | 7 to 18 |  |
| leg_hl | 1 to 4 | -7 to -4 | 0 to 6 | turned ry +14°; on body |
| leg_fl | 17 to 20 | -7 to -4 | 0 to 6 | turned ry -16°; on body |
| head | 22 to 29 | -6 to 6 | 8 to 17 | turned rx +3°, ry +6°, rz -14°; on body |
| trunk_1 | 29 to 32 | -3 to 3 | 8 to 12 | turned ry +14°; on head |
| trunk_2 | 32 to 35 | -2 to 2 | 8 to 11 | turned ry +18°; on trunk_1 |
| ear_l | 24 to 25 | -6 to -4 | 17 to 20 | turned rx +10°, ry -6°; on head |
| tail | -2 to 0 | 0 to 0 | 15 to 16 | turned ry -20°; on body |
| leg_hr | 1 to 4 | 4 to 7 | 0 to 6 | turned ry -12°; on body |
| leg_fr | 17 to 20 | 4 to 7 | 0 to 6 | turned ry +12°; on body |
| ear_r | 24 to 25 | 4 to 6 | 17 to 20 | turned rx -14°, ry +4°; on head |

## Recognisable features (in order of importance)

1. high-contrast white saddle wrapping the middle body between black forequarters and hindquarters
2. short, flexible, prehensile proboscis snout
3. black rounded ears edged with bright white tips
4. plump, rounded torso sloping forward
5. sturdy black legs with pale hoof nails

## Colour map

- `dark`: jet-black head, neck, shoulders, front legs, hind legs and rump
- `saddle`: crisp white-grey blanket wrapping the middle torso
- `ear`: characteristic white tips on the rounded black ears
- `nail`: four front and three hind pale hooves
- `white`: eye sclera highlight
- `eye`: small dark gentle eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult malayan tapir profile reference (CC BY 4.0)
