# 000187 · Lined Seahorse · voxel brief

*Hippocampus erectus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `body` | `#C9A24A` | the golden-brown body |
| `line` | `#F2EBD8` | the pale lines and spots |
| `dark` | `#8A6B3A` | the darker rings and crown |
| `eye` | `#1E1A14` | the eyes |

Background (not modelled): `#A9DCFE` (ocean cornflower): OKLCH lightness 0.871, chroma 0.071, hue 237.8: The cornflower of open ocean water; it sets off the body so the model stands out.

## Size and pose

- Size: the longest side is the height; budget 16–18 voxels (target 16) from the real size 0.15 m (height 12–19 cm when standing). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `swimmer` (pose, idle, swim).

## Personality, pose and expression

- Personality: shy, upright and a bit dreamy.
- Pose: Upright with the tail curled in a spiral and the head tipped forward, the eye turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: swimmer; actions: `pose`, `idle`, `swim`. Options: `{"tail_side": 1}`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, snout, flipper_l, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | an upright box with a belly bulge, standing |
| head, snout | a head block at an angle on the top, with a long tubular snout block |
| flipper_l | a small fin on the back and pectoral fins |
| tail, tail_tip | a curled tail as two blocks |

## Recognisable features (in order of importance)

1. horse-shaped head with a long tube snout
2. bony ringed body
3. curled grasping tail
4. small back fin
5. upright pose

## Colour map

- `body`: the golden-brown body
- `line`: the pale lines and spots
- `dark`: the darker rings and crown
- `eye`: the eyes
