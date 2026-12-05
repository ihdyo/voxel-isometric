# 000059 · Three-toed Sloth · voxel brief

*Bradypus variegatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#79716B` | shaggy grey-brown fur often tinted green with algae |
| `face` | `#FEF3C6` | pale cream facial mask |
| `stripe` | `#292524` | dark eye mask stripes and throat |
| `claw` | `#E7E5E4` | three long curved hook-like claws on each limb |
| `eye` | `#171717` | dark button eyes and nose |

Background (not modelled): `#ADE4C0` (soft leaf green).

## Size and pose

- Size: 22 × 15 × 19 voxels posed (L × W × H); longest side 22, budget 20–28 (target 24) from the real size 0.65 m (head-and-body length, 42–80 cm).
- Pose: see Personality, pose and expression. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Parts: body, leg_fl, shin_fl, leg_hl, head, tail, leg_fr, shin_fr, leg_hr.

## Personality, pose and expression

- Personality: blissfully unhurried, smiling zen master of the treetops.
- Pose: a slow crawl on all fours (the collection's rule): the long arms reaching forward (the front legs, an elbow each), the left one stretched out with its three hooked claws curling in, the short hind legs, the round head turned to the camera.
- Expression: the permanent gentle smile and the dark bandit-mask stripes running out from the button eyes on the pale cream face, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `doze`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): leg_fl, shin_fl, leg_hl, head, tail, leg_fr, shin_fr, leg_hr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 12 | -5 to 5 | 6 to 13 |  |
| leg_fl | 10 to 12 | -7 to -6 | 6 to 12 | turned ry -20°; on body |
| shin_fl | 10 to 14 | -7 to -6 | 0 to 5 | turned ry +16°; on leg_fl |
| leg_hl | 1 to 4 | -5 to -3 | 0 to 5 | turned ry +12°; on body |
| head | 12 to 18 | -5 to 5 | 10 to 17 | turned rx +4°, ry +4°, rz -14°; on body |
| tail | -1 to 0 | 0 to 0 | 10 to 11 | turned ry -10°; on body |
| leg_fr | 10 to 12 | 6 to 7 | 6 to 12 | turned ry +12°; on body |
| shin_fr | 10 to 14 | 6 to 7 | 0 to 5 | on leg_fr |
| leg_hr | 1 to 4 | 3 to 5 | 0 to 5 | turned ry -10°; on body |

## Recognisable features (in order of importance)

1. the pale cream face with dark eye stripes and permanent smile
2. the three long curved claws on every limb
3. the long arms and shaggy grey-brown coat
4. the rounded head with no visible external ears
5. the tiny stub tail

## Colour map

- `coat`: shaggy grey-brown fur often tinted green with algae
- `face`: pale cream facial mask
- `stripe`: dark eye mask stripes and throat
- `claw`: three long curved hook-like claws on each limb
- `eye`: dark button eyes and nose

## Photos used

- `assets/photos/01-side.jpg`: adult profile reference (Wikimedia Commons, CC0 / CC BY)
