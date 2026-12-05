# 000084 · Blue Poison Frog · voxel brief

*Dendrobates tinctorius azureus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#155DFC` | primary body / main colour |
| `limbs` | `#432DD7` | limbs |
| `spot` | `#171717` | spot |
| `belly` | `#00BCFF` | belly |
| `white` | `#FAFAF9` | white |
| `eye` | `#171717` | eye |

Background (not modelled): `#B5D8FE` (soft periwinkle).

## Size and pose

- Size: 18 × 15 × 11 voxels posed (L × W × H); longest side 18, budget 16–18 (target 16) from the real size 0.045 m (snout-to-vent length 3–4.5 cm).
- Pose: see Personality, pose and expression. Head towards +X, base/feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `hopper` (pose, idle, hop).

## Personality, pose and expression

- Personality: vivid and fearless, a jewel-toned forest dweller.
- Pose: propped up on its front legs with the back hunched, the hind legs folded like clapperboards on the flanks over their webbed feet, the head turned to the camera, the disc-tipped toes splayed.
- Expression: large glossy black eyes with tiny white highlights, a small calm mouth, painted flat.

## Motion (every animal is rigged and animated; set in `animal.json → motion`)

- Plan: hopper; actions: `pose`, `idle`, `hop`.
- Sections the rig drives (one bone each, named from `vf_standards.SECTION_STEMS`): head, leg_fl, leg_hl, shin_hl, leg_fr, leg_hr, shin_hr.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (inclusive voxel ranges of each part in the rest pose, as built)

| Part | x | y | z | Pose |
|---|---|---|---|---|
| body | 0 to 8 | -4 to 4 | 1 to 6 |  |
| head | 8 to 13 | -4 to 4 | 2 to 9 | turned rx +3°, ry -8°, rz -14°; on body |
| leg_fl | 9 to 12 | -7 to -5 | 0 to 4 | on body |
| leg_hl | 0 to 5 | -5 to -4 | 2 to 5 | on body |
| shin_hl | -3 to 5 | -6 to -4 | 0 to 1 | on leg_hl |
| leg_fr | 9 to 12 | 5 to 7 | 0 to 4 | on body |
| leg_hr | 0 to 5 | 4 to 5 | 2 to 5 | on body |
| shin_hr | -3 to 5 | 4 to 6 | 0 to 1 | on leg_hr |

## Recognisable features (in order of importance)

1. electric azure-blue skin with black spots
2. hunched posture propped on front legs
3. darker blue legs with rounded toe pads
4. compact tailless frog body
5. large prominent dark eyes

## Colour map

- `skin`: `#155DFC`
- `limbs`: `#432DD7`
- `spot`: `#171717`
- `belly`: `#00BCFF`
- `white`: `#FAFAF9`
- `eye`: `#171717`

## Photos used

- Pending Phase 1 photo selection in `assets/photos/` (CC0 or CC BY from Wikimedia Commons).
