# 000129 · Asian Water Buffalo · voxel brief

*Bubalus arnee* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `hide` | `#4A4540` | body and legs |
| `horn` | `#CFC4AE` | the crescent horns |
| `light` | `#B8AFA2` | the pale chest chevron and the white socks |
| `dark` | `#1F1B18` | hooves and muzzle |

Background (not modelled): `#9EE5D4` (wetland aqua): OKLCH lightness 0.87, chroma 0.075, hue 177.8: The aqua of wetland shallows; it sets off the hide so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 38–52 voxels (target 45) from the real size 3.3 m (head-and-body 2.4–3 m plus a 0.6 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: placid, strong and mud-loving.
- Pose: Wading forward with the head low and turned to the camera, horns swept back, one foreleg lifted.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, muzzle, ear_l, horn_l, tusk_l, leg_fl, leg_hl, tail.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | one huge box: the heavy animal's mass, about half of the length and as tall as 40 % of it |
| head | one big box nearly as wide as the body (heavy animals have heavy heads), low and forward on the shoulders |
| muzzle, horn_l, tusk_l | the snout, the horn(s) or the tusks of the brief as separate blocks on the head, mirrored where paired |
| ear_l | small blocks on the head's top corners (the elephant's are big flat slabs) |
| leg_fl, leg_hl | pillars 4 × 4 or 5 × 5, short and straight, all on z = 0 (no knees: heavy animals walk on stiff legs) |
| tail | a short block on the rump |
| this animal | this is the wild species; the domestic water buffalo is Bubalus bubalis |

## Recognisable features (in order of importance)

1. huge swept-back crescent horns
2. heavy grey-black body
3. wide muzzle
4. white socks
5. sturdy legs

## Colour map

- `hide`: body and legs
- `horn`: the crescent horns
- `light`: the pale chest chevron and the white socks
- `dark`: hooves and muzzle
