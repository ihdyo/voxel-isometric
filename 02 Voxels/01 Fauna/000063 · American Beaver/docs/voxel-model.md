# 000063 · American Beaver · voxel brief

*Castor canadensis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#7B3306` | waterproof glossy chestnut-brown fur |
| `belly` | `#BB4D00` | softer underfur on cheeks and belly |
| `tail` | `#44403B` | broad flat leathery black-grey paddle tail |
| `tooth` | `#FF6900` | iron-enamel orange front incisors |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils and nose |

Background (not modelled): `#A2DEFD` (soft sky blue).

## Size and pose

- Size: 32 × 13 × 14 voxels posed (L × W × H); longest side 32, budget 25–33 (target 29) from the real size 1.1 m (total length, 0.9–1.2 m including flat tail).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_fl, leg_hl, head, muzzle, ear_l, tail, tail_tip, leg_fr, leg_hr, ear_r.

## Personality, pose and expression

- Personality: industrious and cheerful, tireless woodland architect.
- Pose: a sturdy waddle on short legs, the front left paw forward, the chunky body low, the head turned to the camera, the broad flat leathery paddle tail resting behind.
- Expression: cheerful dark eyes with the pupils to the inside under brows lifting to the middle, chubby cheeks and the two bright orange front teeth in a buck-toothed grin, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `swim`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_fl, leg_hl, head, muzzle, ear_l, tail, tail_tip, leg_fr, leg_hr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 13 | -5 to 5 | 3 to 11 |  |
| leg_fl | 10 to 12 | -5 to -3 | 0 to 2 | turned ry -20°; on body |
| leg_hl | 0 to 4 | -6 to -3 | 0 to 2 | turned ry +12°; on body |
| head | 13 to 18 | -4 to 4 | 5 to 11 | turned rx +3°, ry +4°, rz -14°; on body |
| muzzle | 18 to 20 | -2 to 2 | 5 to 8 | on head |
| ear_l | 14 to 15 | -4 to -4 | 11 to 12 | turned rx +10°; on head |
| tail | -6 to 0 | -3 to 3 | 3 to 4 | turned ry -4°, rz +8°; on body |
| tail_tip | -10 to -6 | -3 to 3 | 3 to 4 | turned ry +6°; on tail |
| leg_fr | 10 to 12 | 3 to 5 | 0 to 2 | turned ry +10°; on body |
| leg_hr | 0 to 4 | 3 to 6 | 0 to 2 | turned ry -10°; on body |
| ear_r | 14 to 15 | 4 to 4 | 11 to 12 | turned rx -12°, ry +6°; on head |

## Recognisable features (in order of importance)

1. the broad flat leathery paddle tail
2. the two bright orange chisel front teeth
3. the chunky chestnut waterproof body
4. the webbed hind feet and dexterous front paws
5. the small rounded ears

## Colour map

- `coat`: waterproof glossy chestnut-brown fur
- `belly`: softer underfur on cheeks and belly
- `tail`: broad flat leathery black-grey paddle tail
- `tooth`: iron-enamel orange front incisors
- `white`: the white of each eye
- `eye`: the pupils and nose

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
