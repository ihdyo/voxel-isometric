# 000073 · Southern Cassowary · voxel brief

*Casuarius casuarius* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `plumage` | `#171717` | glossy hair-like black drooping body plumage |
| `neck` | `#155DFC` | vivid cobalt-blue and turquoise bare neck skin |
| `wattle` | `#E7000B` | two bright crimson dangling throat wattles |
| `casque` | `#44403B` | tall keratin-sheathed horn helmet (casque) |
| `leg` | `#A6A09B` | thick dinosaur-like grey legs with 12-cm inner dagger claws |

Background (not modelled): `#D5CDFE` (soft lilac).

## Size and pose

- Size: 18 × 11 × 38 voxels posed (L × W × H); longest side 38, budget 29–39 (target 34) from the real size 1.65 m (standing height 1.5–1.8 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, shin_l, foot_l, leg_r, shin_r, foot_r, body, neck, head, beak.

## Personality, pose and expression

- Personality: bold and prehistoric, living dinosaur of the tropical rainforest.
- Pose: a powerful forest stride on the thick dinosaur legs, the left foot stepping forward with its knee folding and its long inner claw, the rounded body dome of shaggy black plumage drooping over the hips, the cobalt-blue neck up and the head turned to the camera under its tall dark casque, the twin crimson wattles swinging.
- Expression: fierce dark eyes on pale-blue skin under brows slanting down to the middle, a straight dark beak, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, shin_l, foot_l, leg_r, shin_r, foot_r, neck, head, beak.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 5 to 7 | -3 to -2 | 9 to 13 | turned ry -18°; on body |
| shin_l | 5 to 6 | -3 to -2 | 2 to 8 | turned ry +22°; on leg_l |
| foot_l | 4 to 10 | -3 to -2 | 0 to 1 | on shin_l |
| leg_r | 5 to 7 | 2 to 3 | 9 to 13 | turned ry +12°; on body |
| shin_r | 5 to 6 | 2 to 3 | 2 to 8 | on leg_r |
| foot_r | 4 to 10 | 2 to 3 | 0 to 1 | on shin_r |
| body | 0 to 11 | -5 to 5 | 11 to 21 |  |
| neck | 9 to 13 | -2 to 2 | 19 to 28 | turned ry -6°; on body |
| head | 10 to 15 | -3 to 3 | 28 to 36 | turned rx +3°, ry -4°, rz -14°; on neck |
| beak | 15 to 18 | -1 to 1 | 28 to 29 | on head |

## Recognisable features (in order of importance)

1. the tall dark keratin helmet (casque) on the head
2. the vivid cobalt-blue bare neck and twin crimson wattles
3. the shaggy drooping black hair-like body plumage
4. the thick dinosaur-like legs with long inner claws
5. the hidden wing quills

## Colour map

- `plumage`: glossy hair-like black drooping body plumage
- `neck`: vivid cobalt-blue and turquoise bare neck skin
- `wattle`: two bright crimson dangling throat wattles
- `casque`: tall keratin-sheathed horn helmet (casque)
- `leg`: thick dinosaur-like grey legs with 12-cm inner dagger claws

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
