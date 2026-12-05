# 000030 · Eurasian Lynx · voxel brief

*Lynx lynx* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#D6D3D1` | body, head, long legs and outer ears |
| `tuft` | `#171717` | long black ear tufts, cheek-ruff tips and black tail tip |
| `ruff` | `#F5F5F4` | flared facial cheek ruff, chest and underbelly |
| `spot` | `#79716B` | subtle dark spots along flanks and limbs |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#FFB900` | yellow-amber pupils |

Background (not modelled): `#B1BEF2` (soft lavender).

## Size and pose

- Size: 29 × 14 × 28 voxels posed (L × W × H); longest side 29, budget 26–36 (target 31) from the real size 1.3 m (nose to tail tip, about 1.3 m (body 0.8–1.3 m plus short 11–24 cm bobbed tail per ADW)).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.

## Personality, pose and expression

- Personality: keen-eared and poised, silent watcher of the northern woods.
- Pose: a tall, long-legged stride on big snowshoe paws, the front left paw forward with its knee folding, the head turned to the camera, the tall tufted ears pricked, the short black-tipped bobtail lifted.
- Expression: sharp golden eyes with the pupils to the inside under black brows slanting down to the middle, framed by the flared white cheek ruffs, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, shin_hl, leg_fl, shin_fl, head, muzzle, ear_l, tail, leg_hr, shin_hr, leg_fr, shin_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 16 | -4 to 4 | 9 to 15 |  |
| leg_hl | 1 to 3 | -4 to -2 | 5 to 8 | turned ry +14°; on body |
| shin_hl | 1 to 4 | -5 to -2 | 0 to 4 | turned ry -10°; on leg_hl |
| leg_fl | 13 to 15 | -4 to -2 | 5 to 8 | turned ry -18°; on body |
| shin_fl | 13 to 16 | -5 to -2 | 0 to 4 | turned ry +26°; on leg_fl |
| head | 16 to 22 | -6 to 6 | 12 to 19 | turned rx +3°, ry -2°, rz -14°; on body |
| muzzle | 22 to 24 | -2 to 2 | 13 to 15 | on head |
| ear_l | 17 to 18 | -4 to -2 | 19 to 26 | turned rx +6°, ry -4°; on head |
| tail | -3 to 0 | -1 to 1 | 12 to 14 | turned ry +24°, rz +8°; on body |
| leg_hr | 1 to 3 | 2 to 4 | 5 to 8 | turned ry -14°; on body |
| shin_hr | 1 to 4 | 2 to 5 | 0 to 4 | on leg_hr |
| leg_fr | 13 to 15 | 2 to 4 | 5 to 8 | turned ry +12°; on body |
| shin_fr | 13 to 16 | 2 to 5 | 0 to 4 | on leg_fr |
| ear_r | 17 to 18 | 2 to 4 | 19 to 26 | turned rx -10°, ry -6°; on head |

## Recognisable features (in order of importance)

1. tall triangular ears topped with long black tufts
2. flared facial cheek ruffs around the jaw
3. short, black-tipped bobbed tail
4. long, muscular hind legs built for bounding
5. large snowshoe-like paws

## Colour map

- `coat`: body, head, long legs and outer ears
- `tuft`: long black ear tufts, cheek-ruff tips and black tail tip
- `ruff`: flared facial cheek ruff, chest and underbelly
- `spot`: subtle dark spots along flanks and limbs
- `white`: the white of each eye
- `eye`: yellow-amber pupils

## Photos used

- `assets/photos/01-side-profile.jpg`: adult eurasian lynx profile reference (CC BY-SA 3.0)
