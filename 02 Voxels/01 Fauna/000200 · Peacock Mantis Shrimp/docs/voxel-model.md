# 000200 · Peacock Mantis Shrimp · voxel brief

*Odontodactylus scyllarus* · **Category: fauna** · attach this file together with `_for human_/key-prompt.md` to write `blender/model.py`.

## Palette (must match `animal.json → look.palette`; the first key is the main colour)

| Key | Colour (#RRGGBB) | Where |
|---|---|---|
| `shell` | `#2EA66A` | the green shell |
| `leg` | `#E84A3A` | the red legs and claws |
| `spot` | `#F2C230` | the yellow and orange markings |
| `eye` | `#7A3FB0` | the purple eye stalks |

Background (not modelled): `#98E4E4` (reef aqua): OKLCH lightness 0.87, chroma 0.075, hue 195.9: The aqua of shallow reef water; it sets off the shell so the model stands out.

## Size and pose

- Size: the longest side is the length; budget 16–18 voxels (target 16) from the real size 0.15 m (length 10–18 cm). Width odd, centred on y = 0. The posed size (W × D × H) is filled in once the model is built.
- Pose: see Personality and pose. Head towards +X, feet on z = 0 in the rest pose, left flank at −Y; modelled symmetric, mirrored, then posed at the joints.
- Rig plan: `walker` (pose, idle, walk).

## Personality, pose and expression

- Personality: fierce, tiny and colourful.
- Pose: Standing with the club claws folded under the head and one raised, the eye stalks turned to the camera.
- Expression: eyes (a white eye with the pupil on the inner side, or a dark eye with a glint), a brow strip for the mood and a flat mouth, all painted on the head and its snout, never extruded.

## Motion (every item is rigged and animated; set in `animal.json → motion`)

- Plan: walker; actions: `pose`, `idle`, `walk`.
- Sections the rig drives (named from `vf_standards.SECTION_STEMS`, as in `_for human_/key-prompt.md` Part B): body, head, arm_l, leg_fl, leg_hl, tail, tail_tip.
- Done when `vf.py preview` (or `vf.py rig`) reports rig check PASS and the loops look right.

## Proportions (a starting guide before the model exists; the inclusive voxel ranges are filled in once it is built)

| Part | Guide |
|---|---|
| body | a segmented shell as a long box |
| head | a small block with the eyes on stalks painted flat |
| arm_l | the big striking arms folded in front, mirrored |
| leg_fl, leg_hl | small walking legs |
| tail, tail_tip | the tail fan as two flat blocks |

## Recognisable features (in order of importance)

1. club-like striking claws
2. two eyes on stalks
3. green shell with bright markings
4. red legs
5. fan-shaped tail

## Colour map

- `shell`: the green shell
- `leg`: the red legs and claws
- `spot`: the yellow and orange markings
- `eye`: the purple eye stalks
