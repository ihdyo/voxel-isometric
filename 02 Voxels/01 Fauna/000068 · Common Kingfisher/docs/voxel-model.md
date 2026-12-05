# 000068 · Common Kingfisher · voxel brief

*Alcedo atthis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `back` | `#00B8DB` | electric turquoise-blue back, crown and wings |
| `belly` | `#FF6900` | vivid rufous-orange chest, belly and ear patches |
| `throat` | `#FAFAF9` | crisp white throat and neck patches |
| `beak` | `#171717` | long straight dagger-like black beak |
| `foot` | `#FB2C36` | tiny bright coral-red feet |
| `eye` | `#0A0A0A` | the eye |

Background (not modelled): `#9EE5D5` (soft mint).

## Size and pose

- Size: 18 × 9 × 14 voxels posed (L × W × H); longest side 18, budget 16–18 (target 16) from the real size 0.17 m (body length 16–17 cm; wingspan 24–26 cm).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, foot_l, body, wing_l, tail, head, beak, leg_r, foot_r, wing_r.

## Personality, pose and expression

- Personality: focused and vibrant, a living sapphire darting over the stream.
- Pose: perched intently on its tiny coral feet, the body compact, the turquoise wings folded, the head turned to the camera with the long dagger beak aimed a little down.
- Expression: sharp dark eyes with a white glint under a focused brow slanting down to the middle, the orange cheek patch and the white throat, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, foot_l, wing_l, tail, head, beak, leg_r, foot_r, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 3 to 3 | -1 to -1 | 1 to 1 | on body |
| foot_l | 2 to 4 | -2 to -1 | 0 to 0 | on leg_l |
| body | 0 to 6 | -3 to 3 | 2 to 9 |  |
| wing_l | 0 to 5 | -4 to -4 | 4 to 8 | on body |
| tail | -3 to 0 | -1 to 1 | 3 to 4 | turned ry -10°; on body |
| head | 4 to 9 | -3 to 3 | 9 to 13 | turned rx +3°, ry +4°, rz -14°; on body |
| beak | 9 to 13 | -1 to 1 | 10 to 11 | turned ry +10°; on head |
| leg_r | 3 to 3 | 1 to 1 | 1 to 1 | on body |
| foot_r | 2 to 4 | 1 to 2 | 0 to 0 | on leg_r |
| wing_r | 0 to 5 | 4 to 4 | 4 to 8 | on body |

## Recognisable features (in order of importance)

1. the long straight dagger-like black beak
2. the dazzling turquoise-blue crown, back and wings
3. the vivid rufous-orange belly and cheek patch
4. the crisp white throat and neck spots
5. the tiny bright coral-red feet

## Colour map

- `back`: electric turquoise-blue back, crown and wings
- `belly`: vivid rufous-orange chest, belly and ear patches
- `throat`: crisp white throat and neck patches
- `beak`: long straight dagger-like black beak
- `foot`: tiny bright coral-red feet

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
