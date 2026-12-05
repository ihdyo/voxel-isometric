# 000056 · Common Wombat · voxel brief

*Vombatus ursinus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#57534D` | stout coarse brown-grey fur |
| `shade` | `#44403B` | darker rump plate and back shading |
| `nose` | `#171717` | broad bare black nose and strong digging claws |
| `ear` | `#FEE685` | inner rounded ears |
| `white` | `#FAFAF9` | the white of each eye |
| `eye` | `#171717` | the pupils |

Background (not modelled): `#CADEA8` (soft lime green).

## Size and pose

- Size: 27 × 15 × 16 voxels posed (L × W × H); longest side 27, budget 24–32 (target 28) from the real size 1.0 m (head-and-body length, 0.85–1.15 m).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_hl, leg_fl, head, snout, ear_l, leg_hr, leg_fr, ear_r.

## Personality, pose and expression

- Personality: sturdy and stubborn, the cuddly tank of the bush.
- Pose: a low waddling stride on stubby legs, the front left paw forward, the barrel body close to the ground, the broad head held up and turned to the camera, the big black nose sniffing the air, the short round ears up.
- Expression: round dark eyes with the pupils to the inside under level brows, a tiny tucked smile under the big black nose, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `sniff`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_hl, leg_fl, head, snout, ear_l, leg_hr, leg_fr, ear_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 17 | -6 to 6 | 4 to 12 |  |
| leg_hl | 1 to 4 | -6 to -3 | 0 to 3 | turned ry +14°; on body |
| leg_fl | 13 to 16 | -6 to -3 | 0 to 3 | turned ry -18°; on body |
| head | 17 to 23 | -6 to 6 | 5 to 12 | turned rx +3°, ry -6°, rz -14°; on body |
| snout | 23 to 25 | -3 to 3 | 5 to 9 | on head |
| ear_l | 19 to 20 | -6 to -5 | 12 to 14 | turned rx +10°; on head |
| leg_hr | 1 to 4 | 3 to 6 | 0 to 3 | turned ry -12°; on body |
| leg_fr | 13 to 16 | 3 to 6 | 0 to 3 | turned ry +12°; on body |
| ear_r | 19 to 20 | 5 to 6 | 12 to 14 | turned rx -14°, ry +8°; on head |

## Recognisable features (in order of importance)

1. the barrel-shaped chunky body close to the ground
2. the broad head with a big bare black nose
3. the short rounded ears
4. the stubby powerful legs with digging claws
5. the virtually absent tail

## Colour map

- `coat`: stout coarse brown-grey fur
- `shade`: darker rump plate and back shading
- `nose`: broad bare black nose and strong digging claws
- `ear`: inner rounded ears
- `white`: the white of each eye
- `eye`: the pupils

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
