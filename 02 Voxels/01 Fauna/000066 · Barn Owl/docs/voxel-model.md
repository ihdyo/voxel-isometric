# 000066 · Barn Owl · voxel brief

*Tyto alba* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `face` | `#FAFAF9` | heart-shaped pure white facial disc and chest |
| `back` | `#FFD230` | golden-buff and warm ochre upperparts |
| `speckle` | `#79716B` | fine grey-brown mottling and wing tips |
| `beak` | `#FEF3C6` | pale ivory hooked beak and long feathered legs |
| `eye` | `#171717` | large soulful black eyes and facial rim |
| `plumage` | `#D9A55B` | the golden-buff back and wings |
| `bar` | `#8B8178` | barred wing feathers |
| `iris` | `#1C1917` | the eye |

Background (not modelled): `#C7D2FD` (soft lavender).

## Size and pose

- Size: 13 × 12 × 19 voxels posed (L × W × H); longest side 19, budget 16–22 (target 19) from the real size 0.36 m (body length 33–39 cm; wingspan 80–95 cm).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: leg_l, foot_l, body, wing_l, tail, head, beak, leg_r, foot_r, wing_r.

## Personality, pose and expression

- Personality: mysterious and graceful, silent ghost of the moonlit meadow.
- Pose: perched alertly on long slender feathered legs, the golden-buff wings folded neatly, the heart-shaped face turned to the camera and tilted forward.
- Expression: large soulful black eyes with a white glint in the crisp white heart-shaped facial disc, a calm brow, the pale hooked beak, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: bird; actions: `pose`, `idle`, `flap`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_l, foot_l, wing_l, tail, head, beak, leg_r, foot_r, wing_r.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| leg_l | 3 to 3 | -2 to -2 | 1 to 4 | on body |
| foot_l | 2 to 5 | -3 to -1 | 0 to 0 | on leg_l |
| body | 0 to 6 | -4 to 4 | 5 to 13 |  |
| wing_l | -1 to 5 | -5 to -5 | 6 to 13 | on body |
| tail | -2 to 0 | -2 to 2 | 6 to 7 | turned ry -14°; on body |
| head | 2 to 8 | -4 to 4 | 13 to 18 | turned rx +4°, ry +8°, rz -14°; on body |
| beak | 8 to 9 | 0 to 0 | 13 to 14 | on head |
| leg_r | 3 to 3 | 2 to 2 | 1 to 4 | on body |
| foot_r | 2 to 5 | 1 to 3 | 0 to 0 | on leg_r |
| wing_r | -1 to 5 | 5 to 5 | 6 to 13 | on body |

## Recognisable features (in order of importance)

1. the iconic white heart-shaped facial disc
2. the golden-buff wings speckled with grey
3. the pure white speckled chest
4. the long slender feathered legs
5. the large dark black eyes

## Colour map

- `face`: heart-shaped pure white facial disc and chest
- `back`: golden-buff and warm ochre upperparts
- `speckle`: fine grey-brown mottling and wing tips
- `beak`: pale ivory hooked beak and long feathered legs
- `eye`: large soulful black eyes and facial rim

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
