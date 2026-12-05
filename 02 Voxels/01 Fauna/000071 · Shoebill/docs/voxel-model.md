# 000071 · Shoebill · voxel brief

*Balaeniceps rex* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `plumage` | `#62748E` | blue-grey slate plumage across body, neck and wings |
| `bill` | `#FEE685` | enormous straw-tan clog-shaped hooked bill with dark mottling |
| `leg` | `#171717` | long black wading legs and large splayed toes |
| `iris` | `#FFDF20` | intense pale-gold forward-facing eyes |
| `eye` | `#171717` | the pupils and hooked bill nail |

Background (not modelled): `#B5D8FE` (soft periwinkle).

## Size and pose

- Size: 27 × 13 × 35 voxels posed (L × W × H); longest side 35, budget 27–37 (target 32) from the real size 1.35 m (standing height 1.1–1.4 m; wingspan 2.3–2.6 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, shin_l, foot_l, leg_r, shin_r, foot_r, body, wing_l, tail, neck, head, beak, wing_r.

## Personality, pose and expression

- Personality: stoic and prehistoric, an ancient swamp statue with a secret grin.
- Pose: standing tall on the long black stilt legs, the left foot stepping out slowly, the head tucked a little into the shoulders and turned to the camera, the enormous clog bill resting downward, the wispy tuft at the back of the head.
- Expression: intense forward-facing pale-gold eyes with the pupils to the inside under a heavy level brow, the secret hooked grin along the bill, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, shin_l, foot_l, leg_r, shin_r, foot_r, wing_l, tail, neck, head, beak, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 5 to 5 | -2 to -2 | 9 to 13 | turned ry -14°; on body |
| shin_l | 5 to 5 | -2 to -2 | 2 to 8 | turned ry +18°; on leg_l |
| foot_l | 3 to 8 | -3 to -1 | 0 to 1 | on shin_l |
| leg_r | 5 to 5 | 2 to 2 | 9 to 13 | turned ry +8°; on body |
| shin_r | 5 to 5 | 2 to 2 | 2 to 8 | on leg_r |
| foot_r | 3 to 8 | 1 to 3 | 0 to 1 | on shin_r |
| body | 0 to 10 | -5 to 5 | 14 to 24 |  |
| wing_l | -1 to 9 | -6 to -6 | 15 to 23 | on body |
| tail | -3 to 0 | -2 to 2 | 15 to 17 | turned ry -16°; on body |
| neck | 8 to 11 | -3 to 3 | 23 to 26 | turned ry +6°; on body |
| head | 8 to 15 | -4 to 4 | 25 to 34 | turned rx +3°, ry +4°, rz -14°; on neck |
| beak | 15 to 21 | -3 to 3 | 24 to 29 | turned ry +16°; on head |
| wing_r | -1 to 9 | 6 to 6 | 15 to 23 | on body |

## Recognisable features (in order of importance)

1. the enormous tan clog-shaped hooked bill
2. the wispy feather tuft at the back of the head
3. the blue-grey slate plumage and broad wings
4. the long black stilt legs and big toes
5. the forward-looking golden eyes

## Colour map

- `plumage`: blue-grey slate plumage across body, neck and wings
- `bill`: enormous straw-tan clog-shaped hooked bill with dark mottling
- `leg`: long black wading legs and large splayed toes
- `iris`: intense pale-gold forward-facing eyes
- `eye`: the pupils and hooked bill nail

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
