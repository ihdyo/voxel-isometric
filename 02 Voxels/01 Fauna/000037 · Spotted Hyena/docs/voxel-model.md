# 000037 · Spotted Hyena · voxel brief

*Crocuta crocuta* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#FFD230` | sloping muscular torso, neck, head and long front legs |
| `spot` | `#44403B` | irregular dark brown-black spots on flanks and legs |
| `muzzle` | `#292524` | broad dark snout, lower legs and bushy tail tip |
| `mane` | `#E17100` | coarse erectile neck-and-shoulder crest |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#1C1917` | dark alert eyes |

Background (not modelled): `#D0CA91` (soft straw).

## Size and pose

- Size: 33 × 13 × 24 voxels posed (L × W × H); longest side 33, budget 29–39 (target 34) from the real size 1.6 m (nose to tail tip, about 1.6 m (body 95–165 cm plus 25–36 cm tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, torso, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: bold and tenacious, trotting across the open savanna.
- Pose: the sloping lope, the body in two sections: the low hindquarters and the tall muscular shoulders on longer front legs with knees, the front left paw forward, the big head turned to the camera, the round ears up, the short dark tail hanging.
- Expression: dark eyes with the pupils to the inside under brows lifting to the middle (cheeky), a toothy grin on the broad dark muzzle, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): torso, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, tail_tip, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 8 | -4 to 4 | 8 to 14 |  |
| torso | 7 to 17 | -5 to 5 | 10 to 19 | turned ry -4°; on body |
| leg_hl | 1 to 3 | -4 to -2 | 4 to 7 | turned ry +14°; on body |
| shin_hl | 1 to 3 | -4 to -2 | 0 to 3 | turned ry -8°; on leg_hl |
| leg_fl | 13 to 15 | -4 to -2 | 5 to 9 | turned ry -18°; on torso |
| shin_fl | 13 to 15 | -4 to -2 | 0 to 4 | turned ry +24°; on leg_fl |
| head | 17 to 23 | -5 to 5 | 12 to 19 | turned rx +3°, ry +6°, rz -14°; on torso |
| muzzle | 23 to 26 | -3 to 3 | 12 to 15 | on head |
| ear_l | 18 to 19 | -5 to -3 | 19 to 22 | turned rx +8°, ry -4°; on head |
| tail | -3 to 0 | -1 to 1 | 12 to 13 | turned ry -26°, rz +8°; on body |
| tail_tip | -6 to -3 | -1 to 1 | 12 to 13 | turned ry -10°; on tail |
| leg_hr | 1 to 3 | 2 to 4 | 4 to 7 | turned ry -12°; on body |
| shin_hr | 1 to 3 | 2 to 4 | 0 to 3 | on leg_hr |
| leg_fr | 13 to 15 | 2 to 4 | 5 to 9 | turned ry +12°; on torso |
| shin_fr | 13 to 15 | 2 to 4 | 0 to 4 | on leg_fr |
| ear_r | 18 to 19 | 3 to 5 | 19 to 22 | turned rx -12°, ry -2°; on head |

## Recognisable features (in order of importance)

1. distinctive sloping profile with taller front legs than hind legs
2. thick muscular neck and broad dark muzzle
3. sandy-tan coat patterned with irregular dark spots
4. large rounded ears set high on the head
5. short dark-tipped tail

## Colour map

- `coat`: sloping muscular torso, neck, head and long front legs
- `spot`: irregular dark brown-black spots on flanks and legs
- `muzzle`: broad dark snout, lower legs and bushy tail tip
- `mane`: coarse erectile neck-and-shoulder crest
- `white`: the white of each eye
- `eye`: dark alert eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult spotted hyena profile reference (CC BY 4.0)
