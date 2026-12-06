# 000173 · Leopard Gecko · voxel brief

*Eublepharis macularius* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `skin` | `#F0D060` | the yellow body |
| `spot` | `#4A3626` | the dark brown leopard spots |
| `belly` | `#F7F1E0` | the pale belly |
| `eye` | `#2A1A10` | the eyes |

Background (not modelled): `#C8D2FD` (periwinkle): OKLCH lightness 0.87, chroma 0.061, hue 274.8: The periwinkle is the complement of the skin colour, so the model pops against it.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.25 m (total length 20–28 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: mellow, nosy and nocturnal.
- Pose: Walking with the thick tail raised in a curve, one front foot lifted, the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, jaw, tongue, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a long low box held off the ground on bowed legs |
| head | a big wedge-like box at the front; crests, frills and horns of the brief are blocks on it |
| leg_fl, leg_hl | stubby bowed legs out from the flanks, 2 × 2 or 3 × 3, feet flat on z = 0 |
| tail, tail_tip | a long tapering tail as two blocks |
| tongue | a thin forked block on the head, optional |

## Recognisable features (in order of importance)

1. yellow body with dark leopard spots
2. big, round eyes
3. thick fat tail
4. plump toes without sticky pads
5. small head

## Colour map

- `skin`: the yellow body
- `spot`: the dark brown leopard spots
- `belly`: the pale belly
- `eye`: the eyes
