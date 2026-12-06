# 000188 · Red Lionfish · voxel brief

*Pterois volitans* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#B5482F` | the red-brown stripes |
| `stripe` | `#F2E3CE` | the cream stripes |
| `fin` | `#8A3A2A` | the dark fin rays |
| `eye` | `#1A1A1E` | the eyes |

Background (not modelled): `#98E4E4` (reef aqua): OKLCH lightness 0.87, chroma 0.075, hue 195.9: The aqua of shallow reef water; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–21 voxels (target 18) from the real size 0.35 m (length 30–38 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: bold, flashy and prickly.
- Pose: Hovering with the long fan-like fins spread wide and the head turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`. Options: `{"tail_side": 1}`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, flipper_l, tail, tail_tip, flukes.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a deep box, the main mass (a dorsal fin is part of it, a block on its top) |
| head | a box at the front with the mouth painted flat |
| flipper_l | pectoral fins: flat slabs out from the sides, mirrored |
| tail, tail_tip, flukes | the tail narrows then ends in a tail fin (`flukes`), vertical, so the tail sweeps side to side |

## Recognisable features (in order of importance)

1. long fanned fins like feathers
2. red-brown and cream stripes
3. venomous back spines
4. fleshy tentacles over the eyes
5. big mouth

## Colour map

- `body`: the red-brown stripes
- `stripe`: the cream stripes
- `fin`: the dark fin rays
- `eye`: the eyes
