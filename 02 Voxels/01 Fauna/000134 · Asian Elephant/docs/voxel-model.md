# 000134 · Asian Elephant · voxel brief

*Elephas maximus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `hide` | `#8C8883` | body and legs |
| `dark` | `#4A4743` | the ears' edges, tail tip and speckles |
| `tusk` | `#F4EBD2` | the short tusks |
| `toe` | `#E0D5C0` | toenails and the eye |

Background (not modelled): `#A8E4C5` (rainforest mint): OKLCH lightness 0.869, chroma 0.075, hue 161.8: The mint of the rainforest canopy; it sets off the hide so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 48–56 voxels (target 56) from the real size 6.0 m (head-and-body 5.5–6.4 m including the trunk and tail; shoulder height 2–3.5 m). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk, fan).

## Personality, pose and expression

- Personality: wise, gentle and unhurried.
- Pose: A slow stride with the trunk curled up and the head turned to the camera, one ear fanned out.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`, `fan`.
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
| this animal | the trunk is a chain of blocks (`trunk_1` to `trunk_3`) that curls; the ears are flat slabs |

## Recognisable features (in order of importance)

1. huge grey body
2. long curling trunk
3. smaller rounded ears
4. domed head with two bumps
5. short tusks

## Colour map

- `hide`: body and legs
- `dark`: the ears' edges, tail tip and speckles
- `tusk`: the short tusks
- `toe`: toenails and the eye
