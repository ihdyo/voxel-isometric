# 000070 · Secretarybird · voxel brief

*Sagittarius serpentarius* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `plumage` | `#D6D3D1` | silver-grey body, wings and long central tail feathers |
| `legging` | `#171717` | black feathered upper legs and flight-feather tips |
| `face` | `#FF6900` | vivid bare red-orange facial skin |
| `crest` | `#292524` | long black-tipped quill feathers behind the head |
| `leg` | `#FFCCD3` | long pale pink-grey stilt legs and hooked beak |

Background (not modelled): `#D6C890` (soft straw).

## Size and pose

- Size: 28 × 11 × 36 voxels posed (L × W × H); longest side 36, budget 27–37 (target 32) from the real size 1.4 m (standing height 1.2–1.5 m; wingspan 1.9–2.1 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, shin_l, foot_l, leg_r, shin_r, foot_r, body, wing_l, tail, tail_tip, neck, head, beak, wing_r.

## Personality, pose and expression

- Personality: poised and fearless, martial-arts aristocrat of the savanna.
- Pose: a high-stepping stride on the extremely long stilt legs with their black feathered thighs, the left foot lifted high with its knee folding, the wings tucked, the head turned to the camera with the crown of black-tipped quills fanned behind it, the two long central tail feathers trailing.
- Expression: keen dark eyes with long lashes in the vivid orange-red face, a confident brow, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, shin_l, foot_l, leg_r, shin_r, foot_r, wing_l, tail, tail_tip, neck, head, beak, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 5 to 6 | -3 to -2 | 11 to 16 | turned ry -26°; on body |
| shin_l | 5 to 5 | -2 to -2 | 2 to 10 | turned ry +36°; on leg_l |
| foot_l | 4 to 7 | -2 to -2 | 0 to 1 | turned ry -6°; on shin_l |
| leg_r | 5 to 6 | 2 to 3 | 11 to 16 | turned ry +10°; on body |
| shin_r | 5 to 5 | 2 to 2 | 2 to 10 | on leg_r |
| foot_r | 4 to 7 | 2 to 2 | 0 to 1 | on shin_r |
| body | 0 to 10 | -4 to 4 | 17 to 24 |  |
| wing_l | -1 to 9 | -5 to -5 | 18 to 24 | on body |
| tail | -7 to 0 | -1 to 1 | 18 to 19 | turned ry -14°; on body |
| tail_tip | -13 to -7 | 0 to 0 | 18 to 18 | turned ry -6°; on tail |
| neck | 8 to 10 | -1 to 1 | 24 to 27 | turned ry -6°; on body |
| head | 7 to 13 | -2 to 2 | 27 to 35 | turned rx +3°, ry -4°, rz -14°; on neck |
| beak | 13 to 15 | -1 to 1 | 27 to 29 | on head |
| wing_r | -1 to 9 | 5 to 5 | 18 to 24 | on body |

## Recognisable features (in order of importance)

1. the extremely long stilt legs with black feathered thighs
2. the crown of long black-tipped quill feathers
3. the vivid bare orange-red face and hooked beak
4. the silver-grey body with black flight-feather tips
5. the two elongated central tail feathers

## Colour map

- `plumage`: silver-grey body, wings and long central tail feathers
- `legging`: black feathered upper legs and flight-feather tips
- `face`: vivid bare red-orange facial skin
- `crest`: long black-tipped quill feathers behind the head
- `leg`: long pale pink-grey stilt legs and hooked beak

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
