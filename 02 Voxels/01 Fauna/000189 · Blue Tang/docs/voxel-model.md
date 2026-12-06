# 000189 · Blue Tang · voxel brief

*Paracanthurus hepatus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#2F6FD6` | the royal-blue body |
| `mark` | `#1A1A2A` | the black palette marking and fin edges |
| `tail` | `#F6D03A` | the yellow tail |
| `eye` | `#1A1A1E` | the eyes |

Background (not modelled): `#98E4E4` (reef aqua): OKLCH lightness 0.87, chroma 0.075, hue 195.9: The aqua of shallow reef water; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–20 voxels (target 17) from the real size 0.28 m (length 25–31 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: bright, busy and a bit forgetful.
- Pose: Swimming with the tail swept to one side and the pectoral fin flicking, the head turned to the camera.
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

1. royal-blue body
2. black palette marking on the side
3. bright yellow tail
4. small pointed mouth
5. flat oval shape

## Colour map

- `body`: the royal-blue body
- `mark`: the black palette marking and fin edges
- `tail`: the yellow tail
- `eye`: the eyes
