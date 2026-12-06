# 000128 · Wild Yak · voxel brief

*Bos mutus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `coat` | `#3B2E27` | body and the long skirt of hair |
| `light` | `#8C7A68` | the pale muzzle and frosty back |
| `horn` | `#D9CDB4` | the curved horns |
| `dark` | `#1E1814` | hooves and nose |

Background (not modelled): `#BCD6FD` (mountain periwinkle): OKLCH lightness 0.87, chroma 0.061, hue 258.4: The periwinkle of high mountain air; it sets off the coat so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 38–52 voxels (target 45) from the real size 3.2 m (head-and-body 2–3.4 m plus a 0.6–1 m tail). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: stoic, strong and unbothered.
- Pose: A heavy stride with the head low and turned to the camera, the long hair skirt swaying, the tail flicked up.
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

## Recognisable features (in order of importance)

1. shaggy black-brown coat with a long hair skirt
2. hump on the shoulders
3. curved horns
4. big head carried low
5. stout short legs

## Colour map

- `coat`: body and the long skirt of hair
- `light`: the pale muzzle and frosty back
- `horn`: the curved horns
- `dark`: hooves and nose
