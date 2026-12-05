# 000064 · Bald Eagle · voxel brief

*Haliaeetus leucocephalus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `plumage` | `#292524` | dark chocolate-brown body and broad wings |
| `head` | `#FAFAF9` | snow-white feathered head, neck and wedge tail |
| `beak` | `#FFB900` | heavy hooked golden-yellow beak, cere and talons |
| `iris` | `#FFF085` | piercing pale-yellow eyes |
| `eye` | `#171717` | the pupils and sharp black talon tips |

Background (not modelled): `#A0DFFC` (soft sky blue).

## Size and pose

- Size: 22 × 13 × 26 voxels posed (L × W × H); longest side 26, budget 23–31 (target 27) from the real size 0.9 m (body length 70–102 cm; wingspan 1.8–2.3 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, foot_l, body, wing_l, tail, head, beak, leg_r, foot_r, wing_r.

## Personality, pose and expression

- Personality: commanding and keen-eyed, sovereign of the open sky.
- Pose: a proud perch, the chest puffed, the dark wings folded crisply with the left one lifted a little, the white head turned sharply to the camera with the heavy hooked beak, the white wedge tail angled down, the yellow feet gripping with black talons.
- Expression: fierce pale-yellow eyes with the pupils to the inside under dark brows slanting down to the middle, a stern line along the beak, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, foot_l, wing_l, tail, head, beak, leg_r, foot_r, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 4 to 5 | -3 to -2 | 2 to 5 | on body |
| foot_l | 3 to 7 | -4 to -1 | 0 to 1 | on leg_l |
| body | 0 to 10 | -4 to 4 | 6 to 19 |  |
| wing_l | -2 to 8 | -5 to -5 | 8 to 17 | turned rx -12°; on body |
| tail | -5 to 0 | -2 to 2 | 6 to 8 | turned ry -24°; on body |
| head | 5 to 11 | -4 to 4 | 19 to 25 | turned rx +3°, ry +4°, rz -14°; on body |
| beak | 11 to 15 | -2 to 2 | 18 to 22 | turned ry +6°; on head |
| leg_r | 4 to 5 | 2 to 3 | 2 to 5 | on body |
| foot_r | 3 to 7 | 1 to 4 | 0 to 1 | on leg_r |
| wing_r | -2 to 8 | 5 to 5 | 8 to 17 | on body |

## Recognisable features (in order of importance)

1. the snow-white feathered head and neck
2. the heavy hooked golden-yellow beak
3. the dark chocolate-brown body and folded wings
4. the snow-white wedge tail
5. the yellow legs and curved black talons

## Colour map

- `plumage`: dark chocolate-brown body and broad wings
- `head`: snow-white feathered head, neck and wedge tail
- `beak`: heavy hooked golden-yellow beak, cere and talons
- `iris`: piercing pale-yellow eyes
- `eye`: the pupils and sharp black talon tips

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
