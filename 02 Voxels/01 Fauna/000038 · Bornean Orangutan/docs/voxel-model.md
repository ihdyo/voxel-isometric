# 000038 · Bornean Orangutan · voxel brief

*Pongo pygmaeus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#CA3500` | long shaggy reddish-orange hair on torso, long arms and legs |
| `skin` | `#292524` | dark grey-brown face, cheek flanges, chest patch, hands and feet |
| `beard` | `#FF6900` | brighter copper-orange beard and shoulder fringe |
| `shade` | `#7E2A0C` | deep russet shading under arms and torso |
| `white` | `#FAFAF9` | eye sclera highlight |
| `eye` | `#1C1917` | expressive dark brown eyes |

Background (not modelled): `#F4CC9E` (soft sand).

## Size and pose

- Size: 23 × 23 × 31 voxels posed (L × W × H); longest side 31, budget 27–37 (target 32) from the real size 1.4 m (standing height about 1.2–1.4 m (adult males 1.2–1.4 m tall with arm span over 2 m per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, torso, leg_hl, leg_fl, shin_fl, head, leg_hr, leg_fr, shin_fr.

## Personality, pose and expression

- Personality: gentle and thoughtful, red-haired sage of Borneo's treetops.
- Pose: on all four, knuckle-supported: the extra-long arms (the front legs, an elbow each) planted wide and long, the short legs under the hips, the shoulders high, the left hand reaching forward, the flanged head turned to the camera.
- Expression: kind dark eyes with the pupils to the inside under brows lifting gently to the middle, a soft smile, the broad cheek pads framing the dark face and the copper beard below, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): torso, leg_hl, leg_fl, shin_fl, head, leg_hr, leg_fr, shin_fr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 8 | -6 to 6 | 8 to 16 |  |
| torso | 7 to 15 | -8 to 8 | 10 to 23 | turned ry -6°; on body |
| leg_hl | 1 to 4 | -6 to -3 | 0 to 7 | turned ry +10°; on body |
| leg_fl | 11 to 14 | -11 to -8 | 11 to 21 | turned ry -14°; on torso |
| shin_fl | 11 to 14 | -11 to -8 | 0 to 10 | turned ry +14°; on leg_fl |
| head | 14 to 21 | -8 to 8 | 17 to 28 | turned rx +3°, ry +4°, rz -14°; on torso |
| leg_hr | 1 to 4 | 3 to 6 | 0 to 7 | turned ry -12°; on body |
| leg_fr | 11 to 14 | 8 to 11 | 11 to 21 | turned ry +10°; on torso |
| shin_fr | 11 to 14 | 8 to 11 | 0 to 10 | on leg_fr |

## Recognisable features (in order of importance)

1. extra-long shaggy arms reaching down to the ankles
2. rich reddish-orange coat with long shoulder fringes
3. dark grey-brown face with broad cheek pads (flanges)
4. stocky barrel-shaped torso and short curved legs
5. copper-orange chin beard

## Colour map

- `coat`: long shaggy reddish-orange hair on torso, long arms and legs
- `skin`: dark grey-brown face, cheek flanges, chest patch, hands and feet
- `beard`: brighter copper-orange beard and shoulder fringe
- `shade`: deep russet shading under arms and torso
- `white`: eye sclera highlight
- `eye`: expressive dark brown eyes

## Photos used

- `assets/photos/01-side-profile.jpg`: adult bornean orangutan profile reference (CC BY 3.0)
