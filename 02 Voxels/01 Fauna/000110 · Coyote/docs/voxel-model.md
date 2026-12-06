# 000110 · Coyote · voxel brief

*Canis latrans* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#B59878` | back, flanks and legs |
| `dark` | `#4A3B30` | saddle on the back, ear backs and tail tip |
| `light` | `#EFE5D3` | belly, throat and muzzle |
| `eye` | `#C9A227` | eyes |

Background (not modelled): `#A2DEFD` (cornflower): OKLCH lightness 0.87, chroma 0.075, hue 231.2: The cornflower is the complement of the coat colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 27–37 voxels (target 32) from the real size 1.4 m (head-and-body 0.75–1 m plus a 0.3–0.4 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, howl).

## Personality, pose and expression

- Personality: clever, quick and cheeky.
- Pose: A trotting stride with a paw lifted, ears pricked, the head turned to the camera and the tail low.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `howl`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, muzzle, ear_l, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | one big box, about 40–45 % of the longest side long and 25–30 % of it tall |
| head | one big box high on the front of the body, as wide as the body or nearly, about a quarter of the length |
| muzzle | a smaller box on the head's front; the nose is a dark row on its top front edge |
| ear_l | small blocks on the head's top corners, mirrored to `ear_r` |
| leg_fl, leg_hl | thick pillars, 3 × 3 or thicker, all four reaching z = 0; add a shin (`shin_fl`, `shin_hl`) when a leg is longer than about 8 voxels |
| tail, tail_tip | one or two blocks from the rump, raised or curled in the pose |

## Recognisable features (in order of importance)

1. tan-grey coat with a darker saddle
2. pointed ears
3. narrow muzzle
4. bushy black-tipped tail
5. light belly and throat

## Colour map

- `coat`: back, flanks and legs
- `dark`: saddle on the back, ear backs and tail tip
- `light`: belly, throat and muzzle
- `eye`: eyes
