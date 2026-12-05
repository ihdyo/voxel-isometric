# 000065 · Snowy Owl · voxel brief

*Bubo scandiacus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `plumage` | `#FAFAF9` | thick snow-white plumage across head, body and feathered feet |
| `bar` | `#57534D` | dark brown crescent bars on wings and flanks |
| `beak` | `#171717` | curved black beak partially tucked in facial feathers |
| `iris` | `#FFB900` | piercing golden-yellow eyes |
| `eye` | `#171717` | large black pupils |

Background (not modelled): `#B8D7FF` (soft periwinkle).

## Size and pose

- Size: 15 × 14 × 24 voxels posed (L × W × H); longest side 24, budget 20–28 (target 24) from the real size 0.65 m (body length 52–71 cm; wingspan 1.25–1.5 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, foot_l, body, wing_l, tail, head, beak, leg_r, foot_r, wing_r.

## Personality, pose and expression

- Personality: serene and watchful, silent ghost of the Arctic tundra.
- Pose: a poised upright perch on the densely feathered snow-boot feet, the wings folded with their dark bars, the big round head swivelled to the camera and tilted a little.
- Expression: huge glowing golden eyes with big black pupils to the inside, a calm level brow, the neat black beak half tucked into the facial feathers, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, foot_l, wing_l, tail, head, beak, leg_r, foot_r, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 4 to 6 | -4 to -2 | 1 to 2 | on body |
| foot_l | 4 to 8 | -4 to -2 | 0 to 0 | on leg_l |
| body | 0 to 9 | -5 to 5 | 3 to 15 |  |
| wing_l | 0 to 8 | -6 to -6 | 5 to 14 | on body |
| tail | -2 to 0 | -2 to 2 | 4 to 6 | turned ry -14°; on body |
| head | 1 to 10 | -5 to 5 | 15 to 22 | turned rx +4°, ry -2°, rz -14°; on body |
| beak | 10 to 11 | 0 to 0 | 16 to 17 | on head |
| leg_r | 4 to 6 | 2 to 4 | 1 to 2 | on body |
| foot_r | 4 to 8 | 2 to 4 | 0 to 0 | on leg_r |
| wing_r | 0 to 8 | 6 to 6 | 5 to 14 | on body |

## Recognisable features (in order of importance)

1. the round snow-white head without ear tufts
2. the bright golden-yellow eyes
3. the white plumage with subtle dark barring on the wings
4. the densely feathered snow-boot feet
5. the neat black beak

## Colour map

- `plumage`: thick snow-white plumage across head, body and feathered feet
- `bar`: dark brown crescent bars on wings and flanks
- `beak`: curved black beak partially tucked in facial feathers
- `iris`: piercing golden-yellow eyes
- `eye`: large black pupils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
