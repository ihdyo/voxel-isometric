# 000132 · Pygmy Hippo · voxel brief

*Choeropsis liberiensis* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `hide` | `#5C6470` | body and legs |
| `belly` | `#C9A8A0` | the pinkish belly and cheeks |
| `dark` | `#2B2F36` | back, nose and hooves |
| `eye` | `#150F0E` | eyes |

Background (not modelled): `#A4E5CB` (swamp mint): OKLCH lightness 0.871, chroma 0.075, hue 167.9: The mint of swamp water; it sets off the hide so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 30–40 voxels (target 35) from the real size 1.8 m (head-and-body 1.5–1.8 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: shy, quiet and a bit grumpy.
- Pose: Stepping out of the shallows with a foreleg lifted, the round head turned to the camera.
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

1. round shiny dark-grey body
2. rounded head with eyes on the sides
3. wide muzzle
4. short strong legs
5. pinkish cheeks and belly

## Colour map

- `hide`: body and legs
- `belly`: the pinkish belly and cheeks
- `dark`: back, nose and hooves
- `eye`: eyes
