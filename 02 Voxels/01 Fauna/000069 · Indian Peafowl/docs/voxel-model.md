# 000069 · Indian Peafowl · voxel brief

*Pavo cristatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `neck` | `#1447E6` | iridescent cobalt-blue neck, breast and fan-shaped crest |
| `train` | `#009966` | long trailing upper-tail coverts |
| `eye_spot` | `#FFB900` | bronze-gold and turquoise eyespots (ocelli) on the train |
| `face` | `#FAFAF9` | white facial skin patches and pale beak |
| `eye` | `#171717` | dark eyes and legs |

Background (not modelled): `#A6E4C7` (soft mint).

## Size and pose

- Size: 34 × 12 × 28 voxels posed (L × W × H); longest side 34, budget 32–44 (target 38) from the real size 2.1 m (total length 1.8–2.3 m (male including 1.5 m train)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, shin_l, foot_l, leg_r, shin_r, foot_r, body, wing_l, tail, tail_tip, neck, head, beak, wing_r.

## Personality, pose and expression

- Personality: regal and theatrical, proud showstopper of the forest clearing.
- Pose: a stately strut on two legs with knees, the left foot stepping forward, the cobalt chest held high, the slim neck up and the head turned to the camera with its fan crest erect, the long emerald train sweeping behind with its golden-blue eyespots.
- Expression: aristocratic dark eyes between crisp white cheek stripes, a calm level look, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, shin_l, foot_l, leg_r, shin_r, foot_r, wing_l, tail, tail_tip, neck, head, beak, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 5 to 5 | -2 to -2 | 6 to 8 | turned ry -20°; on body |
| shin_l | 5 to 5 | -2 to -2 | 1 to 5 | turned ry +24°; on leg_l |
| foot_l | 4 to 7 | -2 to -2 | 0 to 0 | turned ry -4°; on shin_l |
| leg_r | 5 to 5 | 2 to 2 | 6 to 8 | turned ry +12°; on body |
| shin_r | 5 to 5 | 2 to 2 | 1 to 5 | on leg_r |
| foot_r | 4 to 7 | 2 to 2 | 0 to 0 | on shin_r |
| body | 0 to 9 | -4 to 4 | 9 to 16 |  |
| wing_l | 0 to 7 | -5 to -5 | 10 to 15 | on body |
| tail | -10 to 0 | -3 to 3 | 9 to 11 | turned ry -6°, rz +6°; on body |
| tail_tip | -20 to -10 | -3 to 3 | 9 to 11 | turned ry -8°, rz +6°; on tail |
| neck | 8 to 10 | -2 to 2 | 15 to 21 | turned ry -6°; on body |
| head | 8 to 12 | -2 to 2 | 21 to 27 | turned rx +3°, ry -4°, rz -14°; on neck |
| beak | 12 to 13 | 0 to 0 | 22 to 22 | on head |
| wing_r | 0 to 7 | 5 to 5 | 10 to 15 | on body |

## Recognisable features (in order of importance)

1. the long trailing emerald train with golden-blue eyespots
2. the iridescent royal-blue neck and breast
3. the delicate fan-shaped head crest
4. the white facial patches
5. the sturdy legs with spurs

## Colour map

- `neck`: iridescent cobalt-blue neck, breast and fan-shaped crest
- `train`: long trailing upper-tail coverts
- `eye_spot`: bronze-gold and turquoise eyespots (ocelli) on the train
- `face`: white facial skin patches and pale beak
- `eye`: dark eyes and legs

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
